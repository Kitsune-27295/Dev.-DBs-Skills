#!/usr/bin/env python3
"""Fast-forward the MCP install clone to origin/main after a merge. Standard library only.

    python sync_mcp.py                    # default clone: ~/.gemini/mcp-servers/dev-dbs-skills
    python sync_mcp.py --dir <path>       # another clone (or set DEV_DBS_MCP_DIR)
    python sync_mcp.py --selftest         # built-in test on temporary repositories

The MCP server reads skills from that clone on every call, so a fast-forward is enough: no restart.
It refuses a clone with local changes or one that cannot fast-forward, then runs `check_skills.py skills`
inside the clone and prints the skill count. Exit 1 on any refusal or failed check.
"""

from __future__ import annotations

import argparse
import os
import pathlib
import subprocess
import sys
import tempfile


def git(repo: pathlib.Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def sync(repo: pathlib.Path, check: bool = True) -> tuple[bool, str]:
    if not (repo / ".git").exists():
        return False, f"{repo} is not a git clone"
    st = git(repo, "status", "--porcelain")
    if st.returncode:
        return False, f"git status failed: {(st.stderr or st.stdout).strip()}"
    dirty = st.stdout.strip()
    if dirty:
        return False, f"{repo} has local changes; commit or discard them first:\n{dirty}"
    for step in (("fetch", "--prune", "origin"), ("merge", "--ff-only", "origin/main")):
        r = git(repo, *step)
        if r.returncode:
            return False, f"git {' '.join(step)} failed: {(r.stderr or r.stdout).strip()}"
    log_res = git(repo, "log", "--oneline", "-1")
    head = log_res.stdout.strip() if log_res.returncode == 0 else "(unknown)"
    count = sum(1 for _ in (repo / "skills").rglob("SKILL.md")) if (repo / "skills").is_dir() else 0
    if check and (repo / "check_skills.py").is_file():
        r = subprocess.run(
            [sys.executable, "check_skills.py", "skills"],
            cwd=repo,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if r.returncode:
            combined = (r.stderr or "") + (r.stdout or "")
            return False, f"check_skills.py failed in {repo}:\n{combined[-600:]}"
    return True, f"{repo} at {head}; {count} skill(s)"


def selftest() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        origin, work, mcp = root / "origin.git", root / "work", root / "mcp"
        run = lambda *a, cwd=None: subprocess.run(a, cwd=cwd, capture_output=True, text=True, check=True)
        run("git", "init", "-q", "--bare", "-b", "main", str(origin))
        run("git", "clone", "-q", str(origin), str(work))
        for r in (work,):
            run("git", "-C", str(r), "config", "user.email", "t@example.com")
            run("git", "-C", str(r), "config", "user.name", "t")
        (work / "skills" / "a" / "one").mkdir(parents=True)
        (work / "skills" / "a" / "one" / "SKILL.md").write_text("x\n", encoding="utf-8")
        run("git", "-C", str(work), "add", "--", "skills")
        run("git", "-C", str(work), "commit", "-q", "-m", "one")
        run("git", "-C", str(work), "push", "-q", "origin", "main")
        run("git", "clone", "-q", str(origin), str(mcp))
        (work / "skills" / "a" / "two").mkdir()
        (work / "skills" / "a" / "two" / "SKILL.md").write_text("y\n", encoding="utf-8")
        run("git", "-C", str(work), "add", "--", "skills")
        run("git", "-C", str(work), "commit", "-q", "-m", "two")
        run("git", "-C", str(work), "push", "-q", "origin", "main")
        ok, msg = sync(mcp, check=False)
        good = ok and "2 skill(s)" in msg
        (mcp / "skills" / "a" / "one" / "SKILL.md").write_text("changed\n", encoding="utf-8")
        refused, why = sync(mcp, check=False)
        bad = not refused and "local changes" in why
        notrepo, _ = sync(root / "nowhere", check=False)
    if good and bad and not notrepo:
        print("selftest OK: fast-forwarded to 2 skills, refused a dirty clone, refused a non-clone")
        return 0
    print(f"selftest FAILED: ff={good} ({msg}), dirty-refused={bad} ({why}), non-repo-refused={not notrepo}")
    return 1


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dir", default=os.environ.get("DEV_DBS_MCP_DIR", str(pathlib.Path.home() / ".gemini" / "mcp-servers" / "dev-dbs-skills")))
    p.add_argument("--selftest", action="store_true")
    a = p.parse_args(argv)
    if a.selftest:
        return selftest()
    ok, msg = sync(pathlib.Path(a.dir).expanduser())
    print(("OK: " if ok else "FAILED: ") + msg)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
