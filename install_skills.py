#!/usr/bin/env python3
"""Install the skills of this pack into an agent's skills folder, on Windows, macOS or Linux. Standard library only.

    python install_skills.py --project [DIR]    # DIR/.claude/skills (DIR defaults to the current folder)
    python install_skills.py --user             # ~/.claude/skills, for every project of this user
    python install_skills.py --target PATH      # any skills folder
    add --agent NAME to install for another host (codex, cursor, copilot, gemini, kiro, ...; see AGENTS below),
    --dry-run to see what would happen, --force to overwrite a skill that already exists and differs

Skills are copied flat (`<skills folder>/<name>/`) whatever their category folder in the pack, because hosts discover
skills one level deep. Existing skills with other names are never touched. A skill that exists and differs is skipped unless you pass --force.
After copying, every installed file is compared with MANIFEST.sha256 of the pack. On Linux and macOS use `python3` if `python`
is not found. Exit code 1 when a file could not be installed or verified.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import pathlib
import shutil
import sys
from collections.abc import Callable

from check_skills import skill_folders, stored_bytes

PACK_DIR = pathlib.Path(__file__).resolve().parent
SOURCE = PACK_DIR / "skills"


def _devin_user(home: pathlib.Path) -> pathlib.Path:
    if sys.platform == "win32":
        return pathlib.Path(os.environ.get("APPDATA") or home / "AppData" / "Roaming") / "devin" / "skills"
    return home / ".config" / "devin" / "skills"


def _dsh_user(home: pathlib.Path) -> pathlib.Path:
    return pathlib.Path(os.environ.get("DSH_HOME") or home / ".dsh") / "skills"


# Same table as INSTALL_HOSTS in src/mcp-core.mjs (test/install-targets.test.mjs checks they agree):
# agent -> (project folder relative to DIR, user folder from the home directory).
AGENTS: dict[str, tuple[str, Callable[[pathlib.Path], pathlib.Path]]] = {
    "claude": (".claude/skills", lambda h: h / ".claude" / "skills"),
    "antigravity": (".agents/skills", lambda h: h / ".gemini" / "config" / "skills"),
    "agents": (".agents/skills", lambda h: h / ".agents" / "skills"),
    "codex": (".agents/skills", lambda h: h / ".agents" / "skills"),
    "cursor": (".cursor/skills", lambda h: h / ".cursor" / "skills"),
    "copilot": (".github/skills", lambda h: h / ".copilot" / "skills"),
    "devin": (".devin/skills", _devin_user),
    "dsh": (".dsh/skills", _dsh_user),
    "gemini": (".gemini/skills", lambda h: h / ".gemini" / "skills"),
    "grok": (".grok/skills", lambda h: h / ".grok" / "skills"),
    "hermes": (".hermes/skills", lambda h: h / ".hermes" / "skills"),
    "kiro": (".kiro/skills", lambda h: h / ".kiro" / "skills"),
    "opencode": (".opencode/skills", lambda h: h / ".config" / "opencode" / "skills"),
    "qoder": (".qoder/skills", lambda h: h / ".qoder" / "skills"),
    "rovodev": (".rovodev/skills", lambda h: h / ".rovodev" / "skills"),
    "vibe": (".vibe/skills", lambda h: h / ".vibe" / "skills"),
}


def sha(path: pathlib.Path) -> str:
    return hashlib.sha256(stored_bytes(path.read_bytes())).hexdigest()


def tree_hashes(folder: pathlib.Path) -> dict[str, str]:
    return {
        p.relative_to(folder).as_posix(): sha(p)
        for p in sorted(folder.rglob("*"))
        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"
    }


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Install the skills of this pack.")
    where = parser.add_mutually_exclusive_group(required=True)
    where.add_argument("--project", nargs="?", const=".", metavar="DIR", help="install into DIR/.claude/skills (or the --agent folder)")
    where.add_argument("--user", action="store_true", help="install into ~/.claude/skills (or the --agent folder)")
    where.add_argument("--target", metavar="PATH", help="install into this skills folder (--agent is ignored)")
    parser.add_argument("--agent", choices=sorted(AGENTS), default="claude", help="host whose skills folder --project/--user use")
    parser.add_argument("--scope", action="append", metavar="SCOPE", help="only install skills from numbered scope folder(s), e.g. 01-dev")
    parser.add_argument("--dry-run", action="store_true", help="show what would happen, change nothing")
    parser.add_argument("--force", action="store_true", help="overwrite a skill that exists and differs")
    return parser.parse_args(argv)


def destination(args: argparse.Namespace) -> pathlib.Path:
    project_dir, user_dir = AGENTS[args.agent]
    if args.user:
        return user_dir(pathlib.Path.home())
    if args.target:
        return pathlib.Path(args.target).expanduser()
    return pathlib.Path(args.project).expanduser() / project_dir


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    if not SOURCE.is_dir():
        print(f"FAILED: {SOURCE} not found: run this script from the unzipped pack folder")
        return 1
    target = destination(args).resolve()
    problems: list[str] = []
    skipped: set[str] = set()
    installed = 0
    scopes = set(args.scope) if args.scope else None
    if scopes:
        known = {p.name for p in SOURCE.iterdir() if p.is_dir()} if SOURCE.is_dir() else set()
        unknown = sorted(scopes - known)
        if unknown:
            print(f"FAILED: unknown --scope value(s): {', '.join(unknown)}")
            return 1
    skills = skill_folders(SOURCE, scopes=scopes)[0]
    if scopes and not skills:
        print(f"FAILED: no skills matched --scope {', '.join(sorted(scopes))}")
        return 1
    for skill in skills:
        dest = target / skill.name
        exists = dest.exists() or dest.is_symlink()
        if exists and dest.is_dir() and not dest.is_symlink() and tree_hashes(dest) == tree_hashes(skill):
            print(f"  up to date  {skill.name}")
            continue
        if exists and not args.force:
            print(f"  SKIPPED     {skill.name}: exists and differs (use --force to overwrite)")
            skipped.add(skill.name)
            continue
        print(f"  {'would install' if args.dry_run else 'install'}  {skill.name}{' (overwrite)' if exists else ''}")
        installed += 1
        if args.dry_run:
            continue
        if dest.is_symlink() or dest.is_file():
            dest.unlink()
        elif dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(skill, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    if not args.dry_run:
        manifest = PACK_DIR / "MANIFEST.sha256"
        manifest_map: dict[str, str] = {}
        if manifest.is_file():
            for line in manifest.read_text(encoding="utf-8").splitlines():
                if "  " in line:
                    digest, _, name = line.partition("  ")
                    manifest_map[name] = digest
        else:
            problems.append("MANIFEST.sha256 missing; cannot verify installed files")
        for skill in skills:
            if skill.name in skipped:
                continue
            prefix = skill.relative_to(PACK_DIR).as_posix() + "/"
            dest = target / skill.name
            for copied in sorted(p for p in dest.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"):
                rel = prefix + copied.relative_to(dest).as_posix()
                expected = manifest_map.get(rel)
                if expected is None:
                    problems.append(f"{rel}: missing from MANIFEST.sha256")
                elif sha(copied) != expected:
                    problems.append(f"{rel}: differs from the pack after copying")
    for line in problems:
        print(f"  [FAIL] {line}")
    print(f"{'DRY RUN' if args.dry_run else 'OK' if not problems else 'FAILED'}: {installed} skill(s) installed into {target}")
    if not args.dry_run:
        print("Restart the agent so the skills load.")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
