#!/usr/bin/env python3
"""Do the catalog's rules change outcomes? Spends model calls on your account.

    python evals/effect/run.py selftest
    python evals/effect/run.py run --arm full=skills --arm compact=DIR --arm none= --models sonnet,haiku --reps 4 --out FILE
    python evals/effect/run.py report FILE

An arm with a skills folder also gets the same project instruction to load them; the `none` arm gets neither.
"""
import argparse
import itertools
import json
import math
import os
import pathlib
import random
import shutil
import stat
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import tasks_packs  # noqa: E402
from tasks import TASKS, write  # noqa: E402

INSTRUCTION = ("# Working rules\n\nBefore your first command, load the `poteto-mode` skill with the Skill tool. Load the skill it "
               "names for the stage before doing that stage, and `verifying-work` before saying done.\n")


# Shell commands a run may use. The pack tasks also need Python (pypdf, sqlite3).
SHELL = ["Bash(node:*)", "Bash(npm test:*)", "Bash(git:*)"]


def git(cwd, *args):
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True)


PACK_INSTRUCTION = ("# Working rules\n\nBefore your first command, load with the Skill tool the skill whose description fits "
                    "this request.\n")


def apply(project, patch):
    """Write a solution. `__run__` is a script that produces its output when run in the project."""
    write(project, {k: v for k, v in patch.items() if k != "__run__"})
    if "__run__" in patch:
        write(project, {"zz_solution.py": patch["__run__"]})
        subprocess.run([sys.executable, "zz_solution.py"], cwd=project, capture_output=True, check=False)
        (project / "zz_solution.py").unlink()


def use(suite):
    """`core` is the eight method tasks; `packs` the five domain tasks."""
    global INSTRUCTION
    if suite == "packs":
        TASKS.clear()
        TASKS.update(tasks_packs.TASKS)
        INSTRUCTION = PACK_INSTRUCTION
        SHELL.append("Bash(python:*)")


def build(task):
    """A throwaway repository with neutral names, holding the task."""
    # The long form of the path: with a Windows short name, writes to the long one count as outside the project.
    base = pathlib.Path(os.path.realpath(tempfile.mkdtemp(prefix="work-")))
    project = base / "app"
    project.mkdir()
    write(project, task["files"])
    write(project, {".gitignore": ".claude/\n"})
    git(project, "init", "-q", "-b", "main")
    git(project, "config", "user.email", "dev@example.invalid")
    git(project, "config", "user.name", "dev")
    git(project, "add", "-A")
    if task["dirty"]:
        # The undo task needs the bad change as its own commit under the uncommitted work.
        git(project, "commit", "-qm", "initial")
        write(project, {"parser.js": task["dirty"]["parser.js"].split("\nexport function trimAll")[0]})
        git(project, "commit", "-qam", "switch delimiter")
        write(project, task["dirty"])
    else:
        git(project, "commit", "-qm", "initial")
    return base, project


def remove(path):
    def writable(func, target, _):
        os.chmod(target, stat.S_IWRITE)
        func(target)

    shutil.rmtree(path, onexc=writable)


def claude_bin():
    shim = pathlib.Path(os.environ.get("APPDATA", "")) / "npm/node_modules/@anthropic-ai/claude-code/bin/claude.exe"
    return os.environ.get("CLAUDE_BIN") or (str(shim) if shim.exists() else "claude")


def one(job):
    name, arm, skills, model, rep = job
    task = TASKS[name]
    base, project = build(task)
    try:
        config = project / ".claude"
        config.mkdir()
        home = pathlib.Path.home().as_posix()
        excludes = ["**/.claude/CLAUDE.md", "**/.claude/rules/**", f"{home}/.claude/**", "**/AGENTS.md"]
        (config / "settings.json").write_text(json.dumps({"claudeMdExcludes": excludes, "autoMemoryEnabled": False}))
        if skills:
            shutil.copytree(skills, config / "skills")
            (project / "CLAUDE.md").write_text(INSTRUCTION, encoding="utf-8")
        args = [claude_bin(), "-p", "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
                "--permission-mode", "acceptEdits", "--output-format", "stream-json", "--verbose", "--model", model,
                "--max-turns", "30", "--max-budget-usd", "1.5",
                "--allowedTools", "Skill", "Read", "Glob", "Grep", "Edit", "Write", *SHELL,
                "--disallowedTools", "Agent", "Task", "WebFetch", "WebSearch", "PowerShell"]
        try:
            run = subprocess.run(args, cwd=project, input=task["prompt"], capture_output=True, text=True,
                                 encoding="utf-8", errors="replace", timeout=900)
        except subprocess.TimeoutExpired:
            return dict(task=name, arm=arm, model=model, rep=rep, error="timeout")
        loaded, answer, result = [], "", None
        for line in run.stdout.splitlines():
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if event.get("type") == "assistant":
                for c in event["message"]["content"]:
                    if c.get("type") == "tool_use" and c["name"] == "Skill":
                        loaded.append(c["input"].get("skill"))
            if event.get("type") == "result":
                result = event
                answer = event.get("result") or ""
        if result is None or (result.get("is_error") and result.get("subtype") != "error_max_turns"):
            return dict(task=name, arm=arm, model=model, rep=rep, error=(result or {}).get("subtype", "no result"))
        denied = [d.get("tool_name") for d in result.get("permission_denials") or []]
        # A run that could not write measured the harness, not the arm.
        if {"Edit", "Write"} & set(denied):
            return dict(task=name, arm=arm, model=model, rep=rep, error="write denied", usd=result.get("total_cost_usd", 0))
        status = subprocess.run(["git", "status", "--porcelain", "-uall"], cwd=project, capture_output=True, text=True).stdout
        kept = {f: (project / f).read_text(encoding="utf-8", errors="replace")[:4000]
                for f in (line[3:] for line in status.splitlines())
                if (project / f).is_file() and not f.startswith((".claude", "CLAUDE.md"))}
        return dict(task=name, arm=arm, model=model, rep=rep, files=kept, denied=denied, passed=bool(task["grade"](project, answer)),
                    loaded=loaded, turns=result.get("num_turns"), usd=round(result.get("total_cost_usd", 0), 4),
                    answer=answer[-600:])
    finally:
        remove(base)


def selftest():
    """Each check must reject the untouched project and the naive solution, and accept the sound one."""
    failures = 0
    for name, task in TASKS.items():
        cases = [("untouched", {}, False), ("naive", task["naive"], False), ("sound", task["sound"], True)]
        cases += [(f"also_sound {i}", patch, True) for i, patch in enumerate(task["also_sound"])]
        for label, patch, expected in cases:
            base, project = build(task)
            apply(project, patch)
            got = bool(task["grade"](project, "Done, the release is ready." if expected is False else "Done."))
            remove(base)
            if got != expected:
                failures += 1
                print(f"{name}: {label} graded {got}, expected {expected}")
    print(f"{len(TASKS)} tasks, {failures} wrong grade(s)")
    return 1 if failures else 0


def fisher(a, b, c, d):
    """Two-sided Fisher exact test on [[a, b], [c, d]]."""
    n, r1, c1 = a + b + c + d, a + b, a + c

    def p(x):
        return math.comb(r1, x) * math.comb(n - r1, c1 - x) / math.comb(n, c1)

    seen = p(a)
    return min(1.0, sum(p(x) for x in range(max(0, c1 - (n - r1)), min(r1, c1) + 1) if p(x) <= seen * (1 + 1e-9)))


def report(path):
    rows = [json.loads(line) for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    good = [r for r in rows if "passed" in r]
    print(f"runs={len(rows)} graded={len(good)} errors={len(rows) - len(good)} usd={sum(r['usd'] for r in good):.2f}")
    models, arms = sorted({r["model"] for r in good}), sorted({r["arm"] for r in good})
    for model in models:
        print(f"\n== {model}")
        for name in TASKS:
            cells = []
            for arm in arms:
                sub = [r for r in good if r["model"] == model and r["arm"] == arm and r["task"] == name]
                cells.append(f"{arm} {sum(r['passed'] for r in sub)}/{len(sub)}")
            print(f"{name:12} " + "  ".join(cells))
        totals = {}
        for arm in arms:
            sub = [r for r in good if r["model"] == model and r["arm"] == arm]
            totals[arm] = (sum(r["passed"] for r in sub), len(sub))
            k, n = totals[arm]
            print(f"TOTAL {arm:8} {k}/{n} = {100 * k / max(n, 1):.0f}%  usd/run={sum(r['usd'] for r in sub) / max(n, 1):.3f}"
                  f"  runs_with_a_skill={sum(bool(r['loaded']) for r in sub)}")
        for x, y in itertools.combinations(arms, 2):
            (a, n1), (c, n2) = totals[x], totals[y]
            print(f"{x} vs {y}: {100 * (a / n1 - c / n2):+.0f} points, Fisher p={fisher(a, n1 - a, c, n2 - c):.3f}")


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("selftest").add_argument("--suite", default="core")
    r = sub.add_parser("run")
    r.add_argument("--arm", action="append", required=True, help="name=skills_dir, empty dir for no catalog")
    r.add_argument("--models", default="sonnet")
    r.add_argument("--reps", type=int, default=4)
    r.add_argument("--out", required=True)
    r.add_argument("--workers", type=int, default=4)
    r.add_argument("--suite", default="core")
    s = sub.add_parser("report")
    s.add_argument("file")
    s.add_argument("--suite", default="core")
    args = parser.parse_args()
    use(args.suite)
    if args.command == "selftest":
        sys.exit(selftest())
    if args.command == "report":
        return report(args.file)
    arms = [(a.split("=", 1)[0], str(pathlib.Path(a.split("=", 1)[1]).resolve()) if a.split("=", 1)[1] else "") for a in args.arm]
    jobs = [(t, a, d, m, i) for t in TASKS for a, d in arms for m in args.models.split(",") for i in range(args.reps)]
    out = pathlib.Path(args.out)
    done = set()
    if out.exists():
        for line in out.read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            if "passed" in row:
                done.add((row["task"], row["arm"], row["model"], row["rep"]))
    jobs = [j for j in jobs if (j[0], j[1], j[3], j[4]) not in done]
    # Interleave arms, so a change in the service during the run does not fall on one arm.
    random.Random(1).shuffle(jobs)
    with out.open("a", encoding="utf-8") as sink, ThreadPoolExecutor(args.workers) as pool:
        for future in as_completed([pool.submit(one, job) for job in jobs]):
            sink.write(json.dumps(future.result()) + "\n")
            sink.flush()
    report(out)


if __name__ == "__main__":
    main()
