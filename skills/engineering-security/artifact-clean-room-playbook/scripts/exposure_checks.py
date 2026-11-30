#!/usr/bin/env python3
"""Release-exposure checks for a build YOU ship or are authorized to audit. Read-only; the build is never executed.

    python -I scripts/exposure_checks.py TARGET [--json] [--fail-on high|medium|low]
                                         [--max-files N] [--max-read-mb N] [--max-binary-mb N]

TARGET is an unpacked build folder, or one zip, tar or asar archive (a packaged app, apk, jar, installer payload).
Nothing is extracted, executed or followed through symbolic links.

Every check has a fixed id, a fixed severity and a fixed remediation. Status is one of
  exposed       the exposure was seen; the observation says where, never the matched bytes
  not_observed  looked, and did not see it, within the stated coverage (not a promise it is absent)
  unknown       could not decide (unreadable, too large, unsupported layout)
  not_assessed  this script does not test it; the next probe is named
A check that does not apply to the target (no JavaScript, no executables) is listed once under coverage.inapplicable.
There is no pass verdict and no grade: a run with no `exposed` rows is not a clearance.

Check ids: EXP-SOURCEMAP-SOURCES, EXP-DEBUG-COMPANION, EXP-PE-PDB-PATH, EXP-GO-BUILDPATH, EXP-FUSE-RUN-AS-NODE,
EXP-FUSE-NODE-OPTIONS-ENV, EXP-FUSE-NODE-INSPECT, EXP-FUSE-ASAR-INTEGRITY, EXP-FUSE-ONLY-ASAR,
EXP-PAYLOAD-EXTRACTABLE, EXP-CREDENTIAL-MARKER, EXP-HARDENING-NATIVE, EXP-ANDROID-MANIFEST.
The Electron fuse layout and the PyInstaller and Node SEA markers are written from public documentation and checked
only against synthetic fixtures and local samples: confirm them against current docs before relying on a result.

Exit codes: 0 report written (default); 1 with --fail-on, an `exposed` check at or above that severity;
2 usage error or unreadable target.
"""

from __future__ import annotations

import argparse
import base64
import importlib.util
import json
import os
import pathlib
import re
import struct
import sys

sys.dont_write_bytecode = True

SEVERITY = {"low": 1, "medium": 2, "high": 3}
FUSE_MIN_BYTES = 20 * 1024 * 1024  # an Electron main binary is far larger; smaller files are not searched for fuses
EXEC_MIN_BYTES = 1024 * 1024
FUSE_SENTINEL = b"dL7pKGdnNz796PbbjQWNKmHXBZaB9tsX"
SEA_SENTINEL = b"NODE_SEA_FUSE_fce680ab2cc467b6e072b8b5df1996b2"
PYINSTALLER_COOKIE = b"MEI\x0c\x0b\x0a\x0b\x0e"
GO_MARKER = b"\xff Go buildinf:"
GO_HOME_PATH = re.compile(rb"(?:/home/|/Users/|[A-Za-z]:\\+Users\\+)[^\x00\s]{1,200}?\.go")
INLINE_MAP = re.compile(rb"sourceMappingURL=data:application/json[^,]*;base64,([A-Za-z0-9+/=]{20,})")
HOME_SEGMENT = re.compile(rb"(?:/home/|/Users/|[A-Za-z]:\\+Users\\+)")
FUSES = {  # wire index -> (check id, severity, label, exposed when wire byte is)
    0: ("EXP-FUSE-RUN-AS-NODE", "high", "RunAsNode", b"1"),
    2: ("EXP-FUSE-NODE-OPTIONS-ENV", "medium", "EnableNodeOptionsEnvironmentVariable", b"1"),
    3: ("EXP-FUSE-NODE-INSPECT", "medium", "EnableNodeCliInspectArguments", b"1"),
    4: ("EXP-FUSE-ASAR-INTEGRITY", "medium", "EnableEmbeddedAsarIntegrityValidation", b"0"),
    5: ("EXP-FUSE-ONLY-ASAR", "medium", "OnlyLoadAppFromAsar", b"0"),
}
CHECKS = {  # id -> (title, severity, fixed remediation)
    "EXP-SOURCEMAP-SOURCES": ("Source maps that embed original sources", "high", "Do not ship .map files or inline maps with sourcesContent; upload them to the error tracker instead."),
    "EXP-DEBUG-COMPANION": ("Debug companions shipped in the build", "medium", "Keep .pdb, .dSYM, .debug and .dwp files out of the release artifact; archive them privately for crash symbolication."),
    "EXP-PE-PDB-PATH": ("Absolute build path in a PE debug directory", "medium", "Build with a path-mapping or deterministic flag so the PDB path is relative, or strip the debug directory."),
    "EXP-GO-BUILDPATH": ("Developer home path inside a Go binary", "low", "Build with -trimpath so source paths do not leak the build machine layout."),
    "EXP-FUSE-RUN-AS-NODE": ("Electron fuse RunAsNode is enabled", "high", "Flip the RunAsNode fuse off unless the app needs it; any local user can otherwise run the binary as a Node interpreter."),
    "EXP-FUSE-NODE-OPTIONS-ENV": ("Electron fuse EnableNodeOptionsEnvironmentVariable is enabled", "medium", "Flip the fuse off so NODE_OPTIONS cannot inject code into the packaged app."),
    "EXP-FUSE-NODE-INSPECT": ("Electron fuse EnableNodeCliInspectArguments is enabled", "medium", "Flip the fuse off so --inspect style flags cannot attach a debugger to the main process."),
    "EXP-FUSE-ASAR-INTEGRITY": ("Electron ASAR integrity validation is not enabled", "medium", "Enable EnableEmbeddedAsarIntegrityValidation together with signing so a modified app.asar is rejected."),
    "EXP-FUSE-ONLY-ASAR": ("Electron may load app code outside the ASAR", "medium", "Enable OnlyLoadAppFromAsar so a loose app folder cannot override the packaged code."),
    "EXP-PAYLOAD-EXTRACTABLE": ("Application payload extractable without a key", "low", "Treat packaged code as public: keep secrets and licence logic off the client; packaging is not protection."),
    "EXP-CREDENTIAL-MARKER": ("Provider-shaped credential markers in shipped files", "high", "Revoke and rotate the credential first, then remove it from the build and move it to server-side configuration."),
    "EXP-HARDENING-NATIVE": ("Native hardening flags", "medium", "Run a hardening reader for the platform (named in the observation) and record the result."),
    "EXP-ANDROID-MANIFEST": ("Android manifest exposure flags", "medium", "Decode the manifest with an Android resource tool and review debuggable, allowBackup, cleartext and exported components."),
}
BINARY_SUFFIXES = (".exe", ".dll", ".node", ".so", ".dylib", ".sys")
DEBUG_SUFFIXES = (".pdb", ".debug", ".dbg", ".dwp")


def _load_sibling(name: str):
    path = pathlib.Path(__file__).resolve().with_name(f"{name}.py")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


AI = _load_sibling("archive_inventory")
SP = _load_sibling("secret_path_scan")


class DirSource:
    kind = "directory"

    def __init__(self, root: pathlib.Path, max_files: int):
        self.root = root
        self.sizes: dict[str, int] = {}
        self.truncated = False
        for current, dirs, files in os.walk(root, followlinks=False):
            dirs[:] = sorted(d for d in dirs if not os.path.islink(os.path.join(current, d)))
            for name in sorted(files):
                full = os.path.join(current, name)
                if os.path.islink(full):
                    continue
                if len(self.sizes) >= max_files:
                    self.truncated = True
                    return
                self.sizes[pathlib.Path(full).relative_to(root).as_posix()] = os.path.getsize(full)
            for d in dirs:  # directory names matter for .dSYM bundles
                self.sizes.setdefault(pathlib.Path(current, d).relative_to(root).as_posix() + "/", 0)

    def read(self, name: str, limit: int) -> bytes:
        with (self.root / name).open("rb") as handle:
            return handle.read(limit)

    def read_tail(self, name: str, count: int) -> bytes:
        with (self.root / name).open("rb") as handle:
            handle.seek(0, os.SEEK_END)
            handle.seek(max(0, handle.tell() - count))
            return handle.read(count)

    def find_after(self, name: str, needle: bytes, after: int, limit: int) -> bytes | None:
        """Bytes following the first occurrence of needle within the first `limit` bytes, read in blocks."""
        keep = len(needle) + after
        carry, seen = b"", 0
        with (self.root / name).open("rb") as handle:
            while seen < limit:
                chunk = handle.read(min(8 * 1024 * 1024, limit - seen))
                if not chunk:
                    return None
                buf = carry + chunk
                index = buf.find(needle)
                if index >= 0:
                    tail = buf[index + len(needle) : index + len(needle) + after]
                    if len(tail) < after:
                        tail += handle.read(after - len(tail))
                    return tail
                carry = buf[-(keep - 1) :]
                seen += len(chunk)
        return None


class ArchiveSource:
    def __init__(self, path: pathlib.Path, max_files: int):
        self.path = path
        self.inventory = AI.list_archive(path)
        self.kind = self.inventory.kind
        self.truncated = self.inventory.truncated or len(self.inventory.entries) > max_files
        self.sizes: dict[str, int] = {}
        for entry in self.inventory.entries[:max_files]:
            if {"absolute", "traversal", "nul"} & set(entry.flags):
                continue
            self.sizes[entry.name if entry.kind != "dir" else entry.name.rstrip("/") + "/"] = entry.size
        self.unpacked = {e.name for e in self.inventory.entries if e.extra.get("unpacked")}

    def read(self, name: str, limit: int) -> bytes:
        return AI.read_member(self.path, name, limit)

    def read_tail(self, name: str, count: int) -> bytes:
        return self.read(name, 256 * 1024 * 1024)[-count:]

    def find_after(self, name: str, needle: bytes, after: int, limit: int) -> bytes | None:
        data = self.read(name, limit)
        index = data.find(needle)
        return None if index < 0 else data[index + len(needle) : index + len(needle) + after]


class Run:
    def __init__(self, source, max_read: int, max_binary: int):
        self.source, self.max_read, self.max_binary = source, max_read, max_binary
        self.files = sorted(n for n in source.sizes if not n.endswith("/"))
        self.dirs = sorted(n for n in source.sizes if n.endswith("/"))
        self.read_count = 0
        self.bytes_read = 0
        self.unreadable = 0
        self.too_large = 0
        self.inapplicable: list[str] = []
        self.results: list[dict] = []

    def get(self, name: str, limit: int | None = None) -> bytes | None:
        limit = limit or self.max_read
        if self.source.sizes.get(name, 0) > limit:
            self.too_large += 1
        try:
            data = self.source.read(name, limit)
        except (OSError, KeyError, ValueError, AI.ArchiveError):
            self.unreadable += 1
            return None
        self.read_count += 1
        self.bytes_read += len(data)
        return data

    def add(self, check_id: str, status: str, observation: str, locations: list[str] | None = None) -> None:
        title, severity, remediation = CHECKS[check_id]
        self.results.append({
            "id": check_id, "title": title, "severity": severity, "status": status,
            "observation": observation, "locations": [AI.safe_text(x)[:200] for x in (locations or [])[:20]],
            "remediation": remediation,
        })

    def skip(self, check_id: str) -> None:
        self.inapplicable.append(check_id)


def pe_debug_path(buf: bytes) -> tuple[str, bytes | None]:
    """('path', bytes) when a CodeView path was read, ('none', None) when there is none, ('truncated', None) if unreadable."""
    try:
        pe = struct.unpack_from("<I", buf, 60)[0]
        if buf[pe : pe + 4] != b"PE\x00\x00":
            return "none", None
        sections, opt_size = struct.unpack_from("<H", buf, pe + 6)[0], struct.unpack_from("<H", buf, pe + 20)[0]
        opt = pe + 24
        magic = struct.unpack_from("<H", buf, opt)[0]
        dd = opt + (96 if magic == 0x10B else 112) + 8 * 6
        dbg_rva, dbg_size = struct.unpack_from("<II", buf, dd)
        if not dbg_rva:
            return "none", None
        table = opt + opt_size

        def to_offset(rva: int) -> int | None:
            for i in range(sections):
                vsize, va, raw_size, raw_ptr = struct.unpack_from("<IIII", buf, table + 40 * i + 8)
                if va <= rva < va + max(vsize, raw_size):
                    return raw_ptr + rva - va
            return None

        start = to_offset(dbg_rva)
        if start is None:
            return "none", None
        for i in range(min(dbg_size // 28, 16)):
            kind, size, _, ptr = struct.unpack_from("<IIII", buf, start + 28 * i + 12)
            if kind == 2:
                blob = buf[ptr : ptr + size]
                if len(blob) < size:
                    return "truncated", None
                if blob[:4] == b"RSDS":
                    return "path", blob[24:].split(b"\x00")[0]
        return "none", None
    except struct.error:
        return "truncated", None


def check_sourcemaps(run: Run) -> None:
    web = [n for n in run.files if n.lower().endswith((".js", ".mjs", ".cjs", ".css", ".map"))]
    if not web:
        return run.skip("EXP-SOURCEMAP-SOURCES")
    exposed, undecided, examined = [], 0, 0
    for name in [n for n in web if n.lower().endswith(".map")][:2000]:
        data = run.get(name)
        if data is None or run.source.sizes.get(name, 0) > run.max_read:
            undecided += 1
            continue
        examined += 1
        try:
            content = json.loads(data.decode("utf-8")).get("sourcesContent")
        except (UnicodeDecodeError, json.JSONDecodeError, AttributeError):
            undecided += 1
            continue
        if isinstance(content, list) and any(isinstance(x, str) and x for x in content):
            exposed.append(name)
    for name in [n for n in web if n.lower().endswith((".js", ".mjs", ".cjs"))][:3000]:
        if run.source.sizes.get(name, 0) > 8 * 1024 * 1024:
            continue
        data = run.get(name, 8 * 1024 * 1024)
        match = INLINE_MAP.search(data or b"")
        if not match:
            continue
        examined += 1
        try:
            content = json.loads(base64.b64decode(match.group(1)).decode("utf-8")).get("sourcesContent")
        except (ValueError, UnicodeDecodeError, AttributeError):
            undecided += 1
            continue
        if isinstance(content, list) and any(isinstance(x, str) and x for x in content):
            exposed.append(name + " (inline map)")
    if exposed:
        run.add("EXP-SOURCEMAP-SOURCES", "exposed", f"{len(exposed)} map(s) embed original source text", exposed)
    elif undecided:
        run.add("EXP-SOURCEMAP-SOURCES", "unknown", f"{undecided} map(s) could not be parsed or read in full; {examined} others had no embedded sources")
    else:
        run.add("EXP-SOURCEMAP-SOURCES", "not_observed", f"{examined} map(s) examined, none with embedded sources")


def check_debug_companions(run: Run) -> None:
    hits = [n for n in run.files if n.lower().endswith(DEBUG_SUFFIXES)] + [d for d in run.dirs if d.lower().rstrip("/").endswith(".dsym")]
    if hits:
        run.add("EXP-DEBUG-COMPANION", "exposed", f"{len(hits)} debug companion(s) present", hits)
    else:
        run.add("EXP-DEBUG-COMPANION", "not_observed", f"no .pdb, .dSYM, .debug, .dbg or .dwp among {len(run.files)} file(s)")


def native_candidates(run: Run) -> list[str]:
    return [n for n in run.files if n.lower().endswith(BINARY_SUFFIXES)]


def exec_candidates(run: Run) -> list[str]:
    """Main-executable-looking files of 1 MiB or more: an .exe/.so/.dylib, or a name with no extension."""
    return [n for n in run.files if run.source.sizes[n] >= EXEC_MIN_BYTES
            and (n.lower().endswith((".exe", ".so", ".dylib")) or "." not in os.path.basename(n))][:100]


def check_pe_and_go(run: Run) -> None:
    pe_files = [n for n in native_candidates(run) if n.lower().endswith((".exe", ".dll", ".node", ".sys"))]
    if not pe_files:
        run.skip("EXP-PE-PDB-PATH")
        run.skip("EXP-GO-BUILDPATH")
        return
    pe_exposed, pe_truncated, pe_seen = [], 0, 0
    go_exposed, go_seen = [], 0
    for name in pe_files[:200]:
        data = run.get(name, run.max_read)
        if not data or data[:2] != b"MZ":
            continue
        pe_seen += 1
        status, path = pe_debug_path(data)
        if status == "truncated" or run.source.sizes.get(name, 0) > run.max_read:
            pe_truncated += 1
        if path and (re.match(rb"^(?:[A-Za-z]:|\\\\|/)", path)):
            home = " containing a user-home segment" if HOME_SEGMENT.search(path) else ""
            pe_exposed.append(f"{name} (absolute path, {len(path)} chars{home})")
        if GO_MARKER in data:
            go_seen += 1
            if GO_HOME_PATH.search(data):
                go_exposed.append(name)
    if pe_exposed:
        run.add("EXP-PE-PDB-PATH", "exposed", f"{len(pe_exposed)} PE file(s) carry an absolute PDB path (text not shown)", pe_exposed)
    elif pe_truncated:
        run.add("EXP-PE-PDB-PATH", "unknown", f"{pe_truncated} PE file(s) were larger than the read cap or malformed")
    else:
        run.add("EXP-PE-PDB-PATH", "not_observed", f"{pe_seen} PE file(s) read; no absolute CodeView path")
    if go_exposed:
        run.add("EXP-GO-BUILDPATH", "exposed", f"{len(go_exposed)} Go binary(ies) embed a developer home path (text not shown)", go_exposed)
    elif go_seen:
        run.add("EXP-GO-BUILDPATH", "not_observed", f"{go_seen} Go binary(ies) read; no home-style source path")
    else:
        run.skip("EXP-GO-BUILDPATH")


def check_fuses(run: Run) -> None:
    big = [n for n in run.files if run.source.sizes[n] >= FUSE_MIN_BYTES
           and (n.lower().endswith((".exe", ".so", ".dylib")) or "." not in os.path.basename(n) or "electron" in n.lower())]
    big.sort(key=lambda n: -run.source.sizes[n])
    wire = None
    where = ""
    for name in big[:8]:
        try:
            tail = run.source.find_after(name, FUSE_SENTINEL, 2 + 16, run.max_binary)
        except (OSError, KeyError, ValueError, AI.ArchiveError):
            run.unreadable += 1
            continue
        if tail is not None:
            wire, where = tail, name
            break
    if wire is None:
        for check_id, *_ in FUSES.values():
            run.skip(check_id)
        return
    version, length = wire[0], wire[1] if len(wire) > 1 else 0
    states = wire[2 : 2 + length]
    for index, (check_id, _, label, bad) in FUSES.items():
        if version != 1 or index >= len(states):
            run.add(check_id, "unknown", f"fuse wire version {version} with {len(states)} entries: layout not understood", [where])
            continue
        state = states[index : index + 1]
        if state == b"r":
            run.add(check_id, "unknown", f"{label} is removed from this Electron build", [where])
        elif state == bad:
            run.add(check_id, "exposed", f"{label} is {'enabled' if state == b'1' else 'disabled'}", [where])
        else:
            run.add(check_id, "not_observed", f"{label} is {'enabled' if state == b'1' else 'disabled'}", [where])


def check_payload(run: Run) -> None:
    found: list[str] = []
    for name in run.files:
        low = name.lower()
        if low.endswith("app.asar") and "unpacked" not in low:
            found.append(f"{name} (asar: listable and extractable without a key)")
        elif low.endswith("resources/app/package.json"):
            found.append(f"{name} (loose application folder)")
    for name in exec_candidates(run):
        if run.source.sizes[name] > run.max_binary:
            continue
        try:
            tail = run.source.find_after(name, SEA_SENTINEL, 2, run.max_binary)
        except (OSError, KeyError, ValueError, AI.ArchiveError):
            run.unreadable += 1
            continue
        if tail and tail[:2] == b":1":
            found.append(f"{name} (Node single-executable blob injected)")
    for name in exec_candidates(run):
        try:
            tail = run.source.read_tail(name, 8192)
        except (OSError, KeyError, ValueError, AI.ArchiveError):
            run.unreadable += 1
            continue
        if PYINSTALLER_COOKIE in tail:
            found.append(f"{name} (PyInstaller archive cookie at the tail)")
    if found:
        run.add("EXP-PAYLOAD-EXTRACTABLE", "exposed", f"{len(found)} extractable application payload(s)", found)
    else:
        run.add("EXP-PAYLOAD-EXTRACTABLE", "not_observed", "no app.asar, loose app folder, injected SEA blob or PyInstaller cookie seen")


def check_credentials(run: Run) -> None:
    hits: dict[str, list[str]] = {}
    scanned = 0
    for name in run.files[:5000]:
        if run.source.sizes.get(name, 0) > run.max_read or name.lower().endswith(BINARY_SUFFIXES):
            continue
        data = run.get(name, run.max_read)
        if data is None:
            continue
        scanned += 1
        for finding in SP.scan_bytes(data, SP.TOKEN_RULES):
            if finding["severity"] == "high":
                hits.setdefault(finding["rule"], []).append(f"{name} @{finding['offset']}")
    if hits:
        lines = [f"{rule}: {loc}" for rule, locs in sorted(hits.items()) for loc in locs[:5]]
        run.add("EXP-CREDENTIAL-MARKER", "exposed", f"{sum(len(v) for v in hits.values())} marker(s) of {len(hits)} rule(s); matched text is never shown", lines)
    else:
        run.add("EXP-CREDENTIAL-MARKER", "not_observed", f"{scanned} non-binary file(s) scanned with {len([r for r in SP.TOKEN_RULES if r[1] == 'high'])} provider-shaped rules; binaries not scanned")


def check_not_assessed(run: Run) -> None:
    if native_candidates(run):
        run.add("EXP-HARDENING-NATIVE", "not_assessed", "not tested here; next probe: PE DllCharacteristics (ASLR, DEP, CFG), ELF RELRO/PIE/NX/canary, Mach-O signature and hardened runtime with the platform's own readers")
    else:
        run.skip("EXP-HARDENING-NATIVE")
    if any(n.endswith("AndroidManifest.xml") for n in run.files):
        run.add("EXP-ANDROID-MANIFEST", "not_assessed", "binary manifest present; next probe: decode it (apktool or aapt2) and review debuggable, allowBackup, cleartext traffic and exported components")
    else:
        run.skip("EXP-ANDROID-MANIFEST")


def run_checks(target: pathlib.Path, max_files: int, max_read: int, max_binary: int) -> dict:
    if target.is_symlink():
        raise ValueError("refusing a symbolic link")
    source = DirSource(target, max_files) if target.is_dir() else ArchiveSource(target, max_files)
    run = Run(source, max_read, max_binary)
    for step in (check_sourcemaps, check_debug_companions, check_pe_and_go, check_fuses, check_payload, check_credentials, check_not_assessed):
        step(run)
    order = list(CHECKS)
    run.results.sort(key=lambda r: order.index(r["id"]))
    counts: dict[str, int] = {}
    for r in run.results:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    return {
        "tool": "exposure_checks",
        "target": {"name": target.name, "kind": source.kind},
        "checks": run.results,
        "status_counts": counts,
        "coverage": {
            "files_listed": len(run.files), "listing_truncated": bool(source.truncated),
            "read_calls": run.read_count, "bytes_read": run.bytes_read,
            "reads_failed": run.unreadable, "files_over_read_cap": run.too_large,
            "inapplicable": sorted(set(run.inapplicable)),
            "limits": {"max_files": max_files, "max_read_bytes": max_read, "max_binary_bytes": max_binary},
        },
        "note": "no pass verdict and no grade: absence of an exposed row is not a clearance",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only release-exposure checks with fixed ids and no grade.")
    parser.add_argument("target")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--fail-on", choices=sorted(SEVERITY), help="exit 1 when an exposed check has at least this severity")
    parser.add_argument("--max-files", type=int, default=20000)
    parser.add_argument("--max-read-mb", type=int, default=64)
    parser.add_argument("--max-binary-mb", type=int, default=400)
    args = parser.parse_args(argv)
    target = pathlib.Path(args.target)
    if not target.exists():
        print(f"exposure_checks: no such path: {target.name}", file=sys.stderr)
        return 2
    try:
        report = run_checks(target, args.max_files, args.max_read_mb * 1024 * 1024, args.max_binary_mb * 1024 * 1024)
    except (ValueError, OSError, AI.ArchiveError) as exc:
        print(f"exposure_checks: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        for r in report["checks"]:
            print(f"{r['status']:<13} {r['severity']:<6} {r['id']}: {r['observation']}")
            for loc in r["locations"][:5]:
                print(f"{'':<21}- {loc}")
        cov = report["coverage"]
        print(f"coverage: {cov['files_listed']} file(s) listed, {cov['read_calls']} read call(s); inapplicable: {', '.join(cov['inapplicable']) or 'none'}")
        print(report["note"])
    if args.fail_on:
        floor = SEVERITY[args.fail_on]
        if any(r["status"] == "exposed" and SEVERITY[r["severity"]] >= floor for r in report["checks"]):
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
