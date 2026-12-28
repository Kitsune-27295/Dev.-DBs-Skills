#!/usr/bin/env python3
"""Seal expected-output files by SHA-256 before a comparison, verify them afterwards.

Run (do not read it):
    python seal_oracle.py seal --root DIR --out SEAL.json [--note TEXT] PATH [PATH ...]
    python seal_oracle.py verify SEAL.json [--root DIR]
    python seal_oracle.py --selftest

What it proves: the sealed files are byte-identical to the moment you sealed them (no file
changed, went missing or was added under a sealed folder). What it cannot prove: that you had not
looked at the original's output before sealing. Record the order (seal, then run the comparison,
then verify) in your ledger.

It only reads the sealed files and writes the one seal file you name. Standard library only,
Python 3.8+, no network, never installs or edits anything else.
Exit codes: 0 ok, 1 verification failed, 2 usage or input error.
"""

from __future__ import annotations

import argparse
import contextlib
import datetime
import hashlib
import io
import json
import os
import sys
import tempfile
from pathlib import Path

SCHEMA = "seal-oracle/1"
CHUNK = 1024 * 1024


class UsageError(Exception):
    """Bad input the user can fix; reported with exit code 2."""


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(CHUNK), b""):
            digest.update(block)
    return digest.hexdigest()


def manifest_digest(entries: list) -> str:
    lines = [
        "{}  {}  {}".format(e["sha256"], e["bytes"], e["path"])
        for e in sorted(entries, key=lambda e: e["path"])
    ]
    return hashlib.sha256(("\n".join(lines) + "\n").encode("utf-8")).hexdigest()


def rel_posix(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def walk_files(folder: Path, skip: set) -> list:
    found = []
    for current, dirs, files in os.walk(folder):
        dirs.sort()
        for name in sorted(files):
            candidate = Path(current) / name
            if candidate.is_symlink():
                print("warning: skipped symbolic link {}".format(candidate), file=sys.stderr)
                continue
            if candidate.resolve() in skip:
                continue
            found.append(candidate)
    return found


def do_seal(root: Path, out: Path, note: str, paths: list) -> int:
    if not root.is_dir():
        raise UsageError("--root {} is not a folder".format(root))
    root = root.resolve()
    out = out.resolve()
    if out.exists():
        raise UsageError(
            "{} already exists. A seal is written once: pick a new file name for a new seal "
            "(for example SEAL-v2.json) and record why in the ledger.".format(out)
        )
    skip = {out}
    entries: dict = {}
    sealed_dirs = []
    for raw in paths:
        target = Path(raw)
        target = target if target.is_absolute() else root / target
        if not target.exists():
            raise UsageError("path {} does not exist (paths are relative to --root {})".format(raw, root))
        resolved = target.resolve()
        try:
            resolved.relative_to(root)
        except ValueError:
            raise UsageError("path {} is outside --root {}; seal only files under the root".format(raw, root))
        if resolved.is_dir():
            sealed_dirs.append(rel_posix(resolved, root) if resolved != root else ".")
            files = walk_files(resolved, skip)
        else:
            files = [resolved]
        for file_path in files:
            key = rel_posix(file_path.resolve(), root)
            entries[key] = {
                "path": key,
                "sha256": sha256_file(file_path),
                "bytes": file_path.stat().st_size,
            }
    if not entries:
        raise UsageError(
            "nothing to seal: the given paths contain no files. Sealing an empty set would make "
            "every later check pass vacuously; add the expected-output files first."
        )
    entry_list = sorted(entries.values(), key=lambda e: e["path"])
    seal = {
        "schema": SCHEMA,
        "created_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "note": note,
        "sealed_dirs": sorted(set(sealed_dirs)),
        "entries": entry_list,
        "manifest_sha256": manifest_digest(entry_list),
    }
    out.write_bytes((json.dumps(seal, indent=2) + "\n").encode("utf-8"))
    print("sealed {} file(s) at {}".format(len(entry_list), seal["created_utc"]))
    print("manifest_sha256 {}".format(seal["manifest_sha256"]))
    print("Copy the manifest digest into your ledger or commit message: it detects edits of the seal file.")
    return 0


def load_seal(path: Path) -> dict:
    try:
        seal = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise UsageError("seal file {} not found".format(path))
    except (OSError, ValueError) as err:
        raise UsageError("seal file {} is not readable JSON: {}".format(path, err))
    if not isinstance(seal, dict) or seal.get("schema") != SCHEMA:
        raise UsageError("{} is not a {} file".format(path, SCHEMA))
    for key in ("entries", "manifest_sha256", "sealed_dirs", "created_utc"):
        if key not in seal:
            raise UsageError("seal file {} lacks the '{}' field".format(path, key))
    for entry in seal["entries"]:
        rel = entry.get("path", "")
        if not rel or rel.startswith("/") or ".." in Path(rel).parts or ":" in rel:
            raise UsageError("seal entry path {!r} is not a safe relative path".format(rel))
    return seal


def do_verify(seal_path: Path, root: Path) -> int:
    seal = load_seal(seal_path)
    if not root.is_dir():
        raise UsageError("--root {} is not a folder".format(root))
    root = root.resolve()
    problems = []
    if manifest_digest(seal["entries"]) != seal["manifest_sha256"]:
        problems.append("SEAL EDITED: the entries no longer match manifest_sha256; do not trust this seal")
    known = set()
    for entry in seal["entries"]:
        known.add(entry["path"])
        target = root / entry["path"]
        if not target.is_file():
            problems.append("MISSING {}".format(entry["path"]))
            continue
        actual = sha256_file(target)
        if actual != entry["sha256"]:
            problems.append(
                "CHANGED {} (sealed {}..., now {}...)".format(entry["path"], entry["sha256"][:12], actual[:12])
            )
    seal_resolved = seal_path.resolve()
    for folder in seal["sealed_dirs"]:
        base = root if folder == "." else root / folder
        if not base.is_dir():
            continue
        for file_path in walk_files(base, {seal_resolved}):
            key = rel_posix(file_path.resolve(), root)
            if key not in known:
                problems.append("EXTRA {} (not in the seal)".format(key))
    if problems:
        for line in problems:
            print(line)
        print(
            "FAILED: {} problem(s). If the change is deliberate, make a NEW seal, keep this one, "
            "and record the reason in the ledger. Never re-seal to turn a failure green.".format(len(problems))
        )
        return 1
    print("OK: {} file(s) match the seal made at {}".format(len(seal["entries"]), seal["created_utc"]))
    print("manifest_sha256 {}".format(seal["manifest_sha256"]))
    return 0


def run_quiet(argv: list) -> tuple:
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
        code = main(argv)
    return code, buffer.getvalue()


def selftest() -> int:
    results = []

    def check(name: str, condition: bool) -> None:
        results.append((name, condition))

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        expected = root / "expected"
        (expected / "sub").mkdir(parents=True)
        (expected / "a.txt").write_bytes(b"alpha\n")
        (expected / "sub" / "b.bin").write_bytes(bytes(range(16)))
        seal_file = root / "SEAL.json"

        code, _ = run_quiet(["seal", "--root", str(root), "--out", str(seal_file), "expected"])
        check("seal succeeds", code == 0 and seal_file.is_file())
        code, _ = run_quiet(["verify", str(seal_file), "--root", str(root)])
        check("verify passes on untouched files", code == 0)

        code, _ = run_quiet(["seal", "--root", str(root), "--out", str(seal_file), "expected"])
        check("seal refuses to overwrite an existing seal", code == 2)

        (expected / "a.txt").write_bytes(b"alphA\n")
        code, text = run_quiet(["verify", str(seal_file), "--root", str(root)])
        check("verify detects a changed byte", code == 1 and "CHANGED expected/a.txt" in text)
        (expected / "a.txt").write_bytes(b"alpha\n")
        code, _ = run_quiet(["verify", str(seal_file), "--root", str(root)])
        check("verify passes again after the mutation is restored", code == 0)

        (expected / "sub" / "b.bin").unlink()
        code, text = run_quiet(["verify", str(seal_file), "--root", str(root)])
        check("verify detects a missing file", code == 1 and "MISSING expected/sub/b.bin" in text)
        (expected / "sub" / "b.bin").write_bytes(bytes(range(16)))

        (expected / "extra.txt").write_bytes(b"x")
        code, text = run_quiet(["verify", str(seal_file), "--root", str(root)])
        check("verify detects an extra file in a sealed folder", code == 1 and "EXTRA expected/extra.txt" in text)
        (expected / "extra.txt").unlink()

        data = json.loads(seal_file.read_text(encoding="utf-8"))
        data["entries"][0]["sha256"] = "0" * 64
        tampered = root / "TAMPERED.json"
        tampered.write_text(json.dumps(data), encoding="utf-8")
        code, text = run_quiet(["verify", str(tampered), "--root", str(root)])
        check("verify detects an edited seal file", code == 1 and "SEAL EDITED" in text)

        empty = root / "empty"
        empty.mkdir()
        code, _ = run_quiet(["seal", "--root", str(root), "--out", str(root / "E.json"), "empty"])
        check("seal refuses an empty set", code == 2)

        outside = Path(tempfile.gettempdir()) / "seal_oracle_outside_probe.txt"
        outside.write_bytes(b"o")
        try:
            code, _ = run_quiet(["seal", "--root", str(root), "--out", str(root / "O.json"), str(outside)])
        finally:
            outside.unlink()
        check("seal refuses a path outside the root", code == 2)

        code, _ = run_quiet(["verify", str(root / "nope.json"), "--root", str(root)])
        check("verify reports a missing seal file as a usage error", code == 2)

    failed = [name for name, ok in results if not ok]
    for name, ok in results:
        print("{} {}".format("PASS" if ok else "FAIL", name))
    print("selftest: {}/{} passed".format(len(results) - len(failed), len(results)))
    return 0 if not failed else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="seal_oracle.py",
        description="Seal expected-output files (SHA-256) before a comparison and verify them afterwards.",
    )
    sub = parser.add_subparsers(dest="command")
    seal = sub.add_parser("seal", help="record SHA-256 of files or folders")
    seal.add_argument("--root", default=".", help="folder that sealed paths are relative to (default: current folder)")
    seal.add_argument("--out", required=True, help="seal file to create (must not exist)")
    seal.add_argument("--note", default="", help="free text stored in the seal, for example the original's version")
    seal.add_argument("paths", nargs="+", help="files or folders under --root")
    verify = sub.add_parser("verify", help="re-hash and compare against a seal")
    verify.add_argument("seal_file")
    verify.add_argument("--root", default=".", help="folder the sealed paths are relative to (default: current folder)")
    return parser


def main(argv: list) -> int:
    if argv == ["--selftest"]:
        return selftest()
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 2
    if args.command is None:
        parser.print_usage(sys.stderr)
        print("error: choose seal, verify or --selftest", file=sys.stderr)
        return 2
    try:
        if args.command == "seal":
            return do_seal(Path(args.root), Path(args.out), args.note, args.paths)
        return do_verify(Path(args.seal_file), Path(args.root))
    except UsageError as err:
        print("error: {}".format(err), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
