#!/usr/bin/env python3
"""Tests for fact_gate.py. Run: python -I test_fact_gate.py (standard library only, no network)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "fact_gate.py"


def run_gate(event: object | str, state: str) -> subprocess.CompletedProcess[str]:
    data = event if isinstance(event, str) else json.dumps(event)
    env = {**os.environ, "FACT_GATE_STATE_DIR": state}
    return subprocess.run(
        [sys.executable, "-I", str(SCRIPT)], input=data, capture_output=True, text=True, env=env, check=False
    )


def edit(path: str, session: str = "s1", tool: str = "Edit") -> dict[str, object]:
    return {"session_id": session, "tool_name": tool, "tool_input": {"file_path": path}}


class FactGateTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.state = str(Path(self._tmp.name) / "state")

    def test_denies_first_edit_then_allows_retry(self) -> None:
        first = run_gate(edit("src/a.py"), self.state)
        self.assertEqual(first.returncode, 2)
        self.assertIn("src/a.py", first.stderr)
        self.assertIn("call or import", first.stderr)
        second = run_gate(edit("src/a.py"), self.state)
        self.assertEqual((second.returncode, second.stderr), (0, ""))

    def test_other_file_is_gated_separately(self) -> None:
        run_gate(edit("src/a.py"), self.state)
        self.assertEqual(run_gate(edit("src/b.py"), self.state).returncode, 2)

    def test_sessions_are_independent(self) -> None:
        run_gate(edit("src/a.py", session="one"), self.state)
        self.assertEqual(run_gate(edit("src/a.py", session="two"), self.state).returncode, 2)

    def test_write_and_multiedit_are_gated(self) -> None:
        for tool in ("Write", "MultiEdit"):
            self.assertEqual(run_gate(edit(f"{tool}.txt", tool=tool), self.state).returncode, 2)

    def test_notebook_path_is_gated(self) -> None:
        event = {"session_id": "s1", "tool_name": "NotebookEdit", "tool_input": {"notebook_path": "n.ipynb"}}
        self.assertEqual(run_gate(event, self.state).returncode, 2)
        self.assertEqual(run_gate(event, self.state).returncode, 0)

    def test_non_edit_tool_is_allowed_and_leaves_no_state(self) -> None:
        event = {"session_id": "s1", "tool_name": "Bash", "tool_input": {"command": "ls"}}
        self.assertEqual(run_gate(event, self.state).returncode, 0)
        self.assertFalse(Path(self.state).exists())

    def test_unparseable_input_fails_closed(self) -> None:
        for bad in ("not json", "", "[1, 2]"):
            result = run_gate(bad, self.state)
            self.assertEqual(result.returncode, 2, bad)
            self.assertIn("FACT GATE", result.stderr)

    def test_missing_path_fails_closed(self) -> None:
        event = {"session_id": "s1", "tool_name": "Edit", "tool_input": {}}
        self.assertEqual(run_gate(event, self.state).returncode, 2)

    def test_unwritable_state_fails_closed(self) -> None:
        blocker = Path(self._tmp.name) / "a-file"
        blocker.write_text("x", encoding="utf-8")
        result = run_gate(edit("src/a.py"), str(blocker))
        self.assertEqual(result.returncode, 2)
        self.assertIn("not writable", result.stderr)

    def test_oversized_input_fails_closed(self) -> None:
        big = json.dumps({"tool_name": "Edit", "tool_input": {"file_path": "a" * 70_000}})
        result = run_gate(big, self.state)
        self.assertEqual(result.returncode, 2)
        self.assertIn("could not be parsed", result.stderr)
        self.assertFalse(Path(self.state).exists())

    def test_silent_open_stdin_hits_idle_deadline(self) -> None:
        env = {**os.environ, "FACT_GATE_STATE_DIR": self.state}
        proc = subprocess.Popen(
            [sys.executable, "-I", str(SCRIPT)],
            stdin=subprocess.PIPE, stderr=subprocess.PIPE, env=env, text=True,
        )
        try:
            _, err = proc.communicate(timeout=15)  # stdin stays open: only the idle deadline ends the hook
        finally:
            proc.kill()
        self.assertEqual(proc.returncode, 2)
        self.assertIn("could not be parsed", err)

    @unittest.skipIf(os.name == "nt", "POSIX modes only")
    def test_state_folder_is_private_and_loose_mode_is_tightened(self) -> None:
        run_gate(edit("src/a.py"), self.state)
        self.assertEqual(Path(self.state).stat().st_mode & 0o077, 0)
        Path(self.state).chmod(0o755)
        run_gate(edit("src/b.py"), self.state)
        self.assertEqual(Path(self.state).stat().st_mode & 0o077, 0)

    def test_default_state_is_per_user_not_shared_temp(self) -> None:
        home = Path(self._tmp.name) / "home"
        env = {k: v for k, v in os.environ.items() if k != "FACT_GATE_STATE_DIR"}
        env.update({"HOME": str(home), "USERPROFILE": str(home), "LOCALAPPDATA": str(home / "local"),
                    "XDG_CACHE_HOME": str(home / "cache")})
        subprocess.run([sys.executable, "-I", str(SCRIPT)], input=json.dumps(edit("src/a.py")),
                       capture_output=True, text=True, env=env, check=False)
        self.assertTrue(any(home.rglob("fact-gate")))


if __name__ == "__main__":
    unittest.main()
