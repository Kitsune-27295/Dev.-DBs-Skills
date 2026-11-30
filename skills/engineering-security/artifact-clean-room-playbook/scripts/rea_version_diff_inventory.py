#!/usr/bin/env python3
"""Compare two versions of an artifact by member path, size and SHA-256, without extracting or running anything.

    python -I scripts/rea_version_diff_inventory.py OLD NEW [--json] [--strip N] [--ignore GLOB ...] [--limit N]
                                                    [--hash-budget BYTES] [--no-hash]

OLD and NEW are each a folder (an unpacked install) or a zip, tar or Electron asar archive. Members are hashed in memory
(archives) or read in chunks (folders); symbolic links in a folder are listed as skipped, never followed. Output groups:
  added      path only in NEW
  removed    path only in OLD
  changed    same path, different content (or size, when the hash budget ran out: marked `size-only`)
  renamed    candidates: same content digest under a different path (a candidate, not proof of a rename)
  unchanged  counts only
A members list is a path-level inventory. It says nothing about behaviour: a changed file is a candidate for a changed
behaviour, an unchanged path may still load different data, and members left unhashed are unknown, not unchanged.
--strip N drops N leading path segments from every path first (compare `app-1.0/x` with `app-1.1/x`). --ignore skips
paths matching a glob (for example `*.map`); ignored counts are printed so the omission stays visible.
Exit codes: 0 no differences and nothing unknown; 1 differences or unknown members; 2 usage error or unreadable input.
"""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import importlib.util
import json
import os
import pathlib
import sys

sys.dont_write_bytecode = True

DEFAULT_BUDGET = 512 * 1024**2
MAX_FILES = 200_000


def _sibling(name: str):
    path = pathlib.Path(__file__).resolve().with_name(f"{name}.py")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


class InputError(Exception):
    pass


def _clean(name: str, strip: int) -> str:
    parts = [p for p in name.replace("\\", "/").split("/") if p not in ("", ".")]
    return "/".join(parts[strip:])


def _hash_file(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def inventory_folder(root: pathlib.Path, strip: int, budget: int, do_hash: bool) -> tuple[dict, list[str]]:
    items: dict[str, dict] = {}
    skipped: list[str] = []
    for current, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if not os.path.islink(os.path.join(current, d)))
        for name in sorted(files):
            full = pathlib.Path(current) / name
            rel = _clean(full.relative_to(root).as_posix(), strip)
            if not rel:
                continue
            if full.is_symlink() or not full.is_file():
                skipped.append(rel)
                continue
            if len(items) >= MAX_FILES:
                raise InputError("more than 200000 files; narrow the input")
            size = full.stat().st_size
            entry = {"size": size, "sha256": None}
            if do_hash and size <= budget:
                entry["sha256"] = _hash_file(full)
                budget -= size
            items[rel] = entry
    return items, skipped


def inventory_archive(path: pathlib.Path, strip: int, budget: int, do_hash: bool) -> tuple[dict, list[str]]:
    module = _sibling("archive_inventory")
    try:
        inv = module.list_archive(path)
        if do_hash:
            module.HASH_BUDGET = budget
            module.hash_members(path, inv)
    except module.ArchiveError as exc:
        raise InputError(str(exc)) from exc
    items: dict[str, dict] = {}
    skipped: list[str] = []
    for entry in inv.entries:
        rel = _clean(entry.name, strip)
        if not rel or entry.kind == "dir":
            continue
        unsafe = set(entry.flags) & {"absolute", "traversal", "nul", "encrypted", "out_of_range"}
        if entry.kind != "file" or unsafe:
            skipped.append(rel + (f" [{','.join(sorted(unsafe))}]" if unsafe else ""))
            continue
        digest = entry.extra.get("sha256")
        items[rel] = {"size": entry.size, "sha256": digest if isinstance(digest, str) and len(digest) == 64 else None}
    return items, skipped


def load(path_text: str, strip: int, budget: int, do_hash: bool) -> tuple[dict, list[str]]:
    path = pathlib.Path(path_text)
    if path.is_symlink():
        raise InputError("refusing a symbolic link")
    if path.is_dir():
        return inventory_folder(path, strip, budget, do_hash)
    if path.is_file():
        return inventory_archive(path, strip, budget, do_hash)
    raise InputError("not a folder or file")


def compare(old: dict, new: dict, ignore: list[str]) -> dict:
    def ignored(name: str) -> bool:
        return any(fnmatch.fnmatch(name, pat) or fnmatch.fnmatch(name.rsplit("/", 1)[-1], pat) for pat in ignore)

    old_names = {n for n in old if not ignored(n)}
    new_names = {n for n in new if not ignored(n)}
    added = sorted(new_names - old_names)
    removed = sorted(old_names - new_names)
    changed, unchanged, unknown = [], 0, []
    for name in sorted(old_names & new_names):
        a, b = old[name], new[name]
        if a["sha256"] and b["sha256"]:
            if a["sha256"] == b["sha256"]:
                unchanged += 1
            else:
                changed.append({"path": name, "old_size": a["size"], "new_size": b["size"], "basis": "sha256"})
        elif a["size"] != b["size"]:
            changed.append({"path": name, "old_size": a["size"], "new_size": b["size"], "basis": "size-only"})
        else:
            unknown.append(name)
    by_hash_old = {}
    for name in removed:
        if old[name]["sha256"]:
            by_hash_old.setdefault(old[name]["sha256"], []).append(name)
    renamed = []
    for name in added:
        digest = new[name]["sha256"]
        if digest and digest in by_hash_old:
            renamed.append({"old": by_hash_old[digest][0], "new": name, "sha256": digest})
    return {
        "added": added,
        "removed": removed,
        "changed": changed,
        "renamed_candidates": renamed,
        "unchanged_count": unchanged,
        "unknown_equal_size_unhashed": unknown,
        "ignored": {"old": len(old) - len(old_names), "new": len(new) - len(new_names)},
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Path/size/SHA-256 inventory diff of two artifact versions (read-only).")
    parser.add_argument("old")
    parser.add_argument("new")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strip", type=int, default=0, help="leading path segments to drop from every path")
    parser.add_argument("--ignore", action="append", default=[], help="glob of paths to skip (repeatable)")
    parser.add_argument("--limit", type=int, default=40, help="lines shown per group in text mode")
    parser.add_argument("--hash-budget", type=int, default=DEFAULT_BUDGET, help="bytes hashed per side")
    parser.add_argument("--no-hash", action="store_true", help="compare sizes only (everything equal-sized becomes unknown)")
    args = parser.parse_args(argv)
    if args.strip < 0:
        print("rea_version_diff_inventory: --strip must be zero or more", file=sys.stderr)
        return 2
    try:
        old, old_skipped = load(args.old, args.strip, args.hash_budget, not args.no_hash)
        new, new_skipped = load(args.new, args.strip, args.hash_budget, not args.no_hash)
    except (InputError, OSError) as exc:
        print(f"rea_version_diff_inventory: {exc}", file=sys.stderr)
        return 2
    result = compare(old, new, args.ignore)
    result["old"] = {"name": pathlib.Path(args.old).name, "members": len(old), "skipped": old_skipped[:50]}
    result["new"] = {"name": pathlib.Path(args.new).name, "members": len(new), "skipped": new_skipped[:50]}
    result["note"] = "path-level inventory only: changed means a candidate for changed behaviour; unhashed or skipped members are unknown"
    different = bool(result["added"] or result["removed"] or result["changed"] or result["unknown_equal_size_unhashed"])
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['old']['name']} ({len(old)}) -> {result['new']['name']} ({len(new)})")
        print(f"  unchanged {result['unchanged_count']}, added {len(result['added'])}, removed {len(result['removed'])}, "
              f"changed {len(result['changed'])}, rename candidates {len(result['renamed_candidates'])}, "
              f"unknown {len(result['unknown_equal_size_unhashed'])}, ignored {result['ignored']['old']}/{result['ignored']['new']}")
        esc = lambda s: "".join(c if c.isprintable() else f"\\x{ord(c):02x}" for c in s)
        for title, rows in (("added", result["added"]), ("removed", result["removed"]),
                            ("changed", [f"{c['path']} ({c['basis']})" for c in result["changed"]]),
                            ("renamed", [f"{r['old']} -> {r['new']}" for r in result["renamed_candidates"]])):
            for row in rows[: args.limit]:
                print(f"  {title:<8} {esc(row)}")
            if len(rows) > args.limit:
                print(f"  {title:<8} ... {len(rows) - args.limit} more (use --json)")
        if old_skipped or new_skipped:
            print(f"  skipped (links, unsafe names): old {len(old_skipped)}, new {len(new_skipped)}")
        print("  " + result["note"])
    return 1 if different else 0


if __name__ == "__main__":
    raise SystemExit(main())
