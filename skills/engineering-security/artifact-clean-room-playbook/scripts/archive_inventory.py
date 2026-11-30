#!/usr/bin/env python3
"""List the members of a zip, tar (plain, gz, bz2, xz) or Electron ASAR archive without extracting anything.

    python -I scripts/archive_inventory.py ARCHIVE [--json] [--hash] [--max-entries N] [--max-total-bytes B]
                                           [--max-ratio R] [--max-entry-bytes B] [--print-limit N]

Read-only: the archive is only read, members are never written to disk, and nothing in it is executed. A symlink or a
directory given as ARCHIVE is refused. Hostile member names are escaped before they are printed.

Flags raised per member (a flagged member is reported, never followed):
  absolute      name starts with a slash, backslash or drive letter
  traversal     name has a `..` segment (zip-slip)
  nul           name contains a NUL byte
  symlink       member is a symbolic link (tar and zip; asar `link` entries)
  hardlink      tar hard link
  device        tar device, fifo or other special entry
  link_escape   tar link target is absolute or leaves the archive
  encrypted     zip member is password protected
  ratio         unpacked/packed ratio above --max-ratio (zip, members of 64 KiB or more)
  oversize      declared member size above --max-entry-bytes
  out_of_range  asar member lies outside the archive body
Informational, not a flag: an asar member stored outside the archive body is listed with `"unpacked": true`.
Archive-level flags: duplicate_name, too_many_entries, total_size_limit (listing stops there and says so).

Exit codes: 0 listed, nothing flagged; 1 listed, something flagged; 2 usage error or not a readable archive.
Importable: list_archive(path, limits) and read_member(path, name, limit) are used by the sibling scripts.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import re
import stat
import struct
import sys
import tarfile
import zipfile
from dataclasses import dataclass, field

sys.dont_write_bytecode = True

DEFAULT_MAX_ENTRIES = 50_000
DEFAULT_MAX_TOTAL = 4 * 1024**3
DEFAULT_MAX_ENTRY = 1024**3
DEFAULT_MAX_RATIO = 200.0
RATIO_MIN_SIZE = 64 * 1024
HASH_BUDGET = 256 * 1024**2
DRIVE = re.compile(r"^[A-Za-z]:")


class ArchiveError(Exception):
    """The file is not an archive this script can read."""


@dataclass
class Limits:
    max_entries: int = DEFAULT_MAX_ENTRIES
    max_total: int = DEFAULT_MAX_TOTAL
    max_entry: int = DEFAULT_MAX_ENTRY
    max_ratio: float = DEFAULT_MAX_RATIO


@dataclass
class Entry:
    name: str
    size: int
    kind: str  # file | dir | symlink | hardlink | other
    packed: int | None = None
    flags: list[str] = field(default_factory=list)
    extra: dict = field(default_factory=dict)


@dataclass
class Inventory:
    kind: str
    entries: list[Entry]
    flags: list[str]
    truncated: bool = False


def name_flags(name: str) -> list[str]:
    flags = []
    norm = name.replace("\\", "/")
    if norm.startswith("/") or DRIVE.match(norm):
        flags.append("absolute")
    if ".." in norm.split("/"):
        flags.append("traversal")
    if "\x00" in name:
        flags.append("nul")
    return flags


def safe_text(name: str) -> str:
    """Escape control characters so a hostile name cannot rewrite the terminal."""
    return "".join(c if c.isprintable() else f"\\x{ord(c):02x}" for c in name)


def sniff(path: pathlib.Path) -> str:
    with path.open("rb") as handle:
        head = handle.read(512)
    if head[:4] in (b"PK\x03\x04", b"PK\x05\x06"):
        return "zip"
    if len(head) >= 16 and struct.unpack("<I", head[:4])[0] == 4:
        return "asar"
    if tarfile.is_tarfile(path):
        return "tar"
    raise ArchiveError("not a zip, tar or asar archive")


def _check_regular(path: pathlib.Path) -> None:
    if path.is_symlink():
        raise ArchiveError("refusing a symbolic link")
    if not path.is_file():
        raise ArchiveError("not a regular file")


def _asar_header(handle, file_size: int) -> tuple[dict, int]:
    head = handle.read(16)
    if len(head) < 16:
        raise ArchiveError("asar: truncated header")
    first, header_size, inner_size, json_len = struct.unpack("<IIII", head)
    if first != 4 or inner_size != header_size - 4 or json_len > inner_size - 4 or 8 + header_size > file_size:
        raise ArchiveError("asar: header sizes are inconsistent")
    if json_len > 256 * 1024**2:
        raise ArchiveError("asar: header larger than 256 MiB")
    try:
        tree = json.loads(handle.read(json_len).decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ArchiveError(f"asar: header is not JSON ({exc.__class__.__name__})") from exc
    if not isinstance(tree, dict) or not isinstance(tree.get("files"), dict):
        raise ArchiveError("asar: header has no file table")
    return tree, 8 + header_size


def _walk_asar(tree: dict, base: int, file_size: int, prefix: str, out: list[Entry], limits: Limits, depth: int = 0) -> None:
    if depth > 64:
        return
    for name, node in tree["files"].items():
        full = f"{prefix}{name}"
        if not isinstance(node, dict):
            out.append(Entry(full, 0, "other", flags=["malformed"]))
            continue
        if "files" in node:
            out.append(Entry(full + "/", 0, "dir", flags=name_flags(name)))
            _walk_asar(node, base, file_size, full + "/", out, limits, depth + 1)
            continue
        flags = name_flags(name)
        size = node.get("size", 0) if isinstance(node.get("size", 0), int) else 0
        if "link" in node:
            out.append(Entry(full, 0, "symlink", flags=flags + ["symlink"]))
            continue
        extra: dict = {}
        if node.get("unpacked"):
            extra["unpacked"] = True
        else:
            try:
                offset = int(node.get("offset", "0"))
            except (TypeError, ValueError):
                offset = -1
            extra["offset"] = offset
            if offset < 0 or base + offset + size > file_size:
                flags.append("out_of_range")
        if size > limits.max_entry:
            flags.append("oversize")
        if "integrity" in node:
            extra["integrity"] = True
        out.append(Entry(full, size, "file", flags=flags, extra=extra))


def _list_asar(path: pathlib.Path, limits: Limits) -> Inventory:
    file_size = path.stat().st_size
    with path.open("rb") as handle:
        tree, base = _asar_header(handle, file_size)
    entries: list[Entry] = []
    _walk_asar(tree, base, file_size, "", entries, limits)
    return _finish("asar", entries, limits)


def _list_zip(path: pathlib.Path, limits: Limits) -> Inventory:
    try:
        archive = zipfile.ZipFile(path)
    except zipfile.BadZipFile as exc:
        raise ArchiveError(f"zip: {exc}") from exc
    entries: list[Entry] = []
    with archive:
        for info in archive.infolist():
            flags = name_flags(info.filename)
            mode = info.external_attr >> 16
            kind = "dir" if info.is_dir() else "file"
            file_type = stat.S_IFMT(mode)
            if file_type == stat.S_IFLNK:
                kind = "symlink"
                flags.append("symlink")
            elif file_type and file_type not in (stat.S_IFREG, stat.S_IFDIR):
                kind = "other"
                flags.append("device")
            if info.flag_bits & 0x1:
                flags.append("encrypted")
            if info.compress_size > 0 and info.file_size >= RATIO_MIN_SIZE and info.file_size / info.compress_size > limits.max_ratio:
                flags.append("ratio")
            if info.file_size > limits.max_entry:
                flags.append("oversize")
            entries.append(Entry(info.filename, info.file_size, kind, packed=info.compress_size, flags=flags))
            if len(entries) > limits.max_entries:
                break
    return _finish("zip", entries, limits)


def _list_tar(path: pathlib.Path, limits: Limits) -> Inventory:
    entries: list[Entry] = []
    total = 0
    truncated = False
    try:
        with tarfile.open(path, mode="r:*") as archive:
            for member in archive:
                flags = name_flags(member.name)
                kind = "file"
                if member.isdir():
                    kind = "dir"
                elif member.issym() or member.islnk():
                    kind = "symlink" if member.issym() else "hardlink"
                    flags.append(kind)
                    target = member.linkname.replace("\\", "/")
                    parts = target.split("/")
                    if target.startswith("/") or DRIVE.match(target) or ".." in parts:
                        flags.append("link_escape")
                elif not member.isfile():
                    kind = "other"
                    flags.append("device")
                if member.size > limits.max_entry:
                    flags.append("oversize")
                total += member.size
                entries.append(Entry(member.name, member.size, kind, flags=flags))
                if len(entries) > limits.max_entries or total > limits.max_total:
                    truncated = True
                    break
    except (tarfile.TarError, EOFError, OSError) as exc:
        raise ArchiveError(f"tar: {exc}") from exc
    inventory = _finish("tar", entries, limits)
    inventory.truncated = inventory.truncated or truncated
    return inventory


def _finish(kind: str, entries: list[Entry], limits: Limits) -> Inventory:
    flags: list[str] = []
    truncated = False
    if len(entries) > limits.max_entries:
        entries = entries[: limits.max_entries]
        flags.append("too_many_entries")
        truncated = True
    seen: set[str] = set()
    duplicated = False
    for entry in entries:
        if entry.name in seen:
            entry.flags.append("duplicate_name")
            duplicated = True
        seen.add(entry.name)
    if duplicated:
        flags.append("duplicate_name")
    if sum(e.size for e in entries) > limits.max_total:
        flags.append("total_size_limit")
    return Inventory(kind, entries, flags, truncated)


def list_archive(path: str | os.PathLike, limits: Limits | None = None) -> Inventory:
    target = pathlib.Path(path)
    limits = limits or Limits()
    _check_regular(target)
    kind = sniff(target)
    return {"zip": _list_zip, "asar": _list_asar, "tar": _list_tar}[kind](target, limits)


def read_member(path: str | os.PathLike, name: str, limit: int) -> bytes:
    """Read at most `limit` bytes of one member into memory (never to disk). Tar members are found by a linear scan."""
    target = pathlib.Path(path)
    _check_regular(target)
    kind = sniff(target)
    if kind == "zip":
        with zipfile.ZipFile(target) as archive:
            info = archive.getinfo(name)
            if info.flag_bits & 0x1:
                raise ArchiveError("member is encrypted")
            with archive.open(info) as handle:
                return handle.read(limit)
    if kind == "tar":
        with tarfile.open(target, mode="r:*") as archive:
            handle = archive.extractfile(name)
            if handle is None:
                raise ArchiveError("member is not a regular file")
            return handle.read(limit)
    file_size = target.stat().st_size
    with target.open("rb") as handle:
        tree, base = _asar_header(handle, file_size)
        node = tree
        for part in name.split("/"):
            node = node["files"][part]
        if "files" in node or "link" in node or node.get("unpacked"):
            raise ArchiveError("member is not stored in the archive body")
        offset, size = int(node["offset"]), int(node["size"])
        if offset < 0 or base + offset + size > file_size:
            raise ArchiveError("member lies outside the archive body")
        handle.seek(base + offset)
        return handle.read(min(size, limit))


def hash_members(path: pathlib.Path, inventory: Inventory) -> None:
    """Add a sha256 to `extra` of each regular member, stopping at the byte budget (members left unhashed say so)."""
    budget = HASH_BUDGET
    for entry in inventory.entries:
        if entry.kind != "file" or entry.flags and set(entry.flags) & {"absolute", "traversal", "nul", "encrypted", "out_of_range"}:
            continue
        if entry.extra.get("unpacked"):
            continue
        if entry.size > budget:
            entry.extra["sha256"] = "skipped: hash budget reached"
            continue
        try:
            data = read_member(path, entry.name.rstrip("/"), entry.size)
        except (ArchiveError, KeyError, OSError, ValueError, zipfile.BadZipFile, tarfile.TarError):
            entry.extra["sha256"] = "unreadable"
            continue
        budget -= len(data)
        entry.extra["sha256"] = hashlib.sha256(data).hexdigest()


def to_dict(inventory: Inventory, source: str) -> dict:
    flagged = [e for e in inventory.entries if e.flags]
    return {
        "tool": "archive_inventory",
        "archive": source,
        "kind": inventory.kind,
        "entries": len(inventory.entries),
        "total_declared_bytes": sum(e.size for e in inventory.entries),
        "archive_flags": inventory.flags,
        "truncated": inventory.truncated,
        "flagged_members": len(flagged),
        "members": [
            {"name": e.name, "size": e.size, "packed": e.packed, "kind": e.kind, "flags": e.flags, **e.extra}
            for e in inventory.entries
        ],
        "note": "nothing was extracted or executed; a flag is a reason to look, not a verdict",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="List archive members safely (no extraction).")
    parser.add_argument("archive")
    parser.add_argument("--json", action="store_true", help="print the full result as JSON")
    parser.add_argument("--hash", action="store_true", help="sha256 each regular member in memory (budget 256 MiB)")
    parser.add_argument("--max-entries", type=int, default=DEFAULT_MAX_ENTRIES)
    parser.add_argument("--max-total-bytes", type=int, default=DEFAULT_MAX_TOTAL)
    parser.add_argument("--max-entry-bytes", type=int, default=DEFAULT_MAX_ENTRY)
    parser.add_argument("--max-ratio", type=float, default=DEFAULT_MAX_RATIO)
    parser.add_argument("--print-limit", type=int, default=40, help="member lines shown in text mode")
    args = parser.parse_args(argv)
    limits = Limits(args.max_entries, args.max_total_bytes, args.max_entry_bytes, args.max_ratio)
    path = pathlib.Path(args.archive)
    try:
        inventory = list_archive(path, limits)
        if args.hash:
            hash_members(path, inventory)
    except (ArchiveError, OSError) as exc:
        print(f"archive_inventory: {exc}", file=sys.stderr)
        return 2
    result = to_dict(inventory, path.name)
    flagged = result["flagged_members"] > 0 or bool(inventory.flags)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{path.name}: {inventory.kind}, {result['entries']} entries, {result['total_declared_bytes']} declared bytes")
        if inventory.flags or inventory.truncated:
            print(f"  archive flags: {', '.join(inventory.flags) or '-'}{' (listing truncated)' if inventory.truncated else ''}")
        shown = 0
        for member in result["members"]:
            if member["flags"] or shown < args.print_limit:
                tail = f"  [{', '.join(member['flags'])}]" if member["flags"] else ""
                print(f"  {member['size']:>12}  {safe_text(member['name'])}{tail}")
                shown += 1
        hidden = len(result["members"]) - shown
        if hidden > 0:
            print(f"  ... {hidden} more unflagged member(s); use --json for all")
    return 1 if flagged else 0


if __name__ == "__main__":
    raise SystemExit(main())
