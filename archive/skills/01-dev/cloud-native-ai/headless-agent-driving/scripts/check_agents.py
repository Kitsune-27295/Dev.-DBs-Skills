#!/usr/bin/env python3
"""Detect coding-agent CLIs on PATH and report headless flag hints. Detect and report only.

Run:  python scripts/check_agents.py [--agents claude,codex] [--json] [--no-help] [--timeout 10]
      python scripts/check_agents.py --require claude        # exit 1 if it is missing or is a desktop app
      python scripts/check_agents.py --selftest

What it executes: only `<binary> --version` and, unless --no-help, `<binary> [subcommand] --help`.
Never a prompt, never the network, never an install, never a config edit, never a credential file.
Each run uses an empty temp working directory, closed stdin, no shell, and a timeout.
Standard library only. A flag found in help text is a hint for that version, not a promise.
Exit codes: 0 ran, 1 a --require agent is missing, 2 bad usage.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass

OUTPUT_CAP = 256 * 1024  # bytes kept from a --help run


@dataclass(frozen=True)
class AgentSpec:
    agent_id: str
    binaries: tuple[str, ...]
    help_sub: tuple[str, ...]  # arguments placed before --help (for example ("exec",))
    flags: tuple[str, ...]  # headless hints searched as plain substrings in the help text
    note: str = ""


# Flags are the ones one orchestrator's adapters required or used (read December 2026).
# They are hints: confirm on your machine. Hermes, Maki and Devin CLI adapters were not read.
SPECS: tuple[AgentSpec, ...] = (
    AgentSpec("claude", ("claude",), (), ("--output-format", "stream-json", "--strict-mcp-config", "--mcp-config",
              "--permission-prompt-tool", "--allowedTools", "--disallowedTools", "--resume"),
              "Claude Code: use `claude -p --output-format stream-json --verbose`, prompt on stdin"),
    AgentSpec("codex", ("codex",), ("exec",), ("--json", "--skip-git-repo-check", "--sandbox"),
              "Codex: `codex exec --json`, prompt on stdin (`-`)"),
    AgentSpec("gemini", ("gemini",), (), ("--output-format", "stream-json"),
              "Gemini CLI: `-p \"\"` with the message on stdin; no tool-server flag known"),
    AgentSpec("opencode", ("opencode",), ("run",), ("--standalone", "--format"),
              "OpenCode needs 2.x: `run --help` must list --standalone and --format"),
    AgentSpec("antigravity", ("agy",), (), ("--output-format", "stream-json"),
              "Antigravity: do NOT add --dangerously-skip-permissions"),
    AgentSpec("copilot", ("copilot",), (), ("--acp",), "Copilot: ACP only (`--acp --stdio`)"),
    AgentSpec("grok", ("grok",), ("agent",), ("stdio", "--model"), "Grok Build: ACP only (`agent ... stdio`)"),
    AgentSpec("kimi", ("kimi",), (), ("acp",), "Kimi Code: ACP only (`kimi acp`)"),
    AgentSpec("hermes", ("hermes",), (), ("acp",), "Hermes: ACP start argument `acp`; CLI adapter not confirmed"),
    AgentSpec("maki", ("maki",), (), ("acp",), "Maki: ACP start argument `acp`; CLI adapter not confirmed"),
    AgentSpec("devin", ("devin",), (), ("acp",), "Devin: ACP start argument `acp`; CLI adapter not confirmed"),
    AgentSpec("goose", ("goose",), (), ("acp",), "goose: ACP start argument `acp`; no CLI adapter"),
    AgentSpec("qwen", ("qwen",), (), ("--experimental-acp",), "Qwen Code: ACP via --experimental-acp"),
    AgentSpec("aider", ("aider",), (), ("--message-file", "--message", "--no-fancy-input", "--no-git"),
              "Aider: --message-file; never --yes-always"),
    AgentSpec("dsh", ("dsh",), (), ("--profile",), "DeepSeek Harness: --profile headless, task on stdin"),
    AgentSpec("zcode", ("zcode",), (), ("--prompt",),
              "ZCode: Windows app bundle is usually not on PATH; message only in argv; never --mode yolo"),
)

_DESKTOP_MARKERS = ("/anthropicclaude/", "claude.app/", "/windowsapps/claude_", "claude-desktop")
_VERSION_RE = re.compile(r"\d+\.\d+(?:\.\d+)?(?:[-+.][0-9A-Za-z.]+)?")


def looks_like_desktop_app(path: str) -> bool:
    """True when a `claude` path points into the Claude desktop app, which cannot run headless builds."""
    norm = path.replace("\\", "/").lower()
    return any(marker in norm for marker in _DESKTOP_MARKERS)


def parse_version(text: str) -> str | None:
    """First version-looking token in the first non-empty lines of `--version` output."""
    for line in text.splitlines()[:5]:
        match = _VERSION_RE.search(line)
        if match:
            return match.group(0)
    return None


def search_flags(help_text: str, flags: tuple[str, ...]) -> dict[str, bool]:
    """Plain substring search, as an adapter's run-time help check does."""
    return {flag: flag in help_text for flag in flags}


def run_capture(argv: list[str], timeout: float, cwd: str, env: dict[str, str]) -> dict:
    """Run argv once. No shell, closed stdin. Returns status, exit code and capped text."""
    try:
        proc = subprocess.run(
            argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            timeout=timeout, cwd=cwd, env=env, shell=False,
        )
    except subprocess.TimeoutExpired:
        return {"status": "timeout", "code": None, "text": ""}
    except OSError as exc:
        return {"status": "error", "code": None, "text": f"{type(exc).__name__}: {exc.strerror or exc}"}
    raw = (proc.stdout + b"\n" + proc.stderr)[:OUTPUT_CAP]
    return {"status": "ran", "code": proc.returncode, "text": raw.decode("utf-8", errors="replace")}


def probe_agent(spec: AgentSpec, search_path: str | None, do_help: bool, timeout: float, cwd: str,
                env: dict[str, str]) -> dict:
    result: dict = {
        "id": spec.agent_id, "found": False, "path": None, "version": None, "version_status": None,
        "desktop_app": False, "help_status": "skipped", "flags": {}, "warnings": [], "note": spec.note,
    }
    path = None
    for name in spec.binaries:
        path = shutil.which(name, path=search_path)
        if path:
            break
    if not path:
        return result
    result["found"] = True
    result["path"] = path
    if spec.agent_id == "claude" and looks_like_desktop_app(path):
        result["desktop_app"] = True
        result["warnings"].append(
            "this `claude` is the Claude desktop app, not Claude Code: install Claude Code apart from it "
            "and sign in once in a terminal")
    ver = run_capture([path, "--version"], timeout, cwd, env)
    result["version_status"] = ver["status"]
    if ver["status"] == "ran":
        result["version"] = parse_version(ver["text"])
        if result["version"] is None:
            result["warnings"].append("found, but --version printed no version-looking text")
    elif ver["status"] == "timeout":
        result["warnings"].append("--version timed out")
    else:
        result["warnings"].append(f"--version could not run ({ver['text']})")
    if not do_help or result["desktop_app"]:
        return result
    hlp = run_capture([path, *spec.help_sub, "--help"], timeout, cwd, env)
    if hlp["status"] != "ran":
        result["help_status"] = hlp["status"]
        result["warnings"].append("--help did not complete; flag hints unknown")
        return result
    text = hlp["text"]
    readable = hlp["code"] == 0 or "usage" in text.lower()
    if not readable:
        result["help_status"] = "unreadable"
        result["warnings"].append(f"--help exited {hlp['code']} without a usage text; flag hints unknown")
        return result
    result["help_status"] = "ok"
    result["flags"] = search_flags(text, spec.flags)
    missing = [f for f, ok in result["flags"].items() if not ok]
    if missing:
        result["warnings"].append("not listed in --help here (unconfirmed, may be a hidden flag): " + ", ".join(missing))
    return result


def render_table(results: list[dict]) -> str:
    lines = [f"{'agent':<12} {'status':<10} {'version':<14} path"]
    for r in results:
        status = "found" if r["found"] else "missing"
        if r["desktop_app"]:
            status = "DESKTOP-APP"
        lines.append(f"{r['id']:<12} {status:<10} {(r['version'] or '-'):<14} {r['path'] or '-'}")
        if r["found"] and r["help_status"] == "ok":
            ok = [f for f, v in r["flags"].items() if v]
            bad = [f for f, v in r["flags"].items() if not v]
            lines.append(f"    flags listed: {', '.join(ok) or '-'}")
            if bad:
                lines.append(f"    flags NOT listed (unconfirmed, may be hidden; probe before concluding): {', '.join(bad)}")
        elif r["found"]:
            lines.append(f"    help: {r['help_status']}")
        for w in r["warnings"]:
            lines.append(f"    ! {w}")
        if r["found"] and r["note"]:
            lines.append(f"    note: {r['note']}")
    lines.append("")
    lines.append("Flag hints come from one orchestrator's adapters and are confirmed only for the version "
                 "printed above. Missing agents are not installed here; this script never installs anything.")
    return "\n".join(lines)


def run(agent_ids: list[str] | None, do_help: bool, timeout: float, search_path: str | None = None) -> list[dict]:
    known = {s.agent_id: s for s in SPECS}
    chosen = [known[i] for i in agent_ids] if agent_ids else list(SPECS)
    env = dict(os.environ)
    env["NO_COLOR"] = "1"
    with tempfile.TemporaryDirectory(prefix="check-agents-") as cwd:
        return [probe_agent(spec, search_path, do_help, timeout, cwd, env) for spec in chosen]


def selftest() -> int:
    failures: list[str] = []

    def check(name: str, cond: bool) -> None:
        if not cond:
            failures.append(name)

    ids = [s.agent_id for s in SPECS]
    check("unique spec ids", len(ids) == len(set(ids)))
    check("every spec has flags", all(s.flags for s in SPECS))
    check("known agents present", {"claude", "codex", "opencode", "aider", "copilot", "grok", "kimi"} <= set(ids))
    check("search_flags", search_flags("usage: x --json", ("--json", "--nope")) == {"--json": True, "--nope": False})
    check("desktop windows", looks_like_desktop_app(r"C:\Users\example\AppData\Local\AnthropicClaude\claude.exe"))
    check("desktop windowsapps", looks_like_desktop_app(r"C:\Users\example\AppData\Local\Microsoft\WindowsApps\Claude_pzs8\claude.exe"))
    check("desktop mac", looks_like_desktop_app("/Applications/Claude.app/Contents/MacOS/claude"))
    check("cli not desktop", not looks_like_desktop_app("/usr/local/bin/claude"))
    check("parse_version plain", parse_version("2.1.3 (Claude Code)") == "2.1.3")
    check("parse_version prerelease", parse_version("dsh 0.2.2-rc.1") == "0.2.2-rc.1")
    check("parse_version none", parse_version("no digits here") is None)
    with tempfile.TemporaryDirectory(prefix="check-agents-selftest-") as tmp:
        if os.name == "nt":
            fake = os.path.join(tmp, "fakeagent.cmd")
            body = ('@echo off\r\nif "%~1"=="--version" goto ver\r\necho usage: fakeagent [--json] [--other]\r\n'
                    "exit /b 0\r\n:ver\r\necho fakeagent 1.2.3\r\nexit /b 0\r\n")
            with open(fake, "w", newline="") as fh:
                fh.write(body)
        else:
            fake = os.path.join(tmp, "fakeagent")
            body = ('#!/bin/sh\ncase "$1" in\n  --version) echo "fakeagent 1.2.3";;\n'
                    '  *) echo "usage: fakeagent [--json] [--other]";;\nesac\nexit 0\n')
            with open(fake, "w", newline="\n") as fh:
                fh.write(body)
            os.chmod(fake, 0o755)
        spec = AgentSpec("fake", ("fakeagent",), ("exec",), ("--json", "--missing"))
        env = dict(os.environ)
        res = probe_agent(spec, tmp, True, 10.0, tmp, env)
        check("fake found", res["found"])
        check("fake version", res["version"] == "1.2.3")
        check("fake help ok", res["help_status"] == "ok")
        check("fake flags", res["flags"] == {"--json": True, "--missing": False})
        check("fake warns on missing flag", any("--missing" in w for w in res["warnings"]))
        nohelp = probe_agent(spec, tmp, False, 10.0, tmp, env)
        check("no-help skips help", nohelp["help_status"] == "skipped" and nohelp["flags"] == {})
        absent = probe_agent(AgentSpec("ghost", ("no-such-agent-binary",), (), ("--x",)), tmp, True, 5.0, tmp, env)
        check("missing agent not found", absent["found"] is False and absent["version"] is None)
        check("table renders", "fake" in render_table([res, absent]) and "missing" in render_table([res, absent]))
    slow = run_capture([sys.executable, "-c", "import time; time.sleep(5)"], 1.0, tempfile.gettempdir(), dict(os.environ))
    check("timeout status", slow["status"] == "timeout")
    bad = run_capture(["definitely-not-a-program-xyz"], 1.0, tempfile.gettempdir(), dict(os.environ))
    check("oserror status", bad["status"] == "error")
    if failures:
        print("SELFTEST FAILED: " + ", ".join(failures))
        return 1
    print(f"SELFTEST OK: {len(SPECS)} agent specs, helpers and a fake-agent probe behave as expected")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Detect coding-agent CLIs and headless flag hints (detect and report only).")
    parser.add_argument("--agents", help="comma-separated ids to check (default: all known)")
    parser.add_argument("--require", help="comma-separated ids that must be found and usable; exit 1 otherwise")
    parser.add_argument("--json", action="store_true", help="print JSON instead of a table")
    parser.add_argument("--no-help", action="store_true", help="run --version only, skip --help flag hints")
    parser.add_argument("--timeout", type=float, default=10.0, help="seconds per executed command (default 10)")
    parser.add_argument("--selftest", action="store_true", help="run built-in checks and exit")
    args = parser.parse_args(argv)
    if args.selftest:
        return selftest()
    known = [s.agent_id for s in SPECS]
    wanted = [a.strip() for a in (args.agents or "").split(",") if a.strip()] or None
    required = [a.strip() for a in (args.require or "").split(",") if a.strip()]
    for name in (wanted or []) + required:
        if name not in known:
            print(f"error: unknown agent id {name!r}. Known ids: {', '.join(known)}", file=sys.stderr)
            return 2
    if args.timeout <= 0:
        print("error: --timeout must be greater than 0", file=sys.stderr)
        return 2
    ids = wanted
    if required and wanted:
        ids = sorted(set(wanted) | set(required), key=known.index)
    elif required:
        ids = required
    results = run(ids, not args.no_help, args.timeout)
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(render_table(results))
    by_id = {r["id"]: r for r in results}
    bad = [a for a in required if not by_id[a]["found"] or by_id[a]["desktop_app"]]
    if bad:
        print(f"required agent(s) missing or unusable: {', '.join(bad)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
