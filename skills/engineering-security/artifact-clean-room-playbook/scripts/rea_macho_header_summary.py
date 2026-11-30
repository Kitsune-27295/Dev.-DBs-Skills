#!/usr/bin/env python3
"""Summarize the header and load commands of a Mach-O file (thin or universal), read-only and without running it.

    python -I scripts/rea_macho_header_summary.py FILE [--json] [--max-slices N]

For each architecture slice: CPU, file type, flags, platform and minimum OS (when a build-version command exists), UUID,
linked libraries (with weak and re-exported marks), run-path entries, segments and sections with their protections, and
whether the load commands carry an encryption-info record (a non-zero crypt id means the text is encrypted and static
analysis of that slice is limited), a code-signature record, function-starts and chained-fixups records. Entitlements and
the signature itself are NOT parsed here: use `codesign -d --entitlements -` or the REA signature tool.
All numeric constants (magic numbers, CPU types, load-command ids, platform ids) are from public documentation of the
Mach-O format (mach-o/loader.h); verify against a real sample before relying on a clean result. Only the fixed header and
the load-command table are read, with every length bounded by the file size; the file is never mapped or executed. A
symbolic link is refused.
Notable flags (exit 1): encrypted slice, executable without PIE, executable stack allowed, a segment both writable and
executable, no code-signature record, load commands that run past the declared size.
Exit codes: 0 summarized, nothing notable; 1 summarized with notable flags; 2 usage error or not a Mach-O file.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import struct
import sys

sys.dont_write_bytecode = True

MAGICS = {0xFEEDFACE: ("<", 32), 0xFEEDFACF: ("<", 64), 0xCEFAEDFE: (">", 32), 0xCFFAEDFE: (">", 64)}
FAT_MAGIC, FAT_MAGIC_64 = 0xCAFEBABE, 0xCAFEBABF
CPU = {7: "x86", 0x01000007: "x86_64", 12: "arm", 0x0100000C: "arm64", 0x0200000C: "arm64_32", 18: "ppc", 0x01000012: "ppc64"}
FILETYPE = {1: "object", 2: "execute", 3: "fvmlib", 4: "core", 5: "preload", 6: "dylib", 7: "dylinker", 8: "bundle", 9: "dylib_stub", 10: "dsym", 11: "kext_bundle"}
PLATFORM = {1: "macos", 2: "ios", 3: "tvos", 4: "watchos", 5: "bridgeos", 6: "maccatalyst", 7: "ios-simulator", 8: "tvos-simulator", 9: "watchos-simulator", 10: "driverkit", 11: "visionos"}
FLAGS = {0x1: "noundefs", 0x4: "dyldlink", 0x80: "twolevel", 0x20000: "allow_stack_execution", 0x200000: "pie", 0x1000000: "no_heap_execution"}
LC = {
    0x1: "LC_SEGMENT", 0x2: "LC_SYMTAB", 0x5: "LC_UNIXTHREAD", 0xB: "LC_DYSYMTAB", 0xC: "LC_LOAD_DYLIB", 0xD: "LC_ID_DYLIB",
    0xE: "LC_LOAD_DYLINKER", 0x19: "LC_SEGMENT_64", 0x1B: "LC_UUID", 0x1D: "LC_CODE_SIGNATURE", 0x20: "LC_LAZY_LOAD_DYLIB",
    0x21: "LC_ENCRYPTION_INFO", 0x22: "LC_DYLD_INFO", 0x24: "LC_VERSION_MIN_MACOSX", 0x25: "LC_VERSION_MIN_IPHONEOS",
    0x26: "LC_FUNCTION_STARTS", 0x29: "LC_DATA_IN_CODE", 0x2A: "LC_SOURCE_VERSION", 0x2C: "LC_ENCRYPTION_INFO_64",
    0x2F: "LC_VERSION_MIN_TVOS", 0x30: "LC_VERSION_MIN_WATCHOS", 0x32: "LC_BUILD_VERSION",
    0x80000018: "LC_LOAD_WEAK_DYLIB", 0x8000001C: "LC_RPATH", 0x8000001F: "LC_REEXPORT_DYLIB", 0x80000022: "LC_DYLD_INFO_ONLY",
    0x80000023: "LC_LOAD_UPWARD_DYLIB", 0x80000028: "LC_MAIN", 0x80000033: "LC_DYLD_EXPORTS_TRIE", 0x80000034: "LC_DYLD_CHAINED_FIXUPS",
}
DYLIB_CMDS = {0xC: "", 0x80000018: "weak", 0x8000001F: "reexport", 0x80000023: "upward", 0x20: "lazy"}
MAX_CMDS = 4096


def cstr(raw: bytes) -> str:
    return raw.split(b"\x00", 1)[0].decode("utf-8", "replace")


def version_text(v: int) -> str:
    return f"{v >> 16}.{(v >> 8) & 0xFF}.{v & 0xFF}"


def esc(text: str) -> str:
    return "".join(c if c.isprintable() else f"\\x{ord(c):02x}" for c in text)


def parse_slice(data: bytes, base: int, size: int) -> dict:
    """Parse one thin Mach-O slice located at data[base:base+size]. Raises ValueError when it is not one."""
    if size < 28 or base + size > len(data):
        raise ValueError("slice is outside the file")
    magic_le = struct.unpack_from("<I", data, base)[0]
    if magic_le not in MAGICS:
        raise ValueError("no Mach-O magic")
    end, bits = MAGICS[magic_le]
    hdr_len = 32 if bits == 64 else 28
    if size < hdr_len:
        raise ValueError("header is truncated")
    cputype, cpusub, filetype, ncmds, sizeofcmds, flags = struct.unpack_from(end + "iiIIII", data, base + 4)
    cputype &= 0xFFFFFFFF
    out = {
        "bits": bits, "byte_order": "little" if end == "<" else "big", "cpu": CPU.get(cputype, f"0x{cputype:08x}"),
        "cpu_subtype": cpusub & 0x00FFFFFF, "file_type": FILETYPE.get(filetype, str(filetype)),
        "flags": [name for bit, name in FLAGS.items() if flags & bit], "flags_raw": f"0x{flags:08x}",
        "load_command_count": ncmds, "load_commands_bytes": sizeofcmds,
        "uuid": None, "platform": None, "min_os": None, "sdk": None, "libraries": [], "rpaths": [], "segments": [],
        "encryption": None, "has_code_signature": False, "has_function_starts": False, "has_chained_fixups": False,
        "entry": None, "notable": [],
    }
    if ncmds > MAX_CMDS:
        out["notable"].append(f"declares {ncmds} load commands (cap {MAX_CMDS}); the table was not read")
        return out
    pos, limit = base + hdr_len, min(base + hdr_len + sizeofcmds, base + size)
    if hdr_len + sizeofcmds > size:
        out["notable"].append("load commands run past the slice size")
    seg_cmd = 0x19 if bits == 64 else 0x1
    for _ in range(ncmds):
        if pos + 8 > limit:
            out["notable"].append("load-command table ends early")
            break
        cmd, cmdsize = struct.unpack_from(end + "II", data, pos)
        if cmdsize < 8 or pos + cmdsize > limit:
            out["notable"].append("a load command has an impossible size")
            break
        body = pos + 8
        if cmd == seg_cmd:
            fmt, step = (end + "16sQQQQiiII", 64) if bits == 64 else (end + "16sIIIIiiII", 48)
            sec_len = 80 if bits == 64 else 68
            if cmdsize >= 8 + step:
                name, vmaddr, vmsize, fileoff, filesize, maxprot, initprot, nsects, _f = struct.unpack_from(fmt, data, body)
                sections = []
                for i in range(min(nsects, 256)):
                    s_off = body + step + i * sec_len
                    if s_off + sec_len > pos + cmdsize:
                        break
                    sections.append(cstr(data[s_off:s_off + 16]))
                prot = lambda p: ("r" if p & 1 else "-") + ("w" if p & 2 else "-") + ("x" if p & 4 else "-")
                seg = {"name": cstr(name), "vmaddr": vmaddr, "vmsize": vmsize, "fileoff": fileoff, "filesize": filesize,
                       "initprot": prot(initprot), "maxprot": prot(maxprot), "sections": sections}
                out["segments"].append(seg)
                if initprot & 2 and initprot & 4:
                    out["notable"].append(f"segment {esc(seg['name'])} is writable and executable")
        elif cmd in DYLIB_CMDS and cmdsize >= 24:
            name_off = struct.unpack_from(end + "I", data, body)[0]
            if 8 <= name_off < cmdsize:
                out["libraries"].append({"path": esc(cstr(data[pos + name_off:pos + cmdsize])), "kind": DYLIB_CMDS[cmd] or "normal"})
        elif cmd == 0x8000001C and cmdsize >= 12:
            name_off = struct.unpack_from(end + "I", data, body)[0]
            if 8 <= name_off < cmdsize:
                out["rpaths"].append(esc(cstr(data[pos + name_off:pos + cmdsize])))
        elif cmd == 0x1B and cmdsize >= 24:
            h = data[body:body + 16].hex()
            out["uuid"] = f"{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:]}"
        elif cmd == 0x32 and cmdsize >= 24:
            platform, minos, sdk, _tools = struct.unpack_from(end + "IIII", data, body)
            out["platform"], out["min_os"], out["sdk"] = PLATFORM.get(platform, str(platform)), version_text(minos), version_text(sdk)
        elif cmd in (0x24, 0x25, 0x2F, 0x30) and cmdsize >= 16:
            version, sdk = struct.unpack_from(end + "II", data, body)
            out["platform"] = {0x24: "macos", 0x25: "ios", 0x2F: "tvos", 0x30: "watchos"}[cmd]
            out["min_os"], out["sdk"] = version_text(version), version_text(sdk)
        elif cmd in (0x21, 0x2C) and cmdsize >= 20:
            cryptoff, cryptsize, cryptid = struct.unpack_from(end + "III", data, body)
            out["encryption"] = {"crypt_offset": cryptoff, "crypt_size": cryptsize, "crypt_id": cryptid}
            if cryptid:
                out["notable"].append("encrypted slice (crypt id is not zero): static analysis of its code is limited")
        elif cmd == 0x1D:
            out["has_code_signature"] = True
        elif cmd == 0x26:
            out["has_function_starts"] = True
        elif cmd == 0x80000034:
            out["has_chained_fixups"] = True
        elif cmd == 0x80000028 and cmdsize >= 24:
            out["entry"] = {"entry_offset": struct.unpack_from(end + "Q", data, body)[0], "stack_size": struct.unpack_from(end + "Q", data, body + 8)[0]}
        pos += cmdsize
    if out["file_type"] == "execute" and "pie" not in out["flags"]:
        out["notable"].append("executable without the PIE flag")
    if "allow_stack_execution" in out["flags"]:
        out["notable"].append("stack execution is allowed")
    if out["file_type"] in ("execute", "dylib", "bundle") and not out["has_code_signature"]:
        out["notable"].append("no code-signature record")
    return out


def parse_file(data: bytes, max_slices: int) -> dict:
    if len(data) < 8:
        raise ValueError("file too small")
    magic_be = struct.unpack_from(">I", data, 0)[0]
    if magic_be in (FAT_MAGIC, FAT_MAGIC_64):
        wide = magic_be == FAT_MAGIC_64
        count = struct.unpack_from(">I", data, 4)[0]
        if count == 0 or count > 64:
            raise ValueError("implausible universal slice count (a Java class file also starts with these bytes)")
        entry, fmt = (32, ">iiQQII") if wide else (20, ">iiIII")
        slices = []
        for i in range(min(count, max_slices)):
            off = 8 + i * entry
            if off + entry > len(data):
                raise ValueError("universal table is truncated")
            _cpu, _sub, offset, size, align = struct.unpack_from(fmt, data, off)[:5]
            info = parse_slice(data, offset, size)
            info["slice_offset"], info["slice_size"] = offset, size
            slices.append(info)
        return {"container": "universal64" if wide else "universal", "slice_count": count, "slices": slices, "slices_not_parsed": max(count - max_slices, 0)}
    info = parse_slice(data, 0, len(data))
    info["slice_offset"], info["slice_size"] = 0, len(data)
    return {"container": "thin", "slice_count": 1, "slices": [info], "slices_not_parsed": 0}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Summarize a Mach-O header and load commands (read-only).")
    parser.add_argument("file")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--max-slices", type=int, default=8)
    args = parser.parse_args(argv)
    path = pathlib.Path(args.file)
    try:
        if path.is_symlink() or not path.is_file():
            raise ValueError("not a regular file")
        size = path.stat().st_size
        with path.open("rb") as handle:
            # headers and load commands sit at the start of each slice; a universal file needs the whole table reachable,
            # so read up to 64 MiB and say so when the file is larger
            data = handle.read(64 * 1024**2)
        result = parse_file(data, max(args.max_slices, 1))
    except (ValueError, struct.error, OSError) as exc:
        print(f"rea_macho_header_summary: {exc if isinstance(exc, ValueError) else exc.__class__.__name__}", file=sys.stderr)
        return 2
    result["file"] = path.name
    result["bytes_read"] = len(data)
    result["truncated_read"] = size > len(data)
    result["limits"] = ["entitlements and the signature are not parsed", "constants from public docs: verify against a sample",
                        "a slice beyond the first 64 MiB of a larger file is outside this read"]
    notable = [n for s in result["slices"] for n in s["notable"]]
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{path.name}: {result['container']}, {result['slice_count']} slice(s)")
        for s in result["slices"]:
            print(f"  {s['cpu']} {s['file_type']} {s['bits']}-bit, flags {','.join(s['flags']) or '-'}, platform {s['platform'] or '-'} min {s['min_os'] or '-'}, uuid {s['uuid'] or '-'}")
            print(f"    segments {','.join(g['name'] for g in s['segments'])}; libraries {len(s['libraries'])}; rpaths {len(s['rpaths'])}; signature record {s['has_code_signature']}")
            for lib in s["libraries"][:12]:
                print(f"      {lib['kind']:<8} {lib['path']}")
        for n in notable:
            print(f"  notable: {n}")
        print("  limits: " + "; ".join(result["limits"]))
    return 1 if notable else 0


if __name__ == "__main__":
    raise SystemExit(main())
