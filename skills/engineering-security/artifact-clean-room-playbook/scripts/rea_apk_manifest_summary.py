#!/usr/bin/env python3
"""Summarize an Android package (APK) from its manifest and its member list, read-only and without extracting anything.

    python -I scripts/rea_apk_manifest_summary.py APK [--json] [--max-manifest-bytes B]

Reads `AndroidManifest.xml` from the zip in memory and decodes the binary XML (AXML) container: package, version
attributes, SDK levels, permissions, components with their `exported` and intent-filter facts, and risky application flags
(`debuggable`, `allowBackup`, `usesCleartextTraffic`, a network security config reference). It also lists, from the zip
directory only: dex files, native-library ABIs, framework markers (Flutter, React Native with Hermes, Unity, Xamarin,
Cordova or Capacitor assets), signature files under META-INF and the presence of an APK signing block with the scheme ids it
carries. The binary-XML layout, attribute resource ids and signing-block ids are from public docs; verify against a real
sample before relying on a clean result. A plain-text manifest (already decoded by a tool) is accepted too.
Limits, stated in the output: resource references (`@0x7f...`) are not resolved because `resources.arsc` is not parsed;
an AAB or protobuf-encoded manifest is reported as unsupported; reflection, dynamic loading and JNI stay unknown; `exported`
absent on a component with an intent filter means the value depends on the target SDK (a candidate, not a fact); signature
files are listed, not verified (identity is not trust). The APK is never installed or launched.
Exit codes: 0 summarized, nothing notable; 1 summarized, at least one notable flag; 2 usage error or unreadable input.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import struct
import sys
import zipfile
from xml.etree import ElementTree

sys.dont_write_bytecode = True

DEFAULT_MAX = 16 * 1024**2
ATTR_BY_RESOURCE_ID = {  # fallback when the string pool lost the attribute names; from public docs, verify against a sample
    0x01010001: "label", 0x01010003: "name", 0x0101000F: "debuggable", 0x01010010: "exported",
    0x0101020C: "minSdkVersion", 0x01010270: "targetSdkVersion", 0x0101021B: "versionCode", 0x0101021C: "versionName",
}
SIG_BLOCK_IDS = {0x7109871A: "v2", 0xF05368C0: "v3", 0x1B93AD61: "v3.1"}
COMPONENT_TAGS = ("activity", "activity-alias", "service", "receiver", "provider")
MAX_CHUNKS = 200_000


class ManifestError(Exception):
    pass


def _u16(buf: bytes, off: int) -> int:
    return struct.unpack_from("<H", buf, off)[0]


def _u32(buf: bytes, off: int) -> int:
    return struct.unpack_from("<I", buf, off)[0]


def parse_string_pool(buf: bytes, start: int, size: int) -> list[str]:
    if size < 28 or start + size > len(buf):
        raise ManifestError("string pool chunk is truncated")
    count, _styles, flags, strings_start = _u32(buf, start + 8), _u32(buf, start + 12), _u32(buf, start + 16), _u32(buf, start + 20)
    if count > 1_000_000 or start + 28 + 4 * count > start + size:
        raise ManifestError("string pool declares too many strings")
    utf8 = bool(flags & 0x100)
    out: list[str] = []
    for i in range(count):
        off = start + strings_start + _u32(buf, start + 28 + 4 * i)
        try:
            if utf8:
                n = buf[off]
                off += 2 if n & 0x80 else 1
                b = buf[off]
                off += 1
                if b & 0x80:
                    b = ((b & 0x7F) << 8) | buf[off]
                    off += 1
                out.append(buf[off:off + b].decode("utf-8", "replace"))
            else:
                n = _u16(buf, off)
                off += 2
                if n & 0x8000:
                    n = ((n & 0x7FFF) << 16) | _u16(buf, off)
                    off += 2
                out.append(buf[off:off + 2 * n].decode("utf-16le", "replace"))
        except (IndexError, struct.error):
            raise ManifestError("string pool entry points outside the chunk") from None
    return out


def decode_axml(buf: bytes) -> ElementTree.Element:
    """Decode a binary manifest into an ElementTree element. Attribute names are bare (no namespace)."""
    if len(buf) < 8 or _u16(buf, 0) != 0x0003:
        raise ManifestError("not a binary XML document")
    total = min(_u32(buf, 4), len(buf))
    pos, strings, res_ids = _u16(buf, 2), [], []
    root: ElementTree.Element | None = None
    stack: list[ElementTree.Element] = []
    chunks = 0
    while pos + 8 <= total:
        chunks += 1
        if chunks > MAX_CHUNKS:
            raise ManifestError("too many chunks")
        ctype, hsize, csize = _u16(buf, pos), _u16(buf, pos + 2), _u32(buf, pos + 4)
        if csize < 8 or pos + csize > total:
            raise ManifestError("chunk size is inconsistent")
        if ctype == 0x0001:
            strings = parse_string_pool(buf, pos, csize)
        elif ctype == 0x0180:
            res_ids = [_u32(buf, pos + 8 + 4 * i) for i in range((csize - 8) // 4)]
        elif ctype == 0x0102:
            body = pos + hsize
            name_idx = _u32(buf, body + 4)
            attr_start, attr_size, attr_count = _u16(buf, body + 8), _u16(buf, body + 10), _u16(buf, body + 12)
            if attr_size < 20 or attr_count > 4096 or name_idx >= len(strings):
                raise ManifestError("element chunk is inconsistent")
            element = ElementTree.Element(strings[name_idx])
            for i in range(attr_count):
                a = body + attr_start + i * attr_size
                a_name, a_raw, dtype, data = _u32(buf, a + 4), _u32(buf, a + 8), buf[a + 15], _u32(buf, a + 16)
                name = strings[a_name] if a_name < len(strings) and strings[a_name] else ""
                if not name and a_name < len(res_ids):
                    name = ATTR_BY_RESOURCE_ID.get(res_ids[a_name], f"attr_0x{res_ids[a_name]:08x}")
                if a_raw != 0xFFFFFFFF and a_raw < len(strings):
                    value = strings[a_raw]
                elif dtype == 0x03 and data < len(strings):
                    value = strings[data]
                elif dtype == 0x12:
                    value = "true" if data else "false"
                elif dtype in (0x10, 0x11):
                    value = str(struct.unpack("<i", struct.pack("<I", data))[0])
                elif dtype == 0x01:
                    value = f"@0x{data:08x}"
                else:
                    value = f"type0x{dtype:02x}:0x{data:08x}"
                element.set(name or f"attr{i}", value)
            if stack:
                stack[-1].append(element)
            elif root is None:
                root = element
            stack.append(element)
        elif ctype == 0x0103:
            if stack:
                stack.pop()
        pos += csize
    if root is None:
        raise ManifestError("no root element")
    return root


def summarize_manifest(root: ElementTree.Element) -> tuple[dict, list[str]]:
    flags: list[str] = []
    app = root.find("application")
    uses_sdk = root.find("uses-sdk")
    summary = {
        "package": root.get("package"),
        "version_code": root.get("versionCode"),
        "version_name": root.get("versionName"),
        "min_sdk": uses_sdk.get("minSdkVersion") if uses_sdk is not None else None,
        "target_sdk": uses_sdk.get("targetSdkVersion") if uses_sdk is not None else None,
        "permissions": sorted({p.get("name") for p in root.findall("uses-permission") if p.get("name")}),
        "application": {},
        "components": [],
    }
    if app is not None:
        for key in ("debuggable", "allowBackup", "usesCleartextTraffic", "networkSecurityConfig", "name", "extractNativeLibs"):
            if app.get(key) is not None:
                summary["application"][key] = app.get(key)
        if app.get("debuggable") == "true":
            flags.append("application is debuggable")
        if app.get("allowBackup") == "true":
            flags.append("allowBackup is true")
        if app.get("usesCleartextTraffic") == "true":
            flags.append("usesCleartextTraffic is true")
        for tag in COMPONENT_TAGS:
            for comp in app.findall(tag):
                filters = comp.findall("intent-filter")
                exported = comp.get("exported")
                entry = {
                    "kind": tag, "name": comp.get("name"), "exported": exported,
                    "intent_filters": len(filters),
                    "actions": sorted({a.get("name") for f in filters for a in f.findall("action") if a.get("name")})[:8],
                    "browsable": any(c.get("name") == "android.intent.category.BROWSABLE" for f in filters for c in f.findall("category")),
                    "permission": comp.get("permission"),
                }
                if tag == "provider":
                    entry["authorities"] = comp.get("authorities")
                    entry["grant_uri_permissions"] = comp.get("grantUriPermissions")
                summary["components"].append(entry)
                if exported == "true" and not comp.get("permission"):
                    flags.append(f"exported {tag} without a permission: {comp.get('name')}")
                elif exported is None and filters:
                    flags.append(f"{tag} with an intent filter and no explicit exported: {comp.get('name')} (depends on target SDK)")
    return summary, flags[:60]


def zip_facts(archive: zipfile.ZipFile, path: pathlib.Path) -> dict:
    names = archive.namelist()
    abis = sorted({n.split("/")[1] for n in names if n.startswith("lib/") and n.count("/") >= 2})
    libs = {n.rsplit("/", 1)[-1] for n in names if n.startswith("lib/")}
    markers = []
    if "libflutter.so" in libs:
        markers.append("flutter")
    if "libhermes.so" in libs or any(n.endswith("index.android.bundle") for n in names):
        markers.append("react-native")
    if "libunity.so" in libs:
        markers.append("unity")
    if any(n.startswith("assets/bin/Data/") for n in names) and "unity" not in markers:
        markers.append("unity-data")
    if any(n.startswith("assets/www/") for n in names) or any(n.endswith("cordova.js") for n in names):
        markers.append("web-assets (cordova or capacitor)")
    if any(n.startswith("assemblies/") or n.endswith("Mono.Android.dll") for n in names):
        markers.append("xamarin or maui")
    return {
        "dex_files": sorted(n for n in names if re.fullmatch(r"classes\d*\.dex", n)),
        "native_abis": abis,
        "framework_markers": markers,
        "signature_files": sorted(n for n in names if n.startswith("META-INF/") and n.rsplit(".", 1)[-1].upper() in ("RSA", "DSA", "EC", "SF", "MF"))[:20],
        "has_resources_arsc": "resources.arsc" in names,
        "signing_block": signing_block_ids(path),
        "members": len(names),
    }


def signing_block_ids(path: pathlib.Path) -> dict:
    """Scheme ids in the APK signing block that precedes the central directory, if present. Bounded reads only."""
    try:
        with path.open("rb") as h:
            size = h.seek(0, 2)
            tail = min(size, 65_557 + 22)
            h.seek(size - tail)
            blob = h.read(tail)
            eocd = blob.rfind(b"PK\x05\x06")
            if eocd < 0:
                return {"present": False}
            cd_offset = struct.unpack_from("<I", blob, eocd + 16)[0]
            if cd_offset < 24 or cd_offset > size:
                return {"present": False}
            h.seek(cd_offset - 24)
            footer = h.read(24)
            if footer[8:] != b"APK Sig Block 42":
                return {"present": False}
            block_size = struct.unpack("<Q", footer[:8])[0]
            if block_size < 24 or block_size + 8 > cd_offset or block_size > 64 * 1024**2:
                return {"present": True, "ids": [], "note": "block size inconsistent"}
            h.seek(cd_offset - block_size)
            pairs = h.read(block_size - 24)
            ids, pos = [], 0
            while pos + 12 <= len(pairs) and len(ids) < 32:
                pair_len = struct.unpack_from("<Q", pairs, pos)[0]
                if pair_len < 4 or pos + 8 + pair_len > len(pairs):
                    break
                pair_id = struct.unpack_from("<I", pairs, pos + 8)[0]
                ids.append(SIG_BLOCK_IDS.get(pair_id, f"0x{pair_id:08x}"))
                pos += 8 + pair_len
            return {"present": True, "ids": ids}
    except (OSError, struct.error):
        return {"present": False, "note": "unreadable"}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Summarize an APK's manifest and member list (read-only, no extraction).")
    parser.add_argument("apk")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--max-manifest-bytes", type=int, default=DEFAULT_MAX)
    args = parser.parse_args(argv)
    path = pathlib.Path(args.apk)
    try:
        if path.is_symlink() or not path.is_file():
            raise ManifestError("not a regular file")
        with zipfile.ZipFile(path) as archive:
            try:
                info = archive.getinfo("AndroidManifest.xml")
            except KeyError:
                raise ManifestError("no AndroidManifest.xml at the root (an AAB keeps it under base/manifest/ as protobuf: unsupported)") from None
            if info.flag_bits & 1:
                raise ManifestError("manifest member is encrypted")
            if info.file_size > args.max_manifest_bytes:
                raise ManifestError("manifest larger than --max-manifest-bytes")
            raw = archive.read(info)
            facts = zip_facts(archive, path)
        root = ElementTree.fromstring(raw) if raw.lstrip()[:5] == b"<?xml" or raw.lstrip()[:1] == b"<" else decode_axml(raw)
        summary, flags = summarize_manifest(root)
    except (ManifestError, zipfile.BadZipFile, OSError, ElementTree.ParseError, struct.error, IndexError) as exc:
        print(f"rea_apk_manifest_summary: {exc if isinstance(exc, ManifestError) else exc.__class__.__name__}", file=sys.stderr)
        return 2
    result = {"file": path.name, "manifest": summary, "package_facts": facts, "notable": flags,
              "untrusted_content": True,
              "limits": ["resource references are not resolved (resources.arsc is not parsed)", "reflection, dynamic loading and JNI are unknown",
                         "signature files are listed, not verified", "the APK was not installed or launched"]}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{path.name}: package {summary['package']} v{summary['version_name']} ({summary['version_code']}), sdk {summary['min_sdk']}..{summary['target_sdk']}")
        print(f"  permissions {len(summary['permissions'])}, components {len(summary['components'])}, dex {len(facts['dex_files'])}, abis {','.join(facts['native_abis']) or '-'}, markers {','.join(facts['framework_markers']) or '-'}")
        print(f"  signing block: {facts['signing_block']}")
        for flag in flags:
            print("  notable: " + "".join(c if c.isprintable() else "?" for c in flag))
        print("  limits: " + "; ".join(result["limits"]))
    return 1 if flags else 0


if __name__ == "__main__":
    raise SystemExit(main())
