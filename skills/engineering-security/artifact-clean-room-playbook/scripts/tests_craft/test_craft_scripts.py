#!/usr/bin/env python3
"""Tests for the four craft_*.py scripts. Standard library only; fixtures are built in a temporary folder.

    python -B -I scripts/tests_craft/test_craft_scripts.py         # from the skill folder
    python -B -m unittest discover -s scripts/tests_craft -p "test_*.py"

Git tests build small local repositories (a bare folder stands in for the remote; no network) and skip when git is
missing. Nothing here runs or opens a real artifact.
"""

from __future__ import annotations

import contextlib
import datetime
import importlib.util
import io
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
SCRIPTS = pathlib.Path(__file__).resolve().parent.parent


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


LIC = load("craft_licence_allowlist_check")
PAR = load("craft_parity_matrix")
CLM = load("craft_claim_ledger")
GCC = load("craft_git_chain_check")


def run_main(module, argv: list[str]) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = module.main(argv)
    return code, out.getvalue(), err.getvalue()


class TempCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = pathlib.Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, name: str, text: str) -> str:
        path = self.tmp / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return str(path)


class LicenceTests(TempCase):
    def verdict(self, expr, kind="code", package=None, policy=None):
        return LIC.check_expression(expr, kind, policy or LIC.load_policy(None), package)["verdict"]

    def test_simple_allowed_and_denied(self):
        self.assertEqual(self.verdict("MIT"), "allowed")
        self.assertEqual(self.verdict("Apache-2.0"), "allowed")
        self.assertEqual(self.verdict("GPL-3.0-only"), "denied")
        self.assertEqual(self.verdict("AGPL-3.0-or-later"), "denied")
        self.assertEqual(self.verdict("LGPL-2.1+"), "denied")
        self.assertEqual(self.verdict("SSPL-1.0"), "denied")

    def test_or_takes_best_and_takes_worst(self):
        self.assertEqual(self.verdict("MIT OR GPL-3.0-only"), "allowed")
        self.assertEqual(self.verdict("MIT AND GPL-3.0-only"), "denied")
        self.assertEqual(self.verdict("(MIT OR Apache-2.0) AND ISC"), "allowed")
        self.assertEqual(self.verdict("MIT AND (GPL-2.0-only OR Zlib)"), "allowed")
        self.assertEqual(self.verdict("MIT/Apache-2.0"), "allowed")

    def test_precedence_and_over_or(self):
        # A OR B AND C parses as A OR (B AND C): GPL OR (MIT AND ISC) is allowed, MIT OR GPL AND GPL is allowed too
        self.assertEqual(self.verdict("GPL-3.0-only OR MIT AND ISC"), "allowed")
        self.assertEqual(self.verdict("GPL-3.0-only AND MIT OR AGPL-3.0-only"), "denied")

    def test_with_exceptions(self):
        self.assertEqual(self.verdict("Apache-2.0 WITH LLVM-exception"), "allowed")
        self.assertEqual(self.verdict("MIT WITH Some-other-exception"), "review")
        self.assertEqual(self.verdict("GPL-2.0-only WITH Classpath-exception-2.0"), "review")

    def test_kinds(self):
        self.assertEqual(self.verdict("OFL-1.1", kind="font"), "allowed")
        self.assertEqual(self.verdict("OFL-1.1", kind="code"), "review")
        self.assertEqual(self.verdict("GPL-3.0-only", kind="tool"), "allowed")
        self.assertEqual(self.verdict("CC-BY-NC-4.0", kind="asset"), "denied")

    def test_package_exception_for_mpl(self):
        self.assertEqual(self.verdict("MPL-2.0"), "review")
        policy = LIC.load_policy(None)
        policy["package_exceptions"] = {"option-ext": ["MPL-2.0"]}
        self.assertEqual(self.verdict("MPL-2.0", package="option-ext", policy=policy), "allowed")
        self.assertEqual(self.verdict("MPL-2.0", package="other", policy=policy), "review")

    def test_unknown_and_invalid(self):
        self.assertEqual(self.verdict("Weird-1.0"), "review")
        self.assertEqual(self.verdict("LicenseRef-custom"), "review")
        for bad in ("", "MIT OR", "(MIT", "MIT WITH", "AND MIT", "MIT $"):
            self.assertEqual(self.verdict(bad) if bad else LIC.check_expression(" ", "code", LIC.load_policy(None))["verdict"],
                             "invalid", bad)

    def test_case_insensitive_operators_and_ids(self):
        self.assertEqual(self.verdict("mit or gpl-3.0-only"), "allowed")

    def test_cli_exit_codes_and_file_formats(self):
        listing = self.write("deps.txt", "# comment\nserde | MIT OR Apache-2.0\nbad-dep | GPL-3.0-only | code\nrun-me | GPL-3.0-only | tool\n")
        code, out, _ = run_main(LIC, ["--file", listing])
        self.assertEqual(code, 1)
        self.assertIn("denied", out)
        code, out, _ = run_main(LIC, ["--file", listing, "--json", "--fail-on", "denied"])
        data = json.loads(out)
        self.assertEqual(code, 1)
        self.assertEqual(data["summary"]["denied"], 1)
        clean = self.write("ok.json", json.dumps([{"name": "a", "license": "MIT"}, {"name": "f", "license": "OFL-1.1", "kind": "font"}]))
        self.assertEqual(run_main(LIC, ["--file", clean])[0], 0)
        self.assertEqual(run_main(LIC, ["--expr", "MIT", "--expr", "Weird-1.0"])[0], 1)
        self.assertEqual(run_main(LIC, ["--expr", "MIT", "--expr", "Weird-1.0", "--fail-on", "denied"])[0], 0)

    def test_cli_usage_errors(self):
        self.assertEqual(run_main(LIC, [])[0], 2)
        self.assertEqual(run_main(LIC, ["--file", str(self.tmp / "missing.txt")])[0], 2)
        bad_policy = self.write("p.json", json.dumps({"nonsense": 1}))
        self.assertEqual(run_main(LIC, ["--expr", "MIT", "--policy", bad_policy])[0], 2)
        self.assertEqual(run_main(LIC, ["--print-policy"])[0], 0)
        self.assertEqual(run_main(LIC, ["--file", self.write("k.txt", "x | MIT | weird-kind\n")])[0], 2)

    def test_help_exits_zero(self):
        for module in (LIC, PAR, CLM, GCC):
            with self.assertRaises(SystemExit) as caught, contextlib.redirect_stdout(io.StringIO()):
                module.main(["--help"])
            self.assertEqual(caught.exception.code, 0)


class ParityTests(TempCase):
    def files(self, ref, reb):
        return self.write("ref.json", json.dumps({"checks": ref})), self.write("reb.json", json.dumps(reb))

    def report(self, ref, reb, **kw):
        r, b = self.files(ref, reb)
        args = ["--reference", r, "--rebuild", b, "--json"]
        for key, val in kw.items():
            args += [f"--{key.replace('_', '-')}", str(val)]
        code, out, err = run_main(PAR, args)
        return code, (json.loads(out) if out.strip() else None), err

    def test_pass_fail_unknown(self):
        ref = [{"id": "a", "value": 64, "tolerance": 2}, {"id": "b", "value": 10, "tolerance": 2},
               {"id": "c", "value": "x"}, {"id": "d", "value": None}, {"id": "e", "value": 1}]
        reb = {"checks": [{"id": "a", "value": 66}, {"id": "b", "value": 13}, {"id": "c", "value": "x"}, {"id": "d", "value": 5}]}
        code, rep, _ = self.report(ref, reb)
        got = {x["id"]: x["result"] for x in rep["results"]}
        self.assertEqual(got, {"a": "pass", "b": "fail", "c": "pass", "d": "unknown", "e": "unknown"})
        self.assertEqual((rep["passed"], rep["failed"], rep["unknown"]), (2, 1, 2))
        self.assertEqual(code, 1)

    def test_relative_tolerance_and_types(self):
        ref = [{"id": "p", "value": 200, "tolerance_pct": 5}, {"id": "q", "value": True}, {"id": "r", "value": 1}]
        reb = {"p": 209, "q": 1, "r": True}
        _, rep, _ = self.report(ref, reb)
        got = {x["id"]: x["result"] for x in rep["results"]}
        self.assertEqual(got, {"p": "pass", "q": "fail", "r": "fail"})

    def test_all_pass_exit_zero_and_extra_warning(self):
        code, rep, _ = self.report([{"id": "a", "value": 1}], {"a": 1, "z": 5})
        self.assertEqual(code, 0)
        self.assertIn("all_pass", rep["stop_reasons"])
        self.assertTrue(any("no reference" in w for w in rep["warnings"]))

    def test_allow_unknown(self):
        r, b = self.files([{"id": "a", "value": 1}, {"id": "t", "value": 2}], {"a": 1})
        self.assertEqual(run_main(PAR, ["--reference", r, "--rebuild", b])[0], 1)
        self.assertEqual(run_main(PAR, ["--reference", r, "--rebuild", b, "--allow-unknown"])[0], 0)

    def test_width_and_state_gaps(self):
        ref = [{"id": "w390", "value": 1, "width": 390}, {"id": "w768", "value": 1, "width": 768, "state": "menu-open"},
               {"id": "w768d", "value": 1, "width": 768}]
        reb = {"w390": 1, "w768": 1, "w768d": 1}
        code, rep, _ = self.report(ref, reb, require_widths="390,768,1440", require_states="menu-open")
        gaps = {(g["width"], g["state"]) for g in rep["gaps"]}
        self.assertEqual(gaps, {(390, "menu-open"), (1440, None)})
        self.assertEqual(rep["unknown"], 2)
        self.assertEqual(code, 1)

    def test_phone_width_warning(self):
        _, rep, _ = self.report([{"id": "a", "value": 1, "width": 1280}], {"a": 1}, require_widths="1280,1440")
        self.assertTrue(any("phone" in w for w in rep["warnings"]))

    def test_rounds_and_stop_reasons(self):
        ref = [{"id": "a", "value": 1}, {"id": "b", "value": 1}, {"id": "c", "value": 1}]
        prev = self.write("prev.json", json.dumps({"failing": ["a", "b"]}))
        code, rep, _ = self.report(ref, {"a": 2, "b": 2, "c": 1}, previous=prev, round=2)
        self.assertIn("unchanged_failing_set", rep["stop_reasons"])
        self.assertFalse(rep["can_refine"])
        code, rep, _ = self.report(ref, {"a": 2, "b": 1, "c": 2}, previous=prev, round=2)
        self.assertEqual((rep["fixed"], rep["regressions"], rep["persisting"]), (["b"], ["c"], ["a"]))
        self.assertIn("check_failed_twice", rep["stop_reasons"])
        prev1 = self.write("prev1.json", json.dumps({"failing": []}))
        _, rep, _ = self.report(ref, {"a": 2, "b": 1, "c": 1}, previous=prev1, round=1)
        self.assertTrue(rep["can_refine"])
        _, rep, _ = self.report(ref, {"a": 2, "b": 1, "c": 1}, previous=prev1, round=3, max_rounds=3)
        self.assertIn("round_limit", rep["stop_reasons"])
        _, rep, _ = self.report([{"id": "a", "value": 1}], {})
        self.assertIn("only_unknown_remain", rep["stop_reasons"])

    def test_bad_input_exit_two(self):
        dup = self.write("dup.json", json.dumps({"checks": [{"id": "a", "value": 1}, {"id": "a", "value": 2}]}))
        ok = self.write("ok.json", json.dumps({"a": 1}))
        self.assertEqual(run_main(PAR, ["--reference", dup, "--rebuild", ok])[0], 2)
        self.assertEqual(run_main(PAR, ["--reference", str(self.tmp / "nope.json"), "--rebuild", ok])[0], 2)
        self.assertEqual(run_main(PAR, ["--reference", ok, "--rebuild", ok, "--require-widths", "abc"])[0], 2)
        neg = self.write("neg.json", json.dumps({"checks": [{"id": "a", "value": 1, "tolerance": -1}]}))
        self.assertEqual(run_main(PAR, ["--reference", neg, "--rebuild", ok])[0], 2)
        strtol = self.write("st.json", json.dumps({"checks": [{"id": "a", "value": "x", "tolerance": 1}]}))
        self.assertEqual(run_main(PAR, ["--reference", strtol, "--rebuild", self.write("s.json", json.dumps({"a": "x"}))])[0], 2)


CLAIMS_OK = """| Task | Owner | Branch | Status | Claimed | Work started | PR | Supersedes | Updated | Note |
|---|---|---|---|---|---|---|---|---|---|
| R1.1 | ana | feature/r1.1-parser | in-pr | 2026-11-20 | 2026-11-21 | #10 | - | 2026-11-28 | - |
| R1.2 | bob | bugfix/r1.2-crash | claimed | 2026-11-25 | - | - | - | 2026-11-29 | - |
"""


class ClaimTests(TempCase):
    def lint(self, text, today="2026-11-30", stale=7):
        return CLM.lint_claims(text, datetime.date.fromisoformat(today), stale)

    def rules(self, text, **kw):
        return sorted(p["rule"] for p in self.lint(text, **kw))

    def test_clean_registry(self):
        self.assertEqual(self.rules(CLAIMS_OK), [])

    def test_duplicate_live_claim(self):
        text = CLAIMS_OK + "| R1.2 | cy | feature/r1.2-other | claimed | 2026-11-26 | - | - | - | 2026-11-29 | - |\n"
        self.assertIn("C002", self.rules(text))

    def test_branch_rules(self):
        text = CLAIMS_OK + "| R1.3 | di | wip-stuff | claimed | 2026-11-26 | - | - | - | 2026-11-29 | - |\n"
        text += "| R1.4 | ed | feature/other-name | claimed | 2026-11-26 | - | - | - | 2026-11-29 | - |\n"
        text += "| R1.5 | fy | feature/r1.1-parser | claimed | 2026-11-26 | - | - | - | 2026-11-29 | - |\n"
        rules = self.rules(text)
        self.assertIn("C003", rules)
        self.assertIn("C004", rules)
        self.assertIn("C010", rules)

    def test_late_claim_status_pr_and_stopped(self):
        text = CLAIMS_OK + "| R2.1 | gu | feature/r2.1-x | in-pr | 2026-11-25 | 2026-11-20 | - | - | 2026-11-29 | - |\n"
        text += "| R2.2 | hi | feature/r2.2-y | stopped | 2026-11-25 | - | - | - | 2026-11-29 | - |\n"
        text += "| R2.3 | jo | feature/r2.3-z | doing | 2026-11-25 | - | - | - | 2026-11-29 | - |\n"
        rules = self.rules(text)
        for rule in ("C005", "C006", "C007", "C001"):
            self.assertIn(rule, rules)

    def test_stale_and_dates(self):
        self.assertIn("C008", self.rules(CLAIMS_OK, today="2026-12-20"))
        bad = CLAIMS_OK.replace("2026-11-28", "yesterday")
        self.assertIn("C012", self.rules(bad))

    def test_pr_reuse_and_supersedes(self):
        text = CLAIMS_OK + "| R3.1 | ka | feature/r3.1-a | in-pr | 2026-11-25 | - | #10 | - | 2026-11-29 | - |\n"
        self.assertIn("C009", self.rules(text))
        text = CLAIMS_OK + "| R1.1 | ka | feature/r1.1-v2 | in-pr | 2026-11-25 | - | #11 | #10 | 2026-11-29 | replaces |\n"
        rules = self.rules(text)
        self.assertIn("C011", rules)
        fixed = CLAIMS_OK.replace("in-pr | 2026-11-20", "superseded | 2026-11-20")
        fixed += "| R1.1 | ka | feature/r1.1-v2 | in-pr | 2026-11-25 | - | #11 | #10 | 2026-11-29 | replaces |\n"
        self.assertNotIn("C011", self.rules(fixed))
        self.assertNotIn("C002", self.rules(fixed))

    def test_missing_table_and_placeholder(self):
        self.assertEqual(self.rules("no table"), ["C000"])
        self.assertIn("C013", self.rules(CLAIMS_OK + "| R9.9 | <owner> | feature/r9.9-a | claimed | 2026-11-29 | - | - | - | 2026-11-29 | - |\n"))

    REPORT_OK = """Checks run on this branch.

| Check | Status | Command | Result |
|---|---|---|---|
| lint | passed | `ruff check .` | 0 findings |
| tests | failed | `pytest` | 2 failed |
| e2e | not-run | - | needs a device we do not have |

Passed 1, failed 1, not run 1.
"""

    def test_report_clean_and_rules(self):
        self.assertEqual(CLM.lint_report(self.REPORT_OK), [])
        bad = self.REPORT_OK.replace("| 0 findings |", "| - |").replace("needs a device we do not have", "-")
        rules = sorted(p["rule"] for p in CLM.lint_report(bad))
        self.assertEqual(rules, ["R002", "R003"])
        over = self.REPORT_OK + "\nAll checks passed.\n"
        self.assertIn("R004", [p["rule"] for p in CLM.lint_report(over)])
        wrong = self.REPORT_OK.replace("Passed 1, failed 1, not run 1.", "Passed 3, failed 0, not run 0.")
        self.assertIn("R005", [p["rule"] for p in CLM.lint_report(wrong)])
        self.assertEqual([p["rule"] for p in CLM.lint_report("nothing")], ["R000"])
        unknown = self.REPORT_OK.replace("not-run", "green")
        self.assertIn("R001", [p["rule"] for p in CLM.lint_report(unknown)])

    def test_cli(self):
        ok = self.write("claims.md", CLAIMS_OK)
        self.assertEqual(run_main(CLM, ["claims", ok, "--today", "2026-11-30"])[0], 0)
        stale = run_main(CLM, ["claims", ok, "--today", "2026-12-30"])
        self.assertEqual(stale[0], 0)
        self.assertEqual(run_main(CLM, ["claims", ok, "--today", "2026-12-30", "--strict"])[0], 1)
        code, out, _ = run_main(CLM, ["report", self.write("r.md", self.REPORT_OK), "--json"])
        self.assertEqual((code, json.loads(out)["errors"]), (0, 0))
        self.assertEqual(run_main(CLM, ["claims", str(self.tmp / "none.md")])[0], 2)
        self.assertEqual(run_main(CLM, ["claims", ok, "--today", "bad"])[0], 2)


def have_git() -> bool:
    return shutil.which("git") is not None


@unittest.skipUnless(have_git(), "git is not installed")
class GitChainTests(TempCase):
    def git(self, cwd, *args):
        env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0")
        done = subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "init.defaultBranch=main",
                               "-c", "core.autocrlf=false", "-C", str(cwd), *args], capture_output=True, text=True, env=env)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.strip()

    def commit(self, repo, name, text="x\n", message="c"):
        (pathlib.Path(repo) / name).write_text(text, encoding="utf-8", newline="\n")
        self.git(repo, "add", name)
        self.git(repo, "commit", "-m", message)

    def make(self):
        remote = self.tmp / "remote.git"
        repo = self.tmp / "work"
        remote.mkdir()
        repo.mkdir()
        self.git(remote, "init", "--bare")
        self.git(repo, "init")
        self.git(repo, "remote", "add", "origin", str(remote))
        self.commit(repo, "a.txt")
        self.git(repo, "push", "-u", "origin", "main")
        return repo

    def check(self, repo, *extra):
        code, out, _ = run_main(GCC, [str(repo), "--json", *extra])
        data = json.loads(out)
        return code, sorted(p["rule"] for p in data["problems"]), data

    def test_clean_repo(self):
        repo = self.make()
        code, rules, _ = self.check(repo)
        self.assertEqual((code, rules), (0, []))

    def test_commit_on_main_and_dirty_tree(self):
        repo = self.make()
        self.commit(repo, "b.txt")
        (repo / "scratch.txt").write_text("s", encoding="utf-8")
        code, rules, _ = self.check(repo)
        self.assertEqual(code, 1)
        self.assertIn("G001", rules)
        self.assertIn("G003", rules)

    def test_feature_branch_states(self):
        repo = self.make()
        self.git(repo, "switch", "-c", "wip")
        self.commit(repo, "b.txt")
        _, rules, _ = self.check(repo)
        self.assertIn("G004", rules)
        self.assertIn("G005", rules)
        self.git(repo, "switch", "-c", "feature/r1-x")
        self.git(repo, "push", "-u", "origin", "feature/r1-x")
        code, rules, _ = self.check(repo, "--expect-branch", "feature/r1-x")
        self.assertEqual((code, rules), (0, []))
        code, rules, _ = self.check(repo, "--expect-branch", "main")
        self.assertIn("G011", rules)

    def test_diverged_branch(self):
        repo = self.make()
        self.git(repo, "switch", "-c", "feature/r2-x")
        self.commit(repo, "b.txt")
        self.git(repo, "push", "-u", "origin", "feature/r2-x")
        self.git(repo, "reset", "--hard", "HEAD~1")
        self.commit(repo, "c.txt")
        code, rules, _ = self.check(repo)
        self.assertEqual(code, 1)
        self.assertIn("G006", rules)

    def test_stale_base(self):
        repo = self.make()
        self.git(repo, "switch", "-c", "feature/r3-x")
        self.git(repo, "push", "-u", "origin", "feature/r3-x")
        self.git(repo, "switch", "main")
        for i in range(3):
            self.commit(repo, f"m{i}.txt")
        self.git(repo, "push", "origin", "main")
        self.git(repo, "switch", "feature/r3-x")
        _, rules, _ = self.check(repo, "--stale-commits", "2")
        self.assertIn("G007", rules)
        _, rules, _ = self.check(repo, "--stale-commits", "20")
        self.assertNotIn("G007", rules)

    def test_manifest_without_lockfile(self):
        repo = self.make()
        self.commit(repo, "Cargo.toml", "[package]\n", "manifest")
        self.commit(repo, "Cargo.lock", "# lock\n", "lock")
        self.git(repo, "push", "origin", "main")
        self.git(repo, "switch", "-c", "feature/r4-dep")
        self.commit(repo, "Cargo.toml", "[package]\nname='x'\n", "dep")
        self.git(repo, "push", "-u", "origin", "feature/r4-dep")
        code, rules, _ = self.check(repo)
        self.assertEqual(code, 1)
        self.assertIn("G009", rules)
        self.commit(repo, "Cargo.lock", "# lock 2\n", "lock too")
        self.git(repo, "push", "origin", "feature/r4-dep")
        _, rules, _ = self.check(repo)
        self.assertNotIn("G009", rules)

    def test_tested_sha_and_ancestor(self):
        repo = self.make()
        first = self.git(repo, "rev-parse", "HEAD")
        self.commit(repo, "b.txt")
        self.git(repo, "push", "origin", "main")
        second = self.git(repo, "rev-parse", "HEAD")
        self.assertEqual(self.check(repo, "--tested-sha", second[:10])[0], 0)
        _, rules, _ = self.check(repo, "--tested-sha", first[:10])
        self.assertIn("G012", rules)
        _, rules, _ = self.check(repo, "--tested-sha", "abc")
        self.assertIn("G012", rules)
        self.git(repo, "tag", "v1", first)
        _, rules, _ = self.check(repo, "--ancestor", second, "v1")
        self.assertIn("G013", rules)
        _, rules, _ = self.check(repo, "--ancestor", first, "HEAD")
        self.assertNotIn("G013", rules)
        _, rules, _ = self.check(repo, "--ancestor", "nope", "HEAD")
        self.assertIn("G013", rules)

    def test_stash_detached_and_gone(self):
        repo = self.make()
        (repo / "a.txt").write_text("changed\n", encoding="utf-8", newline="\n")
        self.git(repo, "stash")
        _, rules, _ = self.check(repo)
        self.assertIn("G010", rules)
        self.git(repo, "switch", "--detach")
        _, rules, _ = self.check(repo)
        self.assertIn("G002", rules)
        self.git(repo, "switch", "main")
        self.git(repo, "switch", "-c", "feature/r5-gone")
        self.git(repo, "push", "-u", "origin", "feature/r5-gone")
        self.git(repo, "push", "origin", "--delete", "feature/r5-gone")
        self.git(repo, "fetch", "--prune")
        _, rules, _ = self.check(repo)
        self.assertIn("G008", rules)

    def test_crlf_rewrite(self):
        repo = self.make()
        (repo / "a.txt").write_bytes(b"x\r\n")
        _, rules, _ = self.check(repo)
        self.assertIn("G014", rules)

    def test_duplicate_table_rows(self):
        repo = self.make()
        doc = self.write("status.md", "| Name | State |\n|---|---|\n| alpha | ok |\n| beta | ok |\n| Alpha | stale |\n\n| Name | State |\n|---|---|\n| alpha | ok |\n")
        _, rules, data = self.check(repo, "--tables", doc)
        self.assertEqual(rules.count("G015"), 1)

    def test_never_runs_write_commands(self):
        repo = GCC.Repo(str(self.make()))
        for bad in (("commit", "-m", "x"), ("push",), ("stash", "pop"), ("stash",), ("config", "user.name", "x"), ("checkout", "main"),
                    ("fetch",), ("merge-tree", "--write-tree", "a", "b")):
            with self.assertRaises(GCC.GitError, msg=str(bad)):
                repo.git(*bad)

    def test_usage_errors(self):
        self.assertEqual(run_main(GCC, [str(self.tmp / "missing")])[0], 2)
        plain = self.tmp / "plain"
        plain.mkdir()
        self.assertEqual(run_main(GCC, [str(plain)])[0], 2)


if __name__ == "__main__":
    unittest.main()
