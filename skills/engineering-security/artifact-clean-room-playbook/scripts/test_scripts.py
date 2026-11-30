#!/usr/bin/env python3
"""Tests for the six scripts of this skill. Standard library only; fixtures are built in a temporary folder.

    python -B -I scripts/test_scripts.py            # from the skill folder
    python -B -m unittest discover -s scripts -p "test_*.py"

Nothing here runs or opens a real artifact. Token-shaped strings are assembled at run time so this file itself holds no
credential-shaped literal.
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import pathlib
import struct
import subprocess
import sys
import tarfile
import tempfile
import unittest
import zipfile

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


AI = load("archive_inventory")
FP = load("artifact_fingerprint")
LL = load("ledger_lint")
PC = load("provenance_check")
SP = load("secret_path_scan")
EX = load("exposure_checks")


def run_main(module, argv: list[str]) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = module.main(argv)
    return code, out.getvalue()


def make_asar(path: pathlib.Path, files: dict[str, bytes], bad_offset: bool = False) -> None:
    tree: dict = {"files": {}}
    body, offset = b"", 0
    for name, data in files.items():
        node = {"size": len(data), "offset": str(offset + (10**6 if bad_offset else 0))}
        tree["files"][name] = node
        body += data
        offset += len(data)
    raw = json.dumps(tree).encode()
    padded = raw + b"\x00" * (-len(raw) % 4)
    inner = 4 + len(padded)
    path.write_bytes(struct.pack("<IIII", 4, inner + 4, inner, len(raw)) + padded + body)


def make_pe(pdb_path: bytes | None, clr: bool = False) -> bytes:
    buf = bytearray(0x800)
    buf[0:2] = b"MZ"
    struct.pack_into("<I", buf, 60, 0x80)
    buf[0x80:0x84] = b"PE\x00\x00"
    struct.pack_into("<HHIIIHH", buf, 0x84, 0x8664, 1, 0, 0, 0, 240, 0x22)
    opt = 0x80 + 24
    struct.pack_into("<H", buf, opt, 0x20B)
    if pdb_path is not None:
        struct.pack_into("<II", buf, opt + 112 + 8 * 6, 0x1000, 28)
    if clr:
        struct.pack_into("<II", buf, opt + 112 + 8 * 14, 0x2000, 72)
    section = opt + 240
    buf[section : section + 8] = b".rdata\x00\x00"
    struct.pack_into("<IIII", buf, section + 8, 0x1000, 0x1000, 0x400, 0x400)
    if pdb_path is not None:
        blob = b"RSDS" + b"\x01" * 16 + struct.pack("<I", 1) + pdb_path + b"\x00"
        struct.pack_into("<IIHHIIII", buf, 0x400, 0, 0, 0, 0, 2, len(blob), 0x1020, 0x420)
        buf[0x420 : 0x420 + len(blob)] = blob
    return bytes(buf)


class ArchiveInventoryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_clean_zip_is_listed_without_flags(self):
        path = self.dir / "ok.zip"
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("a/b.txt", "hello")
        code, out = run_main(AI, [str(path)])
        self.assertEqual(code, 0)
        self.assertIn("a/b.txt", out)
        self.assertFalse(list(self.dir.glob("a")), "nothing may be extracted")

    def test_zip_slip_absolute_and_symlink_are_flagged(self):
        path = self.dir / "bad.zip"
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("../evil.txt", "x")
            z.writestr("/abs.txt", "x")
            z.writestr("C:\\drive.txt", "x")
            link = zipfile.ZipInfo("link")
            link.external_attr = 0o120777 << 16
            z.writestr(link, "target")
        inventory = AI.list_archive(path)
        flags = {e.name: e.flags for e in inventory.entries}
        self.assertIn("traversal", flags["../evil.txt"])
        self.assertIn("absolute", flags["/abs.txt"])
        self.assertIn("absolute", flags["C:/drive.txt"])
        self.assertIn("symlink", flags["link"])
        self.assertEqual(run_main(AI, [str(path)])[0], 1)

    def test_size_bomb_and_duplicates(self):
        path = self.dir / "bomb.zip"
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("zeros.bin", b"\x00" * (8 * 1024 * 1024))
        self.assertIn("ratio", AI.list_archive(path).entries[0].flags)
        small = AI.list_archive(path, AI.Limits(max_entry=1024))
        self.assertIn("oversize", small.entries[0].flags)
        dup = self.dir / "dup.zip"
        with zipfile.ZipFile(dup, "w") as z, self.assertWarns(UserWarning):
            z.writestr("same.txt", "1")
            z.writestr("same.txt", "2")
        self.assertIn("duplicate_name", AI.list_archive(dup).flags)

    def test_entry_limit_truncates_and_says_so(self):
        path = self.dir / "many.zip"
        with zipfile.ZipFile(path, "w") as z:
            for i in range(20):
                z.writestr(f"f{i}.txt", "x")
        inventory = AI.list_archive(path, AI.Limits(max_entries=5))
        self.assertEqual(len(inventory.entries), 5)
        self.assertTrue(inventory.truncated)
        self.assertIn("too_many_entries", inventory.flags)

    def test_tar_links_devices_and_escape(self):
        path = self.dir / "t.tar"
        with tarfile.open(path, "w") as t:
            info = tarfile.TarInfo("ok.txt")
            info.size = 2
            t.addfile(info, io.BytesIO(b"hi"))
            sym = tarfile.TarInfo("s")
            sym.type, sym.linkname = tarfile.SYMTYPE, "../../etc/passwd"
            t.addfile(sym)
            hard = tarfile.TarInfo("h")
            hard.type, hard.linkname = tarfile.LNKTYPE, "ok.txt"
            t.addfile(hard)
        by_name = {e.name: e for e in AI.list_archive(path).entries}
        self.assertIn("link_escape", by_name["s"].flags)
        self.assertIn("symlink", by_name["s"].flags)
        self.assertIn("hardlink", by_name["h"].flags)
        self.assertEqual(by_name["ok.txt"].flags, [])
        self.assertEqual(AI.read_member(path, "ok.txt", 10), b"hi")

    def test_asar_listing_range_check_and_read(self):
        good = self.dir / "a.asar"
        make_asar(good, {"main.js": b"console.log(1)", "x.txt": b"abc"})
        inventory = AI.list_archive(good)
        self.assertEqual(inventory.kind, "asar")
        self.assertEqual({e.name for e in inventory.entries}, {"main.js", "x.txt"})
        self.assertEqual(AI.read_member(good, "x.txt", 100), b"abc")
        bad = self.dir / "b.asar"
        make_asar(bad, {"main.js": b"x"}, bad_offset=True)
        self.assertIn("out_of_range", AI.list_archive(bad).entries[0].flags)

    def test_hash_option_hashes_in_memory(self):
        path = self.dir / "h.zip"
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("a.txt", "abc")
        code, out = run_main(AI, [str(path), "--hash", "--json"])
        self.assertEqual(code, 0)
        digest = json.loads(out)["members"][0]["sha256"]
        self.assertEqual(digest, "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")

    def test_refuses_symlink_directory_and_non_archive(self):
        plain = self.dir / "plain.txt"
        plain.write_text("not an archive")
        self.assertEqual(run_main(AI, [str(plain)])[0], 2)
        self.assertEqual(run_main(AI, [str(self.dir)])[0], 2)
        link = self.dir / "link.zip"
        try:
            os.symlink(plain, link)
        except (OSError, NotImplementedError):
            self.skipTest("symlinks not available")
        self.assertEqual(run_main(AI, [str(link)])[0], 2)

    def test_hostile_names_are_escaped_in_text_output(self):
        path = self.dir / "esc.zip"
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("a\x1b[31mred.txt", "x")
        _, out = run_main(AI, [str(path)])
        self.assertNotIn("\x1b", out)
        self.assertIn("\\x1b", out)


class FingerprintTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def fp(self, name: str, data: bytes) -> dict:
        path = self.dir / name
        path.write_bytes(data)
        return FP.fingerprint(path)

    def test_hashes_and_identity(self):
        result = self.fp("a.bin", b"abc")
        self.assertEqual(result["sha256"], "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
        self.assertEqual(result["md5"], "900150983cd24fb0d6963f7d28e17f72")
        self.assertIn("sha256 ba7816bf", result["target_identity"])
        self.assertNotIn("path", result)

    def test_magic_bytes_beat_extension(self):
        elf = b"\x7fELF\x02\x01\x01" + b"\x00" * 9 + struct.pack("<HH", 2, 0x3E) + b"\x00" * 64
        result = self.fp("notes.txt", elf)
        self.assertEqual(result["format"], "elf")
        self.assertEqual(result["detail"], {"class": 64, "endian": "little", "machine": "x86-64"})

    def test_pe_and_dotnet_flag(self):
        plain = self.fp("a.dll", make_pe(None))
        self.assertEqual(plain["format"], "pe")
        self.assertEqual(plain["detail"]["machine"], "x86-64")
        self.assertFalse(plain["detail"]["dotnet_clr_header"])
        self.assertTrue(self.fp("b.dll", make_pe(None, clr=True))["detail"]["dotnet_clr_header"])

    def test_java_class_versus_fat_macho(self):
        self.assertEqual(self.fp("A.class", b"\xca\xfe\xba\xbe\x00\x00\x00\x3d" + b"\x00" * 32)["format"], "java-class")
        self.assertEqual(self.fp("fat", b"\xca\xfe\xba\xbe\x00\x00\x00\x02" + b"\x00" * 32)["format"], "macho-fat")

    def test_zip_refinement_and_archive_listing(self):
        path = self.dir / "app.bin"
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("AndroidManifest.xml", "x")
            z.writestr("classes.dex", "x")
            z.writestr("../evil", "x")
        result = FP.fingerprint(path)
        self.assertEqual(result["format"], "apk")
        self.assertEqual(result["archive"]["entries"], 3)
        self.assertEqual(result["archive"]["flagged_members"], ["../evil"])
        self.assertEqual(run_main(FP, [str(path)])[0], 1)

    def test_asar_detected(self):
        path = self.dir / "x.dat"
        make_asar(path, {"a.js": b"1"})
        self.assertEqual(FP.fingerprint(path)["format"], "asar")

    def test_entropy_separates_zeros_from_random_and_notes_it(self):
        zeros = self.fp("z.bin", b"\x00" * 200_000)
        self.assertEqual(zeros["entropy"]["overall"], 0.0)
        noise = self.fp("r.bin", os.urandom(300_000))
        self.assertGreater(noise["entropy"]["overall"], 7.9)
        self.assertGreaterEqual(noise["entropy"]["high_entropy_fraction"], 0.5)
        self.assertTrue(any("packed" in n for n in noise["notes"]))

    def test_max_bytes_marks_hash_incomplete(self):
        path = self.dir / "big.bin"
        path.write_bytes(b"a" * 200_000)
        result = FP.fingerprint(path, max_bytes=1000)
        self.assertFalse(result["hash_complete"])
        self.assertTrue(any("first 1000" in n for n in result["notes"]))

    def test_refuses_directory_and_symlink_and_hides_path_by_default(self):
        self.assertEqual(run_main(FP, [str(self.dir)])[0], 2)
        target = self.dir / "t.bin"
        target.write_bytes(b"x")
        code, out = run_main(FP, [str(target), "--json"])
        self.assertEqual(code, 0)
        self.assertNotIn(self.tmp.name, out)
        self.assertIn(self.tmp.name.replace("\\", "\\\\"), run_main(FP, [str(target), "--json", "--show-path"])[1])
        link = self.dir / "l.bin"
        try:
            os.symlink(target, link)
        except (OSError, NotImplementedError):
            return
        self.assertEqual(run_main(FP, [str(link)])[0], 2)


class LedgerLintTests(unittest.TestCase):
    HEAD = (
        "| ID | Claim | Class | Evidence | Tool and version | Coverage and limits | Confidence |\n"
        "|---|---|---|---|---|---|---|\n"
    )
    QHEAD = "\n| Q | Question | Status | Rows | Needed to resolve |\n|---|---|---|---|---|\n"

    def lint(self, rows: str, questions: str = "") -> dict[str, list[str]]:
        text = self.HEAD + rows + (self.QHEAD + questions if questions else "")
        found: dict[str, list[str]] = {}
        for p in LL.lint(text):
            found.setdefault(p["rule"], []).append(p["id"])
        return found

    GOOD = (
        "| F1 | Imports the HTTP client | Observation | strings offset 0x40 | strings 2.41 | scope: whole file | High |\n"
        "| F2 | Probably phones home | Inference | basis: F1 | - | scope: static only | Medium |\n"
        "| F3 | Server URL at runtime | Gap | - | - | resolve: run in lab with network policy | Unknown |\n"
    )

    def test_clean_ledger_passes(self):
        self.assertEqual(self.lint(self.GOOD, "| Q1 | Does it call out? | partial | F1,F2,F3 | lab run |\n"), {})

    def test_class_and_evidence_rules(self):
        found = self.lint(
            "| F1 | a | Fact | x | t 1 | scope: s | High |\n"
            "| F2 | b | Observation | - | t 1 | scope: s | High |\n"
            "| F3 | c | Observation | basis: F2 | t 1 | scope: s | High |\n"
            "| F4 | d | Observation | path:12 | - | scope: s | High |\n"
        )
        self.assertEqual(found["L001"], ["F1"])
        self.assertEqual(found["L002"], ["F2", "F3"])
        self.assertEqual(found["L007"], ["F4"])

    def test_inference_needs_basis_on_an_observation(self):
        found = self.lint(
            "| F1 | a | Observation | p:1 | t 1 | scope: s | High |\n"
            "| F2 | b | Inference | no basis here | - | scope: s | Low |\n"
            "| F3 | c | Inference | basis: F9 | - | scope: s | Low |\n"
            "| F4 | d | Inference | basis: F5 | - | scope: s | Low |\n"
            "| F5 | e | Inference | basis: F4 | - | scope: s | Low |\n"
        )
        self.assertEqual(found["L003"], ["F2", "F3"])
        self.assertEqual(found["L004"], ["F4", "F5"])

    def test_gap_needs_resolution_and_absence_needs_scope(self):
        found = self.lint(
            "| F1 | unknown key | Gap | - | - | limits only | Unknown |\n"
            "| F2 | No telemetry calls were found | Observation | p:1 | t 1 | whole file | High |\n"
            "| F3 | The binary does not call exec | Observation | p:2 | t 1 | searched: imports table | High |\n"
        )
        self.assertEqual(found["L005"], ["F1"])
        self.assertEqual(found["L006"], ["F2"])

    def test_duplicate_id_and_placeholder(self):
        found = self.lint(
            "| F1 | a | Observation | p:1 | t 1 | scope: s | High |\n"
            "| F1 | <claim> | Observation | p:2 | t 1 | scope: s | High |\n"
        )
        self.assertEqual(found["L008"], ["F1"])
        self.assertIn("L011", found)

    def test_questions_cannot_be_answered_by_gaps_or_leave_needs_blank(self):
        found = self.lint(
            self.GOOD,
            "| Q1 | a | answered | F3 | - |\n"
            "| Q2 | b | answered | F2 | - |\n"
            "| Q3 | c | unresolved | F3 | |\n"
            "| Q4 | d | answered | F77 | - |\n",
        )
        self.assertEqual(found["L009"], ["Q1", "Q2", "Q4"])
        self.assertEqual(found["L010"], ["Q3"])
        self.assertEqual(found["L012"], ["Q4"])

    def test_cli_exit_codes_and_strict(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        good = pathlib.Path(tmp.name, "good.md")
        good.write_text(self.HEAD + self.GOOD, encoding="utf-8")
        self.assertEqual(run_main(LL, [str(good)])[0], 0)
        warn = pathlib.Path(tmp.name, "warn.md")
        warn.write_text(self.HEAD + "| F1 | <claim> | Observation | p:1 | t 1 | scope: s | High |\n", encoding="utf-8")
        self.assertEqual(run_main(LL, [str(warn)])[0], 0)
        self.assertEqual(run_main(LL, [str(warn), "--strict"])[0], 1)
        code, out = run_main(LL, [str(warn), "--json"])
        self.assertEqual(json.loads(out)["warnings"], 1)
        self.assertEqual(run_main(LL, [str(pathlib.Path(tmp.name, "missing.md"))])[0], 2)
        empty = pathlib.Path(tmp.name, "empty.md")
        empty.write_text("no tables here\n", encoding="utf-8")
        self.assertEqual(run_main(LL, [str(empty)])[0], 1)


class ProvenanceCheckTests(unittest.TestCase):
    HEAD = "| Name | Group | Value | Unit | Provenance | Class | Note |\n|---|---|---|---|---|---|---|\n"
    LEDGER = (
        "| ID | Claim | Class | Evidence | Tool and version | Coverage and limits | Confidence |\n|---|---|---|---|---|---|---|\n"
        "| F1 | a | Observation | p:1 | t 1 | scope: s | High |\n"
        "| F2 | b | Inference | basis: F1 | - | scope: s | Low |\n"
    )

    def rules(self, rows: str, ledger: bool = True, extra: str = "") -> list[str]:
        return [p["rule"] for p in PC.check(self.HEAD + rows + extra, PC.ledger_classes(self.LEDGER) if ledger else None)]

    def test_all_good_provenance_kinds(self):
        rows = (
            "| speed | move | 4 | px/s | observed:F1 | Observation | |\n"
            "| gravity | move | 9.8 | m/s2 | estimated | Inference | |\n"
            "| tick | loop | 60 | Hz | documented:vendor manual p3 | Observation | |\n"
            "| jump | move | ? | | unknown | Gap | |\n"
        )
        self.assertEqual(self.rules(rows), [])

    def test_missing_and_malformed_provenance(self):
        rows = (
            "| a | g | 1 | | | Observation | |\n"
            "| b | g | 2 | | looked at it | Observation | |\n"
            "| c | g | 3 | | unknown | Gap | |\n"
        )
        self.assertEqual(self.rules(rows), ["PV001", "PV002", "PV007"])

    def test_class_must_match_provenance(self):
        rows = (
            "| a | g | 1 | | observed:F1 | Inference | |\n"
            "| b | g | 2 | | estimated | Observation | |\n"
        )
        self.assertEqual(self.rules(rows), ["PV003", "PV004"])

    def test_ledger_ids_resolved_and_inference_cannot_be_promoted(self):
        rows = (
            "| a | g | 1 | | observed:F9 | Observation | |\n"
            "| b | g | 2 | | measured:F2 | Observation | |\n"
        )
        self.assertEqual(self.rules(rows), ["PV005", "PV006"])
        self.assertEqual(self.rules(rows, ledger=False), [])

    def test_duplicates_and_missing_table(self):
        rows = "| a | g | 1 | | estimated | Inference | |\n| a | g | 2 | | estimated | Inference | |\n"
        self.assertEqual(self.rules(rows), ["PV010"])
        self.assertEqual([p["rule"] for p in PC.check("# nothing\n", None)], ["PV011"])

    def test_pasted_analysis_output_is_warned(self):
        rows = "| a | g | 1 | | estimated | Inference | FUN_00401a20 loop |\n"
        code_block = "\n```\n" + "\n".join(f"line {i}" for i in range(20)) + "\n```\n"
        found = {p["rule"]: p["severity"] for p in PC.check(self.HEAD + rows + code_block, None)}
        self.assertEqual(found, {"PV008": "warning", "PV009": "warning"})

    def test_cli(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        spec = pathlib.Path(tmp.name, "spec.md")
        led = pathlib.Path(tmp.name, "led.md")
        led.write_text(self.LEDGER, encoding="utf-8")
        spec.write_text(self.HEAD + "| a | g | 1 | | observed:F1 | Observation | |\n", encoding="utf-8")
        self.assertEqual(run_main(PC, [str(spec), "--ledger", str(led)])[0], 0)
        spec.write_text(self.HEAD + "| a | g | 1 | | | Observation | |\n", encoding="utf-8")
        self.assertEqual(run_main(PC, [str(spec)])[0], 1)
        self.assertEqual(run_main(PC, [str(pathlib.Path(tmp.name, "nope.md"))])[0], 2)


class SecretPathScanTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)
        self.aws = "AK" + "IA" + "ABCDEFGHIJKLMNOP"
        self.gh = "gh" + "p_" + "a1B2" * 9
        self.winhome = "C:\\Users\\" + "mariana" + "\\Desktop\\build"
        self.nixhome = "/home/" + "joaquim" + "/src/app"

    def tearDown(self):
        self.tmp.cleanup()

    def test_detects_tokens_and_home_paths_without_echoing_them(self):
        (self.dir / "report.md").write_text(
            f"key {self.aws}\nline2 {self.gh}\npath {self.winhome}\nalso {self.nixhome}\n", encoding="utf-8"
        )
        code, out = run_main(SP, [str(self.dir)])
        self.assertEqual(code, 1)
        for secret in (self.aws, self.gh, "mariana", "joaquim"):
            self.assertNotIn(secret, out)
        for rule in ("TOKEN-AWS-ACCESS-KEY-ID", "TOKEN-GITHUB", "PATH-HOME-WINDOWS", "PATH-HOME-POSIX"):
            self.assertIn(rule, out)
        self.assertIn("report.md:1", out)
        code, out = run_main(SP, [str(self.dir), "--json"])
        self.assertNotIn("mariana", out)
        self.assertEqual({f["line"] for f in json.loads(out)["findings"]}, {1, 2, 3, 4})

    def test_placeholders_and_clean_files_pass(self):
        (self.dir / "ok.md").write_text("see C:\\Users\\<user>\\x and /home/user/x and /Users/you/x\n", encoding="utf-8")
        self.assertEqual(run_main(SP, [str(self.dir)])[0], 0)

    def test_private_key_block_and_fail_on_threshold(self):
        (self.dir / "k.txt").write_text("-----BEGIN " + "RSA PRIVATE KEY-----\n", encoding="utf-8")
        self.assertEqual(run_main(SP, [str(self.dir), "--fail-on", "high"])[0], 1)
        (self.dir / "k.txt").write_text(f"see {self.nixhome}\n", encoding="utf-8")
        self.assertEqual(run_main(SP, [str(self.dir), "--fail-on", "high"])[0], 0)
        self.assertEqual(run_main(SP, [str(self.dir), "--fail-on", "medium"])[0], 1)

    def test_large_files_skipped_git_dir_ignored_and_binary_read(self):
        (self.dir / "big.bin").write_bytes(b"x" * 2000)
        (self.dir / ".git").mkdir()
        (self.dir / ".git" / "cfg").write_text(self.aws, encoding="utf-8")
        (self.dir / "blob.bin").write_bytes(b"\x00\x01" + self.aws.encode() + b"\xff")
        code, out = run_main(SP, [str(self.dir), "--max-bytes", "1000", "--json"])
        report = json.loads(out)
        self.assertEqual([s["file"] for s in report["files_skipped"]], ["big.bin"])
        self.assertEqual([f["file"] for f in report["findings"]], ["blob.bin"])

    def test_missing_path_is_usage_error(self):
        self.assertEqual(run_main(SP, [str(self.dir / "nope")])[0], 2)


class ExposureChecksTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name) / "build"
        self.dir.mkdir()
        self._min = EX.FUSE_MIN_BYTES
        EX.FUSE_MIN_BYTES = 1024

    def tearDown(self):
        EX.FUSE_MIN_BYTES = self._min
        self.tmp.cleanup()

    def report(self, target=None, **kwargs) -> dict:
        target = target or self.dir
        return EX.run_checks(target, 20000, 64 * 1024 * 1024, 400 * 1024 * 1024)

    def status(self, report: dict) -> dict[str, str]:
        return {c["id"]: c["status"] for c in report["checks"]}

    def test_empty_folder_has_no_exposed_rows_and_names_inapplicable_checks(self):
        (self.dir / "readme.txt").write_text("hello")
        rep = self.report()
        self.assertNotIn("exposed", self.status(rep).values())
        self.assertIn("EXP-SOURCEMAP-SOURCES", rep["coverage"]["inapplicable"])
        self.assertIn("no pass verdict", rep["note"])
        self.assertEqual(self.status(rep)["EXP-DEBUG-COMPANION"], "not_observed")

    def test_source_map_with_embedded_sources_and_debug_companion(self):
        (self.dir / "app.js").write_text("console.log(1)\n//# sourceMappingURL=app.js.map\n")
        (self.dir / "app.js.map").write_text(json.dumps({"version": 3, "sources": ["a.ts"], "sourcesContent": ["const secret = 1;"]}))
        (self.dir / "app.pdb").write_bytes(b"x")
        st = self.status(self.report())
        self.assertEqual(st["EXP-SOURCEMAP-SOURCES"], "exposed")
        self.assertEqual(st["EXP-DEBUG-COMPANION"], "exposed")

    def test_map_without_sources_content_and_broken_map(self):
        (self.dir / "a.js").write_text("x")
        (self.dir / "a.js.map").write_text(json.dumps({"version": 3, "sources": ["a.ts"], "sourcesContent": None}))
        self.assertEqual(self.status(self.report())["EXP-SOURCEMAP-SOURCES"], "not_observed")
        (self.dir / "b.js.map").write_text("{not json")
        self.assertEqual(self.status(self.report())["EXP-SOURCEMAP-SOURCES"], "unknown")

    def test_inline_map_is_found(self):
        import base64

        data = base64.b64encode(json.dumps({"sourcesContent": ["original"]}).encode()).decode()
        (self.dir / "i.js").write_text(f"x\n//# sourceMappingURL=data:application/json;base64,{data}\n")
        self.assertEqual(self.status(self.report())["EXP-SOURCEMAP-SOURCES"], "exposed")

    def test_pe_pdb_path_absolute_versus_relative_and_no_echo(self):
        (self.dir / "a.exe").write_bytes(make_pe(b"C:\\Users\\" + b"someone" + b"\\proj\\a.pdb"))
        rep = self.report()
        self.assertEqual(self.status(rep)["EXP-PE-PDB-PATH"], "exposed")
        text = json.dumps(rep)
        self.assertNotIn("someone", text)
        self.assertIn("user-home segment", text)
        (self.dir / "a.exe").write_bytes(make_pe(b"a.pdb"))
        self.assertEqual(self.status(self.report())["EXP-PE-PDB-PATH"], "not_observed")

    def test_go_build_path(self):
        (self.dir / "tool.exe").write_bytes(make_pe(None) + EX.GO_MARKER + b"\x00/home/" + b"dev" + b"/go/src/app/main.go\x00")
        self.assertEqual(self.status(self.report())["EXP-GO-BUILDPATH"], "exposed")
        (self.dir / "tool.exe").write_bytes(make_pe(None) + EX.GO_MARKER + b"\x00/usr/local/go/src/runtime/x.go\x00")
        self.assertEqual(self.status(self.report())["EXP-GO-BUILDPATH"], "not_observed")

    def test_electron_fuses_read_from_wire(self):
        wire = bytes([1, 8]) + b"10000100"  # RunAsNode on; asar integrity off; OnlyLoadAppFromAsar on
        (self.dir / "App.exe").write_bytes(b"\x00" * 4096 + EX.FUSE_SENTINEL + wire + b"\x00" * 64)
        st = self.status(self.report())
        self.assertEqual(st["EXP-FUSE-RUN-AS-NODE"], "exposed")
        self.assertEqual(st["EXP-FUSE-NODE-OPTIONS-ENV"], "not_observed")
        self.assertEqual(st["EXP-FUSE-NODE-INSPECT"], "not_observed")
        self.assertEqual(st["EXP-FUSE-ASAR-INTEGRITY"], "exposed")
        self.assertEqual(st["EXP-FUSE-ONLY-ASAR"], "not_observed")

    def test_unknown_fuse_version_and_removed_fuse(self):
        (self.dir / "App.exe").write_bytes(b"\x00" * 4096 + EX.FUSE_SENTINEL + bytes([9, 8]) + b"10001100" + b"\x00" * 64)
        self.assertEqual(self.status(self.report())["EXP-FUSE-RUN-AS-NODE"], "unknown")
        (self.dir / "App.exe").write_bytes(b"\x00" * 4096 + EX.FUSE_SENTINEL + bytes([1, 8]) + b"r0001100" + b"\x00" * 64)
        self.assertEqual(self.status(self.report())["EXP-FUSE-RUN-AS-NODE"], "unknown")

    def test_payload_markers(self):
        (self.dir / "resources").mkdir()
        make_asar(self.dir / "resources" / "app.asar", {"main.js": b"1"})
        rep = self.report()
        self.assertEqual(self.status(rep)["EXP-PAYLOAD-EXTRACTABLE"], "exposed")
        (self.dir / "resources" / "app.asar").unlink()
        (self.dir / "tool").write_bytes(b"\x7fELF" + b"\x00" * (1024 * 1024) + EX.PYINSTALLER_COOKIE + b"\x00" * 100)
        self.assertEqual(self.status(self.report())["EXP-PAYLOAD-EXTRACTABLE"], "exposed")
        (self.dir / "tool").write_bytes(b"\x7fELF" + b"\x00" * (1024 * 1024))
        self.assertEqual(self.status(self.report())["EXP-PAYLOAD-EXTRACTABLE"], "not_observed")

    def test_credential_marker_reports_rule_and_location_only(self):
        token = "gh" + "p_" + "Zz9y" * 9
        (self.dir / "config.json").write_text(json.dumps({"t": token}))
        rep = self.report()
        self.assertEqual(self.status(rep)["EXP-CREDENTIAL-MARKER"], "exposed")
        self.assertNotIn(token, json.dumps(rep))
        self.assertIn("TOKEN-GITHUB", json.dumps(rep))

    def test_hardening_is_never_assessed_and_android_manifest_named(self):
        (self.dir / "a.dll").write_bytes(make_pe(None))
        (self.dir / "AndroidManifest.xml").write_bytes(b"\x03\x00")
        st = self.status(self.report())
        self.assertEqual(st["EXP-HARDENING-NATIVE"], "not_assessed")
        self.assertEqual(st["EXP-ANDROID-MANIFEST"], "not_assessed")

    def test_zip_target_works_like_a_folder(self):
        path = pathlib.Path(self.tmp.name) / "pkg.zip"
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("web/app.js", "x")
            z.writestr("web/app.js.map", json.dumps({"sourcesContent": ["src"]}))
            z.writestr("../escape.pdb", "x")
        st = self.status(self.report(path))
        self.assertEqual(st["EXP-SOURCEMAP-SOURCES"], "exposed")
        self.assertEqual(st["EXP-DEBUG-COMPANION"], "not_observed")  # unsafe member names are never followed

    def test_fail_on_threshold_exit_codes_and_usage(self):
        (self.dir / "a.js").write_text("x")
        (self.dir / "a.js.map").write_text(json.dumps({"sourcesContent": ["s"]}))
        self.assertEqual(run_main(EX, [str(self.dir)])[0], 0)
        self.assertEqual(run_main(EX, [str(self.dir), "--fail-on", "high"])[0], 1)
        (self.dir / "a.js.map").write_text(json.dumps({"sourcesContent": None}))
        self.assertEqual(run_main(EX, [str(self.dir), "--fail-on", "low"])[0], 0)
        self.assertEqual(run_main(EX, [str(self.dir / "missing")])[0], 2)
        code, out = run_main(EX, [str(self.dir), "--json"])
        self.assertEqual(code, 0)
        self.assertEqual(len(json.loads(out)["checks"]) + len(json.loads(out)["coverage"]["inapplicable"]), len(EX.CHECKS))


class CommandLineTests(unittest.TestCase):
    def test_every_script_has_help_and_runs_isolated(self):
        for name in ("archive_inventory", "artifact_fingerprint", "ledger_lint", "provenance_check", "secret_path_scan", "exposure_checks"):
            done = subprocess.run(
                [sys.executable, "-I", "-B", str(HERE / f"{name}.py"), "--help"], capture_output=True, text=True, timeout=60
            )
            self.assertEqual(done.returncode, 0, name)
            self.assertIn("usage:", done.stdout, name)

    def test_isolated_run_reports_usage_error_code_2(self):
        done = subprocess.run([sys.executable, "-I", "-B", str(HERE / "ledger_lint.py")], capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 2)


if __name__ == "__main__":
    unittest.main()
