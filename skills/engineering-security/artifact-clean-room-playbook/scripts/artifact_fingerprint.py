#!/usr/bin/env python3
"""Fingerprint a file you may study: size, hashes, format by magic bytes, architecture, entropy, archive listing.

    python -I scripts/artifact_fingerprint.py FILE [--json] [--show-path] [--no-archive] [--max-bytes N]

Read-only and passive: the file is read in blocks and never executed, opened by its handler, extracted or followed
if it is a symbolic link (a link or a directory is refused). The report starts with a one-line "target identity" for
the ledger header. Only the file name is printed unless --show-path is given, so the report can be shared without
leaking a home directory.

What it reports
  sha256, md5       md5 is only a lookup key for other tools, never an integrity guarantee
  format            sniffed from the first bytes (PE, ELF, Mach-O, zip family, asar, gzip, SQLite, pcap, wasm, dex, ...);
                    the extension is ignored on purpose
  detail            PE machine and .NET (CLR header) flag, ELF class/endianness/machine, zip refinements (apk, jar, ipa,
                    msix, ooxml), Java class vs fat Mach-O by the version field
  entropy           Shannon entropy overall and for up to 32 blocks; blocks above 7.5 bits per byte are
                    packed-or-encrypted candidates, not proof
  archive           for archive formats a bounded listing (see archive_inventory.py): entry count, flagged members
Exit codes: 0 reported; 1 reported and the archive listing raised flags; 2 usage error or unreadable input.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
import os
import pathlib
import struct
import sys
from collections import Counter

sys.dont_write_bytecode = True

BLOCKS = 32
MIN_BLOCK = 64 * 1024
HIGH_ENTROPY = 7.5
DEFAULT_MAX_BYTES = 4 * 1024**3

MAGIC = [  # (offset, prefix, format)
    (0, b"\x7fELF", "elf"),
    (0, b"MZ", "pe"),
    (0, b"\xfe\xed\xfa\xce", "macho"), (0, b"\xfe\xed\xfa\xcf", "macho"),
    (0, b"\xce\xfa\xed\xfe", "macho"), (0, b"\xcf\xfa\xed\xfe", "macho"),
    (0, b"\xca\xfe\xba\xbe", "macho-fat-or-java-class"),
    (0, b"PK\x03\x04", "zip"), (0, b"PK\x05\x06", "zip"),
    (0, b"\x1f\x8b", "gzip"), (0, b"BZh", "bzip2"), (0, b"\xfd7zXZ\x00", "xz"),
    (0, b"7z\xbc\xaf\x27\x1c", "7z"), (0, b"\x28\xb5\x2f\xfd", "zstd"), (0, b"Rar!", "rar"),
    (257, b"ustar", "tar"),
    (0, b"SQLite format 3\x00", "sqlite"),
    (0, b"\xd4\xc3\xb2\xa1", "pcap"), (0, b"\xa1\xb2\xc3\xd4", "pcap"),
    (0, b"\x4d\x3c\xb2\xa1", "pcap"), (0, b"\xa1\xb2\x3c\x4d", "pcap"), (0, b"\n\r\r\n", "pcapng"),
    (0, b"\x00asm", "wasm"), (0, b"dex\n", "dex"), (0, b"%PDF", "pdf"),
    (0, b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1", "ole2"), (0, b"MSCF", "cab"),
    (0, b"hsqs", "squashfs"), (0, b"sqsh", "squashfs"), (0, b"\x27\x05\x19\x56", "uimage"),
    (0, b"UF2\n", "uf2"), (0, b"#!", "script"),
]
PE_MACHINES = {0x14C: "x86", 0x8664: "x86-64", 0xAA64: "arm64", 0x1C4: "arm", 0x1C0: "arm", 0x5064: "riscv64"}
ELF_MACHINES = {0x03: "x86", 0x3E: "x86-64", 0xB7: "arm64", 0x28: "arm", 0xF3: "riscv", 0x08: "mips", 0x14: "ppc", 0x15: "ppc64"}
ZIP_MARKERS = [
    ("apk", ("AndroidManifest.xml", "classes.dex")),
    ("jar", ("META-INF/MANIFEST.MF",)),
    ("msix", ("AppxManifest.xml",)),
    ("ooxml", ("[Content_Types].xml",)),
]


def _load_sibling(name: str):
    path = pathlib.Path(__file__).resolve().with_name(f"{name}.py")
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def entropy_of(counts: list[int]) -> float:
    total = sum(counts)
    if not total:
        return 0.0
    return -sum((c / total) * math.log2(c / total) for c in counts if c)


def read_blocks(path: pathlib.Path, size: int, max_bytes: int) -> dict:
    sha, md5 = hashlib.sha256(), hashlib.md5(usedforsecurity=False)
    total = [0] * 256
    block = max(MIN_BLOCK, -(-size // BLOCKS))
    profile, read = [], 0
    with path.open("rb") as handle:
        while read < max_bytes:
            chunk = handle.read(min(block, max_bytes - read))
            if not chunk:
                break
            sha.update(chunk)
            md5.update(chunk)
            seen = Counter(chunk)
            counts = [seen.get(value, 0) for value in range(256)]
            total = [a + b for a, b in zip(total, counts)]
            profile.append(round(entropy_of(counts), 3))
            read += len(chunk)
    return {
        "sha256": sha.hexdigest(),
        "md5": md5.hexdigest(),
        "hash_complete": read >= size,
        "bytes_hashed": read,
        "entropy": {
            "overall": round(entropy_of(total), 3),
            "block_bytes": block,
            "blocks": profile,
            "high_entropy_fraction": round(sum(1 for e in profile if e > HIGH_ENTROPY) / len(profile), 3) if profile else 0.0,
        },
    }


def sniff(head: bytes, handle) -> tuple[str, dict]:
    """Return (format, detail) from the first bytes; `handle` is used for header fields beyond the head."""
    fmt = None
    for offset, prefix, name in MAGIC:
        if head[offset : offset + len(prefix)] == prefix:
            fmt = name
            break
    if fmt is None and len(head) >= 8 and struct.unpack("<I", head[:4])[0] == 4 and head[4:8] != b"\x00\x00\x00\x00":
        fmt = "asar-candidate"
    detail: dict = {}
    if fmt == "pe":
        detail = _pe_detail(head, handle)
        fmt = "pe" if detail else "text-or-unknown"
    elif fmt == "elf" and len(head) >= 20:
        big = head[5] == 2
        machine = struct.unpack(">H" if big else "<H", head[18:20])[0]
        detail = {"class": 64 if head[4] == 2 else 32, "endian": "big" if big else "little", "machine": ELF_MACHINES.get(machine, f"0x{machine:x}")}
    elif fmt == "macho-fat-or-java-class" and len(head) >= 8:
        value = struct.unpack(">I", head[4:8])[0]
        fmt = "macho-fat" if value < 45 else "java-class"
        detail = {"fat_arch_count": value} if value < 45 else {"class_major": value & 0xFFFF}
    elif fmt is None:
        fmt = "text" if _looks_text(head) else "unknown-binary"
    return fmt, detail


def _looks_text(head: bytes) -> bool:
    if not head:
        return False
    if b"\x00" in head:
        return False
    printable = sum(1 for b in head if b in (9, 10, 13) or 32 <= b < 127 or b >= 128)
    return printable / len(head) > 0.95


def _pe_detail(head: bytes, handle) -> dict:
    try:
        if len(head) < 64:
            return {}
        pe = struct.unpack("<I", head[60:64])[0]
        handle.seek(pe)
        header = handle.read(24 + 240)
        if header[:4] != b"PE\x00\x00" or len(header) < 24 + 96:
            return {}
        machine = struct.unpack("<H", header[4:6])[0]
        magic = struct.unpack("<H", header[24:26])[0]
        dir_base = 24 + (96 if magic == 0x10B else 112)
        com = struct.unpack("<II", header[dir_base + 8 * 14 : dir_base + 8 * 14 + 8]) if len(header) >= dir_base + 120 else (0, 0)
        return {"machine": PE_MACHINES.get(machine, f"0x{machine:x}"), "bits": 32 if magic == 0x10B else 64, "dotnet_clr_header": com[0] != 0}
    except (struct.error, OSError, ValueError):
        return {}


def refine_zip(names: list[str]) -> str:
    lowered = set(names)
    for label, markers in ZIP_MARKERS:
        if all(m in lowered for m in markers):
            return label
    if any(n.startswith("Payload/") and n.split("/")[1].endswith(".app") for n in names if n.count("/") >= 1):
        return "ipa"
    return "zip"


def fingerprint(path: pathlib.Path, max_bytes: int = DEFAULT_MAX_BYTES, listing: bool = True) -> dict:
    if path.is_symlink():
        raise ValueError("refusing a symbolic link")
    if not path.is_file():
        raise ValueError("not a regular file")
    size = path.stat().st_size
    result: dict = {"name": path.name, "size": size}
    result.update(read_blocks(path, size, max_bytes))
    with path.open("rb") as handle:
        head = handle.read(4096)
        fmt, detail = sniff(head, handle)
    notes: list[str] = []
    archive = None
    inventory_module = _load_sibling("archive_inventory") if listing else None
    if listing and fmt in {"zip", "asar-candidate", "tar"} and inventory_module is not None:
        try:
            inventory = inventory_module.list_archive(path)
            fmt = "asar" if inventory.kind == "asar" else fmt
            if inventory.kind == "zip":
                fmt = refine_zip([e.name for e in inventory.entries])
            archive = {
                "entries": len(inventory.entries),
                "declared_bytes": sum(e.size for e in inventory.entries),
                "archive_flags": inventory.flags,
                "flagged_members": [e.name[:200] for e in inventory.entries if e.flags][:20],
            }
        except inventory_module.ArchiveError as exc:
            notes.append(f"archive listing not possible: {exc}")
    elif fmt == "asar-candidate":
        fmt = "unknown-binary"
    if result["entropy"]["high_entropy_fraction"] >= 0.5 and fmt not in {"zip", "apk", "jar", "ipa", "msix", "ooxml", "gzip", "xz", "bzip2", "7z", "zstd", "rar"}:
        notes.append("half or more of the blocks exceed 7.5 bits per byte: compressed, packed or encrypted data is likely")
    if not result["hash_complete"]:
        notes.append(f"hashed only the first {result['bytes_hashed']} bytes (--max-bytes)")
    result.update({"format": fmt, "detail": detail, "archive": archive, "notes": notes})
    identity = f"{path.name} | {size} bytes | sha256 {result['sha256']} | {fmt}"
    if detail.get("machine"):
        identity += f" {detail['machine']}"
    result["target_identity"] = identity
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Passive fingerprint of one file; nothing is executed or extracted.")
    parser.add_argument("file")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--show-path", action="store_true", help="include the absolute path (off by default: it may hold a user name)")
    parser.add_argument("--no-archive", action="store_true", help="skip the archive listing")
    parser.add_argument("--max-bytes", type=int, default=DEFAULT_MAX_BYTES)
    args = parser.parse_args(argv)
    path = pathlib.Path(args.file)
    try:
        result = fingerprint(path, args.max_bytes, listing=not args.no_archive)
    except (ValueError, OSError) as exc:
        print(f"artifact_fingerprint: {exc}", file=sys.stderr)
        return 2
    if args.show_path:
        result["path"] = os.path.abspath(path)
    flagged = bool(result["archive"] and (result["archive"]["flagged_members"] or result["archive"]["archive_flags"]))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"target identity: {result['target_identity']}")
        print(f"md5 (lookup key only): {result['md5']}")
        print(f"entropy: overall {result['entropy']['overall']}, high-entropy blocks {result['entropy']['high_entropy_fraction']:.0%}")
        if result["detail"]:
            print(f"detail: {json.dumps(result['detail'])}")
        if result["archive"]:
            print(f"archive: {json.dumps(result['archive'])}")
        for note in result["notes"]:
            print(f"note: {note}")
    return 1 if flagged else 0


if __name__ == "__main__":
    raise SystemExit(main())
