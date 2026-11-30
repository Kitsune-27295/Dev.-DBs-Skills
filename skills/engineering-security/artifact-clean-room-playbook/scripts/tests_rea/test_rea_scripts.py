#!/usr/bin/env python3
"""Tests for the seven rea_*.py helpers. Standard library only; every fixture is synthetic and built in a temporary folder.

    python -B -I scripts/tests_rea/test_rea_scripts.py            # from the skill folder
    python -B -m unittest discover -s scripts/tests_rea -p "test_*.py"

Honest scope: the binary fixtures (binary XML manifest, APK signing block, Mach-O, source-map VLQ) are produced by encoders
written in this file from public format descriptions, so they prove the parsers agree with those descriptions, not that
they agree with every real-world sample. Run the helpers on one real sample of each format before relying on them.
Token-shaped strings are assembled at run time so this file holds no credential-shaped literal.
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import pathlib
import struct
import sys
import tarfile
import tempfile
import unittest
import zipfile

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
SCRIPTS = HERE.parent


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


BL = load("rea_evidence_bundle_lint")
VD = load("rea_version_diff_inventory")
ST = load("rea_string_triage")
SM = load("rea_sourcemap_inspect")
AM = load("rea_apk_manifest_summary")
MH = load("rea_macho_header_summary")
OL = load("rea_obligation_ledger_lint")


def run_main(module, argv: list[str]) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = module.main(argv)
        except SystemExit as exc:  # argparse exits with 0 for --help and 2 for a usage error
            code = int(exc.code or 0)
    return code, out.getvalue(), err.getvalue()


class TmpCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = pathlib.Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, name: str, data: bytes | str) -> pathlib.Path:
        path = self.tmp / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
        return path


class HelpAndUsage(unittest.TestCase):
    def test_every_helper_has_help_and_rejects_missing_args(self):
        for module in (BL, VD, ST, SM, AM, MH, OL):
            code, out, _ = run_main(module, ["--help"])
            self.assertEqual(code, 0, module.__name__)
            self.assertIn("usage", out.lower())
            code, _, _ = run_main(module, [])
            self.assertEqual(code, 2, module.__name__)


def ev(n: int, **over) -> dict:
    record = {
        "evidence_id": "ev_" + f"{n:064x}", "evidence_format": 2, "subject": {}, "provider": {}, "analysis_profile": None,
        "predicate_type": "x", "operation": "inspect_artifact", "parameters": {}, "raw_result": None, "normalized_result": {},
        "confidence": "observed", "authority": "shipped-artifact", "environment": None, "limitations": ["bounded"],
        "relationship_coverage": None, "locations": [], "evidence_links": [],
    }
    record.update(over)
    return record


def bundle(records=None, unknowns=None, **over) -> dict:
    data = {"evidence_format": 2, "artifacts": [], "providers": [], "environments": [], "scenarios": [], "captures": [],
            "unknowns": unknowns or [], "records": records if records is not None else [ev(1), ev(2)]}
    data.update(over)
    return data


class BundleLint(TmpCase):
    def run_bundle(self, data, *extra):
        path = self.write("b.json", json.dumps(data))
        return run_main(BL, [str(path), "--json", *extra])

    def rules(self, data, *extra):
        code, out, _ = self.run_bundle(data, *extra)
        return code, {f["rule"] for f in json.loads(out)["findings"]}

    def test_clean_bundle(self):
        code, rules = self.rules(bundle())
        self.assertEqual((code, rules), (0, set()))

    def test_bad_format_and_missing_section(self):
        data = bundle(evidence_format=1)
        del data["captures"]
        code, rules = self.rules(data)
        self.assertEqual(code, 1)
        self.assertTrue({"B001", "B002"} <= rules)

    def test_duplicate_and_bad_id(self):
        code, rules = self.rules(bundle([ev(1), ev(1), ev(2, evidence_id="ev_short")]))
        self.assertEqual(code, 1)
        self.assertIn("B003", rules)

    def test_enums_and_missing_keys(self):
        bad = ev(1, confidence="certain", authority="trust-me")
        del bad["limitations"]
        code, rules = self.rules(bundle([bad]))
        self.assertEqual(code, 1)
        self.assertTrue({"B004", "B005"} <= rules)

    def test_link_to_missing_record_is_a_warning_and_strict_fails(self):
        data = bundle([ev(1, evidence_links=["ev_" + "f" * 64])])
        code, rules = self.rules(data)
        self.assertEqual((code, rules), (0, {"B006"}))
        self.assertEqual(self.rules(data, "--strict")[0], 1)

    def test_unknown_rules(self):
        resolved = {"unknown_id": "u1", "status": "resolved", "resolution": None, "supporting_evidence_ids": []}
        contra = {"unknown_id": "u2", "status": "contradicted", "resolution": None, "contradicting_evidence_ids": []}
        code, rules = self.rules(bundle(unknowns=[resolved, contra]))
        self.assertEqual(code, 1)
        self.assertIn("B008", rules)

    def test_scenario_authority(self):
        data = bundle(scenarios=[{"evidence_id": "ev_" + f"{1:064x}", "operation": "x", "authority": "shipped-artifact"}])
        self.assertIn("B009", self.rules(data)[1])

    def test_observed_with_inference_authority_warns(self):
        self.assertIn("B010", self.rules(bundle([ev(1, authority="analyst-inference")]))[1])

    def test_privacy_scan_counts_without_printing(self):
        token = "AKIA" + "ABCDEFGHIJKLMNOP"
        data = bundle([ev(1, raw_result={"s": token})])
        code, out, _ = self.run_bundle(data, "--privacy")
        self.assertNotIn(token, out)
        self.assertIn("P001", out)

    def test_not_json_and_symlinkless_missing_file(self):
        path = self.write("x.json", "not json")
        self.assertEqual(run_main(BL, [str(path)])[0], 2)
        self.assertEqual(run_main(BL, [str(self.tmp / "none.json")])[0], 2)

    def test_summary_counts(self):
        _, out, _ = self.run_bundle(bundle())
        summary = json.loads(out)["summary"]
        self.assertEqual(summary["records"], 2)
        self.assertEqual(summary["by_authority"], {"shipped-artifact": 2})


class VersionDiff(TmpCase):
    def make_tree(self, name: str, files: dict[str, bytes]) -> pathlib.Path:
        root = self.tmp / name
        for rel, data in files.items():
            self.write(f"{name}/{rel}", data)
        return root

    def test_folder_diff_groups(self):
        old = self.make_tree("old", {"a.txt": b"same", "b.txt": b"v1", "gone.txt": b"bye", "moved/x.bin": b"payload"})
        new = self.make_tree("new", {"a.txt": b"same", "b.txt": b"v2", "new.txt": b"hi", "x.bin": b"payload"})
        code, out, _ = run_main(VD, [str(old), str(new), "--json"])
        data = json.loads(out)
        self.assertEqual(code, 1)
        self.assertEqual(data["unchanged_count"], 1)
        self.assertEqual([c["path"] for c in data["changed"]], ["b.txt"])
        self.assertEqual(data["removed"], ["gone.txt", "moved/x.bin"])
        self.assertEqual(data["added"], ["new.txt", "x.bin"])
        self.assertEqual(data["renamed_candidates"][0]["new"], "x.bin")

    def test_identical_exits_zero(self):
        a = self.make_tree("a", {"f": b"1", "d/g": b"2"})
        b = self.make_tree("b", {"f": b"1", "d/g": b"2"})
        self.assertEqual(run_main(VD, [str(a), str(b)])[0], 0)

    def test_zip_versus_zip_with_strip(self):
        for name, payload in (("one.zip", b"v1"), ("two.zip", b"v2")):
            with zipfile.ZipFile(self.tmp / name, "w") as z:
                z.writestr(f"app-{name[:3]}/main.js", payload)
                z.writestr(f"app-{name[:3]}/lib.js", b"shared")
        code, out, _ = run_main(VD, [str(self.tmp / "one.zip"), str(self.tmp / "two.zip"), "--strip", "1", "--json"])
        data = json.loads(out)
        self.assertEqual(code, 1)
        self.assertEqual([c["path"] for c in data["changed"]], ["main.js"])
        self.assertEqual(data["unchanged_count"], 1)

    def test_tar_input_and_ignore(self):
        for name, payload in (("o.tar", b"1"), ("n.tar", b"2")):
            with tarfile.open(self.tmp / name, "w") as t:
                info = tarfile.TarInfo("bundle.js.map")
                info.size = len(payload)
                t.addfile(info, io.BytesIO(payload))
        code, out, _ = run_main(VD, [str(self.tmp / "o.tar"), str(self.tmp / "n.tar"), "--ignore", "*.map", "--json"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["ignored"], {"old": 1, "new": 1})

    def test_no_hash_makes_equal_size_unknown(self):
        a = self.make_tree("a", {"f": b"aa"})
        b = self.make_tree("b", {"f": b"bb"})
        code, out, _ = run_main(VD, [str(a), str(b), "--no-hash", "--json"])
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(out)["unknown_equal_size_unhashed"], ["f"])

    def test_zip_slip_member_is_skipped_not_compared(self):
        with zipfile.ZipFile(self.tmp / "z.zip", "w") as z:
            z.writestr("../evil", b"x")
            z.writestr("ok", b"y")
        other = self.make_tree("o", {"ok": b"y"})
        code, out, _ = run_main(VD, [str(self.tmp / "z.zip"), str(other), "--json"])
        data = json.loads(out)
        self.assertEqual(code, 0)
        self.assertTrue(any("traversal" in s for s in data["old"]["skipped"]))

    def test_symlink_input_refused_and_bad_args(self):
        target = self.make_tree("t", {"f": b"1"})
        link = self.tmp / "link"
        try:
            os.symlink(target, link, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("symlinks cannot be created here")
        self.assertEqual(run_main(VD, [str(link), str(target)])[0], 2)
        self.assertEqual(run_main(VD, [str(target), str(self.tmp / "missing")])[0], 2)
        self.assertEqual(run_main(VD, [str(target), str(target), "--strip", "-1"])[0], 2)


class StringTriage(TmpCase):
    def test_categories_and_redaction(self):
        token = "AKIA" + "ABCDEFGHIJKLMNOP"
        blob = b"\x00\x01".join([
            b"https://user:hunter2pw@api.example.com:8443/v1/items?key=abcdef&b=2",
            b"contact someone.private@mail.example.org now",
            b"C:\\Users\\" + b"RealPerson" + b"\\AppData\\Roaming\\tool\\cfg.ini",
            b"/home/" + b"realperson" + b"/.config/app/settings.json",
            b"HKEY_LOCAL_MACHINE\\SOFTWARE\\Vendor\\Tool\\Key",
            b"{12345678-1234-1234-1234-123456789abc}",
            b"error %s at line %d in file",
            b"192.168.10.20 and cmd.exe /c whoami",
            token.encode(),
        ]) + b"\x00\x01" + "wide.example.net/path".encode("utf-16le") + b"\x00\x00"
        path = self.write("sample.bin", blob)
        code, out, _ = run_main(ST, [str(path), "--json"])
        data = json.loads(out)
        self.assertEqual(code, 1)
        for secret in ("hunter2pw", "abcdef", "someone.private", "RealPerson", "realperson", token):
            self.assertNotIn(secret, out)
        counts = data["counts"]
        for category in ("url", "ipv4", "email", "windows_path", "posix_path", "registry_key", "guid", "format_string", "shell_command", "credential_shape"):
            self.assertGreaterEqual(counts[category], 1, category)
        self.assertIn("https://api.example.com:8443/v1/items?<values-dropped>", [x["value"] for x in data["leads"]["url"]])
        self.assertIn("<local>@mail.example.org", [x["value"] for x in data["leads"]["email"]])
        self.assertTrue(any(x["value"] == "wide.example.net" for x in data["leads"]["hostname"]))
        self.assertTrue(data["untrusted_content"])

    def test_clean_file_exits_zero_and_text_mode(self):
        path = self.write("c.bin", b"\x00\x00plain readable text with https://example.org/a\x00")
        code, out, _ = run_main(ST, [str(path)])
        self.assertEqual(code, 0)
        self.assertIn("url: 1", out)

    def test_control_characters_are_escaped(self):
        path = self.write("e.bin", b"https://example.org/a\x1b[31mred\x00")
        _, out, _ = run_main(ST, [str(path), "--json"])
        self.assertNotIn("\x1b", out)

    def test_limits_and_errors(self):
        path = self.write("big.bin", b"A" * 5000)
        _, out, _ = run_main(ST, [str(path), "--max-bytes", "100", "--json"])
        data = json.loads(out)
        self.assertTrue(data["truncated"])
        self.assertEqual(data["bytes_read"], 100)
        self.assertEqual(run_main(ST, [str(self.tmp / "none")])[0], 2)
        self.assertEqual(run_main(ST, [str(path), "--min-length", "1"])[0], 2)


B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"


def vlq(*values: int) -> str:
    out = ""
    for v in values:
        v = (-v << 1) | 1 if v < 0 else v << 1
        while True:
            digit, v = v & 31, v >> 5
            out += B64[digit | (32 if v else 0)]
            if not v:
                break
    return out


class SourceMap(TmpCase):
    def make(self, **over):
        # generated line 1: col 0 -> a.js 0:0 ; col 10 -> a.js 2:4 name0 ; line 2: col 3 -> lib.js 5:1
        mappings = ",".join([vlq(0, 0, 0, 0), vlq(10, 0, 2, 4, 0)]) + ";" + vlq(3, 1, 3, -3)
        data = {"version": 3, "file": "bundle.js", "sources": ["src/a.js", "../node_modules/lib/index.js"], "names": ["init"], "mappings": mappings}
        data.update(over)
        return self.write("m.map", json.dumps(data))

    def test_summary_without_source_content(self):
        code, out, _ = run_main(SM, [str(self.make()), "--json"])
        data = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual((data["sources"], data["names"], data["segments"], data["generated_lines"]), (2, 1, 3, 2))
        self.assertFalse(data["exposes_original_source_text"])
        self.assertEqual(data["source_kinds"]["dependency"], 1)

    def test_source_content_is_reported_as_exposure(self):
        path = self.make(sourcesContent=["const secret = 1;", "x"])
        _, out, _ = run_main(SM, [str(path), "--json"])
        data = json.loads(out)
        self.assertTrue(data["exposes_original_source_text"])
        self.assertEqual(data["sources_content"]["entries_with_text"], 2)

    def test_lookup_picks_greatest_column_at_or_before(self):
        path = self.make()
        _, out, _ = run_main(SM, [str(path), "--lookup", "1:12", "--json"])
        hit = json.loads(out)["lookup"]
        self.assertEqual((hit["source"], hit["original_line"], hit["original_column"], hit["name"]), ("src/a.js", 3, 4, "init"))
        _, out, _ = run_main(SM, [str(path), "--lookup", "2:3", "--json"])
        hit = json.loads(out)["lookup"]
        self.assertEqual((hit["source"], hit["original_line"], hit["original_column"]), ("../node_modules/lib/index.js", 6, 1))
        _, out, _ = run_main(SM, [str(path), "--lookup", "9:0", "--json"])
        self.assertFalse(json.loads(out)["lookup"]["found"])

    def test_out_of_range_source_and_bad_character(self):
        bad_src = self.write("b.map", json.dumps({"version": 3, "sources": ["a.js"], "names": [], "mappings": vlq(0, 5, 0, 0)}))
        code, out, _ = run_main(SM, [str(bad_src), "--json"])
        self.assertEqual(code, 1)
        self.assertTrue(any("out of range" in p for p in json.loads(out)["problems"]))
        bad_char = self.write("c.map", json.dumps({"version": 3, "sources": ["a.js"], "names": [], "mappings": "AA$A"}))
        self.assertEqual(run_main(SM, [str(bad_char)])[0], 1)

    def test_home_path_redacted_in_listing(self):
        path = self.write("h.map", json.dumps({"version": 3, "sources": ["C:\\Users\\" + "RealPerson" + "\\proj\\a.js"], "names": [], "mappings": ""}))
        code, out, _ = run_main(SM, [str(path), "--list-sources", "5", "--json"])
        self.assertNotIn("RealPerson", out)
        self.assertEqual(json.loads(out)["sources_with_home_path"], 1)

    def test_index_map_and_errors(self):
        inner = {"version": 3, "sources": ["a.js"], "names": [], "mappings": vlq(0, 0, 0, 0)}
        path = self.write("i.map", json.dumps({"version": 3, "sections": [{"offset": {"line": 0, "column": 0}, "map": inner}]}))
        code, out, _ = run_main(SM, [str(path), "--json"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["sections"], 1)
        self.assertEqual(run_main(SM, [str(self.write("n.json", "{}"))])[0], 2)
        self.assertEqual(run_main(SM, [str(path), "--lookup", "x"])[0], 2)

    def test_vlq_known_vectors(self):
        # independent of this file's encoder: values worked out by hand from the published base64 VLQ description
        self.assertEqual(SM.decode_vlq("A"), [0])
        self.assertEqual(SM.decode_vlq("C"), [1])
        self.assertEqual(SM.decode_vlq("D"), [-1])
        self.assertEqual(SM.decode_vlq("gB"), [16])
        self.assertEqual(SM.decode_vlq("hB"), [-16])
        self.assertEqual(SM.decode_vlq("AAgBC"), [0, 0, 16, 1])

    def test_vlq_roundtrip(self):
        for values in ([0], [1, -1, 15, -16, 16, -17, 1000, -100000]):
            self.assertEqual(SM.decode_vlq(vlq(*values)), values)


def pool(strings: list[str]) -> bytes:
    data, offsets = b"", []
    for s in strings:
        offsets.append(len(data))
        data += struct.pack("<H", len(s)) + s.encode("utf-16le") + b"\x00\x00"
    data += b"\x00" * (-len(data) % 4)
    start = 28 + 4 * len(strings)
    size = start + len(data)
    return struct.pack("<HHIIIIII", 1, 28, size, len(strings), 0, 0, start, 0) + b"".join(struct.pack("<I", o) for o in offsets) + data


def start_el(name_idx: int, attrs: list[tuple[int, int, int]]) -> bytes:
    """attrs: (name string index, dtype, data or string index)."""
    body = struct.pack("<IIHHHHHH", 0xFFFFFFFF, name_idx, 20, 20, len(attrs), 0, 0, 0)
    for a_name, dtype, data in attrs:
        raw = data if dtype == 0x03 else 0xFFFFFFFF
        body += struct.pack("<IIIHBBI", 0xFFFFFFFF, a_name, raw, 8, 0, dtype, data)
    return struct.pack("<HHIII", 0x102, 16, 16 + len(body), 1, 0xFFFFFFFF) + body


def end_el(name_idx: int) -> bytes:
    return struct.pack("<HHIIIII", 0x103, 16, 24, 1, 0xFFFFFFFF, 0xFFFFFFFF, name_idx)


def build_manifest() -> bytes:
    s = ["manifest", "package", "versionName", "application", "debuggable", "allowBackup", "activity", "service", "name", "exported",
         "uses-permission", "intent-filter", "action", "uses-sdk", "minSdkVersion", "targetSdkVersion", "permission",
         "com.example.app", "1.2.3", "com.example.Main", "com.example.Svc", "android.permission.INTERNET", "android.intent.action.VIEW",
         "com.example.Safe"]
    i = {name: n for n, name in enumerate(s)}
    body = start_el(i["manifest"], [(i["package"], 0x03, i["com.example.app"]), (i["versionName"], 0x03, i["1.2.3"])])
    body += start_el(i["uses-sdk"], [(i["minSdkVersion"], 0x10, 21), (i["targetSdkVersion"], 0x10, 34)]) + end_el(i["uses-sdk"])
    body += start_el(i["uses-permission"], [(i["name"], 0x03, i["android.permission.INTERNET"])]) + end_el(i["uses-permission"])
    body += start_el(i["application"], [(i["debuggable"], 0x12, 0xFFFFFFFF), (i["allowBackup"], 0x12, 0)])
    body += start_el(i["activity"], [(i["name"], 0x03, i["com.example.Main"]), (i["exported"], 0x12, 0xFFFFFFFF)]) + end_el(i["activity"])
    body += start_el(i["service"], [(i["name"], 0x03, i["com.example.Svc"])])
    body += start_el(i["intent-filter"], []) + start_el(i["action"], [(i["name"], 0x03, i["android.intent.action.VIEW"])]) + end_el(i["action"]) + end_el(i["intent-filter"])
    body += end_el(i["service"])
    body += start_el(i["activity"], [(i["name"], 0x03, i["com.example.Safe"]), (i["exported"], 0x12, 0xFFFFFFFF), (i["permission"], 0x03, i["android.permission.INTERNET"])]) + end_el(i["activity"])
    body += end_el(i["application"]) + end_el(i["manifest"])
    chunks = pool(s) + body
    return struct.pack("<HHI", 3, 8, 8 + len(chunks)) + chunks


def add_signing_block(apk: bytes, pair_ids: list[int]) -> bytes:
    eocd = apk.rfind(b"PK\x05\x06")
    cd_offset = struct.unpack_from("<I", apk, eocd + 16)[0]
    pairs = b"".join(struct.pack("<QI", 4 + 8, pid) + b"\x00" * 8 for pid in pair_ids)
    block_size = len(pairs) + 24
    block = struct.pack("<Q", block_size) + pairs + struct.pack("<Q", block_size) + b"APK Sig Block 42"
    fixed = apk[:eocd + 16] + struct.pack("<I", cd_offset + len(block)) + apk[eocd + 20:]
    return fixed[:cd_offset] + block + fixed[cd_offset:]


class ApkSummary(TmpCase):
    def make_apk(self, manifest: bytes, sig_ids=None, extra=None) -> pathlib.Path:
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            z.writestr("AndroidManifest.xml", manifest)
            z.writestr("classes.dex", b"dex\n")
            z.writestr("classes2.dex", b"dex\n")
            z.writestr("lib/arm64-v8a/libflutter.so", b"x")
            z.writestr("lib/x86_64/libflutter.so", b"x")
            z.writestr("META-INF/CERT.RSA", b"x")
            z.writestr("resources.arsc", b"x")
            for name, data in (extra or {}).items():
                z.writestr(name, data)
        raw = buf.getvalue()
        if sig_ids:
            raw = add_signing_block(raw, sig_ids)
        return self.write("app.apk", raw)

    def test_binary_manifest_decoded(self):
        path = self.make_apk(build_manifest(), sig_ids=[0x7109871A, 0xF05368C0, 0x12345678])
        code, out, _ = run_main(AM, [str(path), "--json"])
        data = json.loads(out)
        m = data["manifest"]
        self.assertEqual(code, 1)
        self.assertEqual((m["package"], m["version_name"], m["min_sdk"], m["target_sdk"]), ("com.example.app", "1.2.3", "21", "34"))
        self.assertEqual(m["permissions"], ["android.permission.INTERNET"])
        self.assertEqual(m["application"]["debuggable"], "true")
        names = {c["name"]: c for c in m["components"]}
        self.assertEqual(names["com.example.Main"]["exported"], "true")
        self.assertEqual(names["com.example.Svc"]["intent_filters"], 1)
        self.assertEqual(names["com.example.Svc"]["actions"], ["android.intent.action.VIEW"])
        notable = " | ".join(data["notable"])
        self.assertIn("debuggable", notable)
        self.assertIn("exported activity without a permission: com.example.Main", notable)
        self.assertIn("no explicit exported: com.example.Svc", notable)
        self.assertNotIn("com.example.Safe", notable)
        facts = data["package_facts"]
        self.assertEqual(facts["dex_files"], ["classes.dex", "classes2.dex"])
        self.assertEqual(facts["native_abis"], ["arm64-v8a", "x86_64"])
        self.assertIn("flutter", facts["framework_markers"])
        self.assertEqual(facts["signing_block"], {"present": True, "ids": ["v2", "v3", "0x12345678"]})
        self.assertTrue(data["untrusted_content"])

    def test_unsigned_block_absent(self):
        _, out, _ = run_main(AM, [str(self.make_apk(build_manifest())), "--json"])
        self.assertFalse(json.loads(out)["package_facts"]["signing_block"]["present"])

    def test_plain_text_manifest_accepted(self):
        xml = b'<?xml version="1.0"?><manifest package="p.q"><application android_debuggable="x"/></manifest>'
        code, out, _ = run_main(AM, [str(self.make_apk(xml)), "--json"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["manifest"]["package"], "p.q")

    def test_errors(self):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            z.writestr("other", b"x")
        self.assertEqual(run_main(AM, [str(self.write("n.apk", buf.getvalue()))])[0], 2)
        self.assertEqual(run_main(AM, [str(self.write("t.apk", b"not a zip"))])[0], 2)
        broken = build_manifest()[:200]
        self.assertEqual(run_main(AM, [str(self.make_apk(broken))])[0], 2)
        self.assertEqual(run_main(AM, [str(self.tmp / "none.apk")])[0], 2)


def macho_slice(cpu=0x0100000C, filetype=2, flags=0x200085, cryptid=None, wx=False, signature=True, big=False) -> bytes:
    e = ">" if big else "<"
    cmds = b""
    n = 0

    def seg(name: bytes, prot: int, sect: bytes) -> bytes:
        sec = sect.ljust(16, b"\x00") + name.ljust(16, b"\x00") + struct.pack(e + "QQIIIIIIII", 0x1000, 16, 0, 4, 0, 0, 0, 0, 0, 0)
        body = name.ljust(16, b"\x00") + struct.pack(e + "QQQQiiII", 0, 0x4000, 0, 0x4000, prot, prot, 1, 0) + sec
        return struct.pack(e + "II", 0x19, 8 + len(body)) + body

    cmds += seg(b"__TEXT", 7 if wx else 5, b"__text"); n += 1
    cmds += seg(b"__DATA", 3, b"__data"); n += 1
    dy = b"@rpath/libfoo.dylib\x00"
    dy = dy.ljust(-(-(24 + len(dy)) // 8) * 8 - 24, b"\x00")
    cmds += struct.pack(e + "IIIIII", 0xC, 24 + len(dy), 24, 2, 0x10000, 0x10000) + dy; n += 1
    weak = b"/usr/lib/libweak.dylib\x00"
    weak = weak.ljust(-(-(24 + len(weak)) // 8) * 8 - 24, b"\x00")
    cmds += struct.pack(e + "IIIIII", 0x80000018, 24 + len(weak), 24, 2, 0x10000, 0x10000) + weak; n += 1
    rp = b"@executable_path/Frameworks\x00"
    rp = rp.ljust(-(-(12 + len(rp)) // 8) * 8 - 12, b"\x00")
    cmds += struct.pack(e + "III", 0x8000001C, 12 + len(rp), 12) + rp; n += 1
    cmds += struct.pack(e + "II", 0x1B, 24) + bytes(range(16)); n += 1
    cmds += struct.pack(e + "IIIIIIII", 0x32, 32, 2, (15 << 16) | (4 << 8), (17 << 16) | (5 << 8), 0, 0, 0)[:32]; n += 1
    if cryptid is not None:
        cmds += struct.pack(e + "IIIIII", 0x2C, 24, 0x4000, 0x8000, cryptid, 0); n += 1
    if signature:
        cmds += struct.pack(e + "IIII", 0x1D, 16, 0x9000, 0x100); n += 1
    header = struct.pack(e + "IiiIIIII", 0xFEEDFACF if not big else 0xFEEDFACF, cpu, 0, filetype, n, len(cmds), flags, 0)
    if big:
        header = struct.pack(">I", 0xFEEDFACF) + header[4:]
    else:
        header = struct.pack("<I", 0xFEEDFACF) + header[4:]
    return header + cmds


class MachoSummary(TmpCase):
    def test_thin_arm64(self):
        path = self.write("a.out", macho_slice())
        code, out, _ = run_main(MH, [str(path), "--json"])
        data = json.loads(out)
        s = data["slices"][0]
        self.assertEqual(code, 0, s["notable"])
        self.assertEqual((data["container"], s["cpu"], s["file_type"], s["bits"]), ("thin", "arm64", "execute", 64))
        self.assertIn("pie", s["flags"])
        self.assertEqual((s["platform"], s["min_os"], s["sdk"]), ("ios", "15.4.0", "17.5.0"))
        self.assertEqual(s["uuid"], "00010203-0405-0607-0809-0a0b0c0d0e0f")
        self.assertEqual([x["kind"] for x in s["libraries"]], ["normal", "weak"])
        self.assertEqual(s["rpaths"], ["@executable_path/Frameworks"])
        self.assertEqual([g["name"] for g in s["segments"]], ["__TEXT", "__DATA"])
        self.assertEqual(s["segments"][0]["sections"], ["__text"])
        self.assertEqual(s["segments"][0]["initprot"], "r-x")
        self.assertTrue(s["has_code_signature"])

    def test_notable_flags(self):
        path = self.write("bad", macho_slice(flags=0x20085, cryptid=1, wx=True, signature=False))
        code, out, _ = run_main(MH, [str(path), "--json"])
        notable = " | ".join(json.loads(out)["slices"][0]["notable"])
        self.assertEqual(code, 1)
        for text in ("encrypted slice", "writable and executable", "without the PIE flag", "stack execution", "no code-signature"):
            self.assertIn(text, notable)

    def test_universal_two_slices(self):
        a, b = macho_slice(), macho_slice(cpu=0x01000007)
        off_a = 0x1000
        off_b = off_a + (-(-len(a) // 0x1000)) * 0x1000
        table = struct.pack(">II", 0xCAFEBABE, 2)
        table += struct.pack(">iiIII", 0x0100000C, 0, off_a, len(a), 12) + struct.pack(">iiIII", 0x01000007, 3, off_b, len(b), 12)
        data = table.ljust(off_a, b"\x00") + a.ljust(off_b - off_a, b"\x00") + b
        code, out, _ = run_main(MH, [str(self.write("fat", data)), "--json"])
        result = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual((result["container"], [s["cpu"] for s in result["slices"]]), ("universal", ["arm64", "x86_64"]))

    def test_big_endian_32bit_style_magic_is_recognized(self):
        header = struct.pack(">IiiIIII", 0xFEEDFACE, 18, 0, 2, 0, 0, 0)
        code, out, _ = run_main(MH, [str(self.write("ppc", header)), "--json"])
        s = json.loads(out)["slices"][0]
        self.assertEqual((s["bits"], s["byte_order"], s["cpu"]), (32, "big", "ppc"))

    def test_errors(self):
        self.assertEqual(run_main(MH, [str(self.write("t", b"MZ" + b"\x00" * 100))])[0], 2)
        self.assertEqual(run_main(MH, [str(self.write("java", struct.pack(">II", 0xCAFEBABE, 52) + b"\x00" * 40))])[0], 2)
        self.assertEqual(run_main(MH, [str(self.write("s", b"\xcf\xfa"))])[0], 2)
        cut = macho_slice()[:60]
        code, out, _ = run_main(MH, [str(self.write("cut", cut)), "--json"])
        self.assertEqual(code, 1)
        self.assertEqual(run_main(MH, [str(self.tmp / "nope")])[0], 2)


GOOD_LEDGER = """# Ledger

| ID | Claim | Basis | Owner | Type | Cases | Verifier | Status | Needed |
|---|---|---|---|---|---|---|---|---|
| OB-1 | Pan follows position | observed:ev1 | audio.pan | n/a | 5/5 | diffcheck covers OB-1 with original replay | closed | - |
| OB-2 | Header parse | documented:spec | io.header | HeaderV2 | 3/3 | cases suite OB-2 | closed | - |
| OB-3 | Retry timing | static:ev9 | net.retry | n/a | 0/4 | - | open | measure one run in a disposable machine |
| OB-4 | Telemetry | observed:ev3 | - | - | - | - | excluded | out of scope: not user visible |
"""


class ObligationLint(TmpCase):
    def lint(self, text, *extra):
        path = self.write("l.md", text)
        code, out, _ = run_main(OL, [str(path), "--json", *extra])
        data = json.loads(out)
        return code, data, {f["rule"] for f in data["findings"]}

    def test_good_ledger_is_clean_but_incomplete(self):
        code, data, rules = self.lint(GOOD_LEDGER)
        self.assertEqual((code, rules), (0, set()))
        self.assertFalse(data["summary"]["complete"])
        self.assertEqual(data["summary"]["by_status"]["closed"], 2)

    def test_complete_when_everything_closed_or_excluded(self):
        text = "\n".join(l for l in GOOD_LEDGER.splitlines() if "OB-3" not in l)
        _, data, _ = self.lint(text)
        self.assertTrue(data["summary"]["complete"])

    def test_closed_rules(self):
        text = """| ID | Claim | Basis | Owner | Type | Cases | Verifier | Status | Needed |
|---|---|---|---|---|---|---|---|---|
| A1 | c | observed:e | mod.a, mod.b | n/a | 5/5 | check A1 | closed | - |
| A2 | c | observed:e | mod.a | n/a | 3/5 | check A2 | closed | - |
| A3 | c | observed:e | mod.a | n/a | 5/5 | generic check | closed | - |
| A4 | c | observed:e | - | n/a | 5/5 | check A4 | closed | - |
| A5 | c | observed:e | mod.a | - | 5/5 | check A5 | closed | - |
| A6 | c | observed:e | mod.a | n/a | - | check A6 | closed | - |
| A7 | c | observed:e | mod.a | n/a | 5/5 | - | closed | - |
"""
        code, data, rules = self.lint(text)
        self.assertEqual(code, 1)
        self.assertEqual({"O003", "O004", "O005", "O006"}, rules)
        self.assertEqual(sum(1 for f in data["findings"] if f["rule"] == "O006"), 2)
        self.assertFalse(data["summary"]["complete"])

    def test_status_duplicates_needed_and_exclusion(self):
        text = """| ID | Claim | Basis | Owner | Type | Cases | Verifier | Status | Needed |
|---|---|---|---|---|---|---|---|---|
| B1 | c | observed:e | m | n/a | n/a | B1 | maybe | - |
| B2 | c | observed:e | m | n/a | n/a | B2 | open | - |
| B2 | c | observed:e | m | n/a | n/a | B2 | unknown | find out |
| B3 | c | observed:e | m | n/a | n/a | B3 | excluded | - |
"""
        code, _, rules = self.lint(text)
        self.assertEqual(code, 1)
        self.assertTrue({"O001", "O002", "O008", "O009"} <= rules)

    def test_static_basis_warns_and_strict_fails(self):
        text = """| ID | Claim | Basis | Owner | Type | Cases | Verifier | Status | Needed |
|---|---|---|---|---|---|---|---|---|
| S1 | c | static:graph | m | n/a | 2/2 | unit test S1 | closed | - |
"""
        code, _, rules = self.lint(text)
        self.assertEqual((code, rules), (0, {"O007"}))
        self.assertEqual(self.lint(text, "--strict")[0], 1)

    def test_empty_and_missing_table(self):
        empty = "| ID | Claim | Basis | Owner | Type | Cases | Verifier | Status | Needed |\n|---|---|---|---|---|---|---|---|---|\n"
        code, data, rules = self.lint(empty)
        self.assertEqual((code, rules, data["summary"]["complete"]), (1, {"O000"}, False))
        self.assertEqual(self.lint("no table here")[0], 1)
        self.assertEqual(run_main(OL, [str(self.tmp / "none.md")])[0], 2)

    def test_placeholder_warning(self):
        text = GOOD_LEDGER.replace("audio.pan", "<owner>")
        self.assertIn("O010", self.lint(text)[2])


class SafetyProperties(TmpCase):
    def test_helpers_do_not_write_or_leave_files(self):
        before = set(os.listdir(self.tmp))
        path = self.write("sample.bin", b"hello https://example.org/x world")
        run_main(ST, [str(path)])
        run_main(MH, [str(path)])
        after = set(os.listdir(self.tmp))
        self.assertEqual(after - before, {"sample.bin"})

    def test_sources_never_launch_processes(self):
        for name in ("rea_evidence_bundle_lint", "rea_version_diff_inventory", "rea_string_triage", "rea_sourcemap_inspect",
                     "rea_apk_manifest_summary", "rea_macho_header_summary", "rea_obligation_ledger_lint"):
            text = (SCRIPTS / f"{name}.py").read_text(encoding="utf-8")
            for banned in ("subprocess", "os.system", "os.popen", "ctypes", "socket", "urllib.request", "extractall", "eval(", "exec("):
                self.assertNotIn(banned, text, f"{name} mentions {banned}")


if __name__ == "__main__":
    unittest.main(verbosity=1)
