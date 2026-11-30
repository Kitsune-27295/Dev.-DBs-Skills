#!/usr/bin/env python3
"""Read-only checks of a repository's branch chain, before a commit, push or merge. Standard library plus the git program.

    python -I scripts/craft_git_chain_check.py REPO [--expect-branch NAME] [--default-branch main] [--remote origin]
        [--stale-commits 20] [--all-branches] [--tested-sha SHA] [--ref REF] [--ancestor FIX RELEASE]
        [--tables FILE ...] [--json] [--strict]

It runs only allow-listed read-only git subcommands (rev-parse, symbolic-ref, for-each-ref, rev-list, merge-base, status,
diff --name-only, ls-files, stash list, config --get), with optional locks, pager, prompts, hooks and fsmonitor
disabled. It never fetches, so remote facts are as fresh as your last fetch; say that in any report. Run it only on a
repository you own: git reads that repository's configuration.

Rules (error unless marked warning):
  G001 you are on the default branch and it has local commits the upstream lacks (a commit landed on main)
  G002 detached HEAD (warning)                 G003 uncommitted or untracked files are present (warning)
  G004 branch name lacks a type prefix (warning)     G005 a branch has unpushed commits or no upstream (warning)
  G006 a branch has diverged from its upstream (needs a decision, never a blind force-push)
  G007 branch base is far behind the default branch (warning; --stale-commits)
  G008 upstream branch is gone (warning: maybe merged)
  G009 a manifest changed without its lockfile (committed versus the default branch, staged or in the tree)
  G010 stash entries exist (warning)           G011 --expect-branch differs from the current branch
  G012 --tested-sha differs from the commit at --ref (default HEAD): the tested commit is not what would be merged
  G013 --ancestor FIX RELEASE: the fix is not contained in the release
  G014 a working-tree file has CRLF where the index has LF (a line-ending rewrite, warning)
  G015 --tables: a Markdown table repeats a first-column name (a conflict resolved by keeping both rows, warning)
Exit codes: 0 clean (warnings allowed unless --strict); 1 rule violations; 2 usage error or not a repository.
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import subprocess
import sys

sys.dont_write_bytecode = True

PREFIXES = ("feature/", "bugfix/", "hotfix/", "refactor/", "docs/", "test/", "chore/")
LOCKFILES = {
    "Cargo.toml": ["Cargo.lock"],
    "package.json": ["package-lock.json", "pnpm-lock.yaml", "yarn.lock", "bun.lockb", "bun.lock"],
    "pyproject.toml": ["uv.lock", "poetry.lock", "pdm.lock"],
    "go.mod": ["go.sum"],
    "Gemfile": ["Gemfile.lock"],
    "composer.json": ["composer.lock"],
}
READ_ONLY = {"rev-parse", "symbolic-ref", "for-each-ref", "rev-list", "merge-base", "status", "diff", "ls-files", "stash", "config", "show-ref", "cat-file"}


class GitError(RuntimeError):
    pass


class Repo:
    def __init__(self, path: str):
        self.path = path
        self.env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", GIT_PAGER="cat", GIT_TERMINAL_PROMPT="0", GIT_ASKPASS="echo")

    def git(self, *args: str, check: bool = True) -> tuple[int, str]:
        if args[0] not in READ_ONLY or (args[0] == "stash" and args[1:2] != ("list",)) \
                or (args[0] == "config" and "--get" not in args):
            raise GitError(f"refusing non-read-only git command: {' '.join(args[:2])}")
        cmd = ["git", "--no-pager", "-C", self.path, "-c", "core.fsmonitor=false", "-c", "core.hooksPath=" + os.devnull, *args]
        try:
            done = subprocess.run(cmd, capture_output=True, text=True, env=self.env, timeout=60)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise GitError(str(exc)) from exc
        if check and done.returncode != 0:
            raise GitError(done.stderr.strip() or f"git {args[0]} failed")
        return done.returncode, done.stdout.strip()

    def lines(self, *args: str) -> list[str]:
        out = self.git(*args)[1]
        return [x for x in out.splitlines() if x]


def default_branch(repo: Repo, remote: str, given: str | None) -> str:
    if given:
        return given
    code, out = repo.git("symbolic-ref", "--quiet", f"refs/remotes/{remote}/HEAD", check=False)
    if code == 0 and out:
        return out.rsplit("/", 1)[-1]
    for name in ("main", "master"):
        if repo.git("rev-parse", "--verify", "--quiet", f"refs/heads/{name}", check=False)[0] == 0:
            return name
    return "main"


def run_checks(repo: Repo, opts) -> list[dict]:
    problems: list[dict] = []

    def add(rule, message, severity="error"):
        problems.append({"rule": rule, "severity": severity, "message": message})

    repo.git("rev-parse", "--git-dir")
    default = default_branch(repo, opts.remote, opts.default_branch)
    code, current = repo.git("symbolic-ref", "--quiet", "--short", "HEAD", check=False)
    current = current if code == 0 else ""
    if not current:
        add("G002", "detached HEAD: commits made here belong to no branch", "warning")
    if opts.expect_branch and current != opts.expect_branch:
        add("G011", f"expected branch `{opts.expect_branch}` but HEAD is `{current or 'detached'}`")
    dirty = repo.lines("status", "--porcelain=v1")
    if dirty:
        untracked = sum(1 for d in dirty if d.startswith("??"))
        add("G003", f"{len(dirty)} path(s) changed or untracked ({untracked} untracked): commit, or stash with -u, before switching", "warning")

    refs = repo.lines("for-each-ref", "--format=%(refname:short)%09%(upstream:short)%09%(upstream:track)", "refs/heads")
    names = [r.split("\t")[0] for r in refs]
    for ref in refs:
        parts = ref.split("\t") + ["", ""]
        name, upstream, track = parts[0], parts[1], parts[2]
        if not opts.all_branches and name not in (current, default):
            continue
        is_default = name == default
        if not is_default and not name.startswith(PREFIXES):
            add("G004", f"branch `{name}` lacks a type prefix ({', '.join(PREFIXES)})", "warning")
        if "gone" in track:
            add("G008", f"upstream of `{name}` is gone; it may be merged, check before reusing the name", "warning")
            continue
        if not upstream:
            if not is_default:
                add("G005", f"branch `{name}` has no upstream: nothing of it is pushed", "warning")
            continue
        ahead, behind = (int(x) for x in repo.git("rev-list", "--left-right", "--count", f"{name}...{upstream}")[1].split())
        if ahead and behind:
            add("G006", f"`{name}` has diverged from `{upstream}` ({ahead} ahead, {behind} behind): decide, do not force-push blindly")
        elif ahead and is_default:
            add("G001", f"default branch `{name}` has {ahead} local commit(s) the upstream lacks" + (" and is checked out" if name == current else ""))
        elif ahead:
            add("G005", f"branch `{name}` has {ahead} unpushed commit(s)", "warning")

    base_ref = f"{opts.remote}/{default}"
    have_base = repo.git("rev-parse", "--verify", "--quiet", f"refs/remotes/{base_ref}", check=False)[0] == 0
    if not have_base and default in names:
        base_ref, have_base = default, True
    if have_base and current and current != default:
        _, merge_base = repo.git("merge-base", "HEAD", base_ref, check=False)
        if merge_base:
            behind = int(repo.git("rev-list", "--count", f"{merge_base}..{base_ref}")[1])
            if behind > opts.stale_commits:
                add("G007", f"`{current}` forked {behind} commits behind `{base_ref}` (limit {opts.stale_commits}): rebase or merge before review", "warning")
        changed = set(repo.lines("diff", "--name-only", f"{base_ref}...HEAD"))
    else:
        changed = set()
    changed |= set(repo.lines("diff", "--name-only", "--cached")) | set(repo.lines("diff", "--name-only"))
    tracked = set(repo.lines("ls-files"))
    for manifest, locks in LOCKFILES.items():
        for path in sorted(p for p in changed if p == manifest or p.endswith("/" + manifest)):
            folder = path[: -len(manifest)]
            folders = [folder]
            while folders[-1]:
                folders.append(folders[-1].rstrip("/").rpartition("/")[0] + ("/" if "/" in folders[-1].rstrip("/") else ""))
            present = [f + lock for f in folders for lock in locks if f + lock in tracked]
            if present and not any(p in changed for p in present):
                add("G009", f"`{path}` changed but its lockfile ({present[0]}) did not: stage both")
    stashes = repo.lines("stash", "list")
    if stashes:
        add("G010", f"{len(stashes)} stash entr{'y' if len(stashes) == 1 else 'ies'}: confirm none holds work you still need", "warning")
    for line in repo.lines("ls-files", "--eol", "-m"):
        if line.startswith("i/lf") and "w/crlf" in line:
            add("G014", "line endings rewritten to CRLF in " + line.split("\t")[-1], "warning")
    if opts.tested_sha:
        code, head = repo.git("rev-parse", "--verify", "--quiet", (opts.ref or "HEAD") + "^{commit}", check=False)
        tested = opts.tested_sha.lower()
        if code != 0 or len(tested) < 7 or not head.startswith(tested):
            add("G012", f"`{opts.ref or 'HEAD'}` is {head[:12] or 'unknown'}, not the tested {opts.tested_sha[:12]}: merge only the tested commit")
    if opts.ancestor:
        fix, release = opts.ancestor
        code = repo.git("merge-base", "--is-ancestor", fix, release, check=False)[0]
        if code == 1:
            add("G013", f"`{fix}` is not contained in `{release}`: a report against newer code does not describe that release")
        elif code != 0:
            add("G013", f"could not compare `{fix}` with `{release}` (unknown ref?)")
    for table_file in opts.tables or []:
        problems += duplicate_rows(table_file)
    return problems


def duplicate_rows(path: str) -> list[dict]:
    try:
        text = pathlib.Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return [{"rule": "G015", "severity": "error", "message": f"cannot read {path}: {exc}"}]
    found, seen, in_table = [], {}, False
    for number, line in enumerate(text.splitlines(), 1):
        if "|" in line and line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not in_table:
                in_table, seen = True, {}
                continue
            if re.fullmatch(r":?-{2,}:?", cells[0]) or not cells[0]:
                continue
            key = cells[0].lower()
            if key in seen:
                found.append({"rule": "G015", "severity": "warning",
                              "message": f"{pathlib.Path(path).name}:{number} repeats first-column name `{cells[0]}` of line {seen[key]}"})
            seen[key] = number
        else:
            in_table = False
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only checks of a repository's branch chain.")
    parser.add_argument("repo")
    parser.add_argument("--expect-branch")
    parser.add_argument("--default-branch")
    parser.add_argument("--remote", default="origin")
    parser.add_argument("--stale-commits", type=int, default=20)
    parser.add_argument("--all-branches", action="store_true")
    parser.add_argument("--tested-sha")
    parser.add_argument("--ref")
    parser.add_argument("--ancestor", nargs=2, metavar=("FIX", "RELEASE"))
    parser.add_argument("--tables", nargs="+")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true", help="warnings also fail the run")
    args = parser.parse_args(argv)
    if not pathlib.Path(args.repo).is_dir():
        print(f"craft_git_chain_check: not a folder: {args.repo}", file=sys.stderr)
        return 2
    try:
        problems = run_checks(Repo(args.repo), args)
    except GitError as exc:
        print(f"craft_git_chain_check: {exc}", file=sys.stderr)
        return 2
    errors = [p for p in problems if p["severity"] == "error"]
    failing = problems if args.strict else errors
    if args.json:
        print(json.dumps({"tool": "craft_git_chain_check", "errors": len(errors), "warnings": len(problems) - len(errors),
                          "note": "local refs only; no fetch was made", "problems": problems}, indent=2))
    else:
        for p in problems:
            print(f"{p['severity']:<7} {p['rule']}: {p['message']}")
        print(f"{len(errors)} error(s), {len(problems) - len(errors)} warning(s); local refs only, no fetch was made")
    return 1 if failing else 0


if __name__ == "__main__":
    raise SystemExit(main())
