#!/usr/bin/env python3
"""Report whether the program a Craft Anything stack builds with exists on PATH.

Standard library only. It only DETECTS and REPORTS: it never runs a build, never installs,
never downloads, uses no network and edits no config.

    python check_toolchains.py --list                      # known stack ids
    python check_toolchains.py rust-egui react-vite        # check these stacks
    python check_toolchains.py go --project path/to/app    # also look for wrappers in a project
    python check_toolchains.py go --json                   # machine-readable output
    python check_toolchains.py --selftest                  # built-in tests, run before trusting a result

Exit codes: 0 every required program was found, 1 at least one is missing, 2 usage error.

The table below is a hand-copied summary of the stack catalog and toolchain table of Craft Anything
(program of each build command). It has NO version pins, because the product has none. If the
product changes, this table is stale: confirm with `craft-anything-cli doctor` and
`craft-anything-cli capabilities`, which report engines and tools as the product sees them.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import stat
import sys
import tempfile
from pathlib import Path

# id -> (display name, groups of alternatives, note). A group is a list of program names; the group
# passes when ANY name in it is found. A stack passes when EVERY group passes. Programs are the first
# word of the toolchain build command. `None` for groups means "nothing to look up on PATH".
STACKS: dict[str, tuple[str, list[list[str]] | None, str]] = {
    "builders-choice": ("Builder's choice (default for sites)", [["npm"]],
                        "The builder may pick another stack when the request names one; npm covers the site default."),
    "phaser": ("Phaser", [["npm"]], ""),
    "bevy": ("Bevy", [["cargo"]], "Install Rust from rustup.rs if missing."),
    "electron": ("Electron", [["npm"]], ""),
    "nextjs-typescript": ("Next.js + TypeScript", [["npm"]], ""),
    "python": ("Python", [["python3", "python"]], "On Windows the product uses `python`, elsewhere `python3`."),
    "go": ("Go", [["go"]], ""),
    "csharp-dotnet": ("C# (.NET)", [["dotnet"]], ""),
    "java": ("Java", [["mvn", "gradle"]], "Either Maven or Gradle; a project wrapper (mvnw, gradlew) also counts with --project."),
    "react-vite": ("React + TypeScript (Vite)", [["npm"]], ""),
    "plain-html-css": ("Plain HTML and CSS", None, "No build step; index.html must exist and be non-empty."),
    "rust-console": ("Rust (console)", [["cargo"]], "Install Rust from rustup.rs if missing."),
    "rust-macroquad": ("Rust + macroquad", [["cargo"]], "Install Rust from rustup.rs if missing."),
    "rust-egui": ("Rust + egui (eframe)", [["cargo"]], "Install Rust from rustup.rs if missing."),
    "unity": ("Unity", None, "An editor, set in the product's engine settings; not detectable from PATH. Ask `capabilities` (engines[].found)."),
    "unreal": ("Unreal Engine", None, "An editor, set in the product's engine settings; not detectable from PATH. Ask `capabilities` (engines[].found)."),
    "godot": ("Godot", None, "An editor, set in the product's engine settings; not detectable from PATH. Ask `capabilities` (engines[].found)."),
    "shadcn-ui": ("Library: shadcn/ui", [["npm"], ["npx"]], "Only with Next.js, Vite, Electron or Builder's choice."),
    "tailwind-css": ("Library: Tailwind CSS", [["npm"]], "Only with Next.js, Vite, Electron or Builder's choice."),
}

# Project-local wrappers the product prefers over PATH, relative to the project folder.
LOCAL_WRAPPERS: dict[str, list[str]] = {
    "mvn": ["mvnw", "mvnw.cmd"],
    "gradle": ["gradlew", "gradlew.bat"],
    "python3": [".venv/bin/python", "venv/bin/python", ".venv/Scripts/python.exe", "venv/Scripts/python.exe"],
    "python": [".venv/bin/python", "venv/bin/python", ".venv/Scripts/python.exe", "venv/Scripts/python.exe"],
}


def find_program(name: str, search_path: str | None, project: Path | None) -> str | None:
    """Return where `name` was found (project wrapper first, then PATH) or None."""
    if project is not None:
        for rel in LOCAL_WRAPPERS.get(name, []):
            candidate = project / rel
            if candidate.is_file():
                return str(candidate)
    return shutil.which(name, path=search_path)


def check_stack(stack_id: str, search_path: str | None = None, project: Path | None = None) -> dict:
    """Check one stack id. Raises KeyError for an unknown id."""
    display, groups, note = STACKS[stack_id]
    result = {"stack": stack_id, "name": display, "ok": True, "programs": [], "note": note, "detectable": groups is not None}
    for group in groups or []:
        found = None
        for name in group:
            found = find_program(name, search_path, project)
            if found:
                result["programs"].append({"want": "|".join(group), "found": name, "path": found})
                break
        if not found:
            result["ok"] = False
            result["programs"].append({"want": "|".join(group), "found": None, "path": None})
    return result


def render(results: list[dict]) -> str:
    lines = []
    for r in results:
        if not r["detectable"]:
            status = "n/a "
        else:
            status = "ok  " if r["ok"] else "MISS"
        lines.append(f"[{status}] {r['stack']}: {r['name']}")
        for p in r["programs"]:
            where = p["path"] if p["found"] else "not found on PATH"
            lines.append(f"        {p['want']}: {where}")
        if r["note"]:
            lines.append(f"        note: {r['note']}")
    return "\n".join(lines)


def _make_executable(path: Path) -> None:
    path.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def selftest() -> int:
    failures: list[str] = []

    def expect(cond: bool, label: str) -> None:
        if not cond:
            failures.append(label)

    with tempfile.TemporaryDirectory() as tmp:
        bindir = Path(tmp) / "bin"
        bindir.mkdir()
        suffix = ".cmd" if os.name == "nt" else ""
        _make_executable(bindir / f"cargo{suffix}")
        _make_executable(bindir / f"mvn{suffix}")
        path = str(bindir)
        r = check_stack("rust-egui", path)
        expect(r["ok"] and r["programs"][0]["found"] == "cargo", "cargo present -> rust-egui ok")
        r = check_stack("go", path)
        expect(not r["ok"] and r["programs"][0]["path"] is None, "go absent -> missing")
        r = check_stack("java", path)
        expect(r["ok"] and r["programs"][0]["found"] == "mvn", "mvn counts for java (alternative group)")
        r = check_stack("shadcn-ui", path)
        expect(not r["ok"] and len(r["programs"]) == 2, "shadcn-ui needs npm AND npx; both missing")
        r = check_stack("unity", path)
        expect(r["ok"] and not r["detectable"], "engines are n/a, never a false failure")
        r = check_stack("plain-html-css", path)
        expect(r["ok"] and not r["detectable"], "plain html needs no program")
        proj = Path(tmp) / "proj"
        proj.mkdir()
        _make_executable(proj / "gradlew")
        r = check_stack("java", str(Path(tmp) / "empty"), proj)
        expect(r["ok"] and r["programs"][0]["found"] == "gradle", "project wrapper counts when PATH has none")
        try:
            check_stack("nope", path)
            expect(False, "unknown id must raise KeyError")
        except KeyError:
            pass
        expect("MISS" in render([check_stack("go", path)]), "render flags a missing program")
        expect(all(isinstance(v[0], str) for v in STACKS.values()), "table well formed")
    if failures:
        for f in failures:
            print(f"SELFTEST FAIL: {f}")
        return 1
    print(f"selftest ok: {len(STACKS)} stacks in table")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("stacks", nargs="*", help="stack ids (see --list)")
    parser.add_argument("--list", action="store_true", help="print the known stack ids and exit")
    parser.add_argument("--project", type=Path, help="project folder, to also look for wrappers such as mvnw or .venv")
    parser.add_argument("--json", action="store_true", help="print JSON instead of text")
    parser.add_argument("--selftest", action="store_true", help="run the built-in tests")
    args = parser.parse_args(argv)
    if args.selftest:
        return selftest()
    if args.list:
        for key, (display, _, _) in STACKS.items():
            print(f"{key}\t{display}")
        return 0
    if not args.stacks:
        parser.print_usage(sys.stderr)
        print("error: give at least one stack id, or --list to see them.", file=sys.stderr)
        return 2
    unknown = [s for s in args.stacks if s not in STACKS]
    if unknown:
        print(f"error: unknown stack id(s): {', '.join(unknown)}. Run with --list to see the valid ids.", file=sys.stderr)
        return 2
    if args.project is not None and not args.project.is_dir():
        print(f"error: --project {args.project} is not a folder.", file=sys.stderr)
        return 2
    results = [check_stack(s, None, args.project) for s in args.stacks]
    print(json.dumps(results, indent=2) if args.json else render(results))
    return 0 if all(r["ok"] for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
