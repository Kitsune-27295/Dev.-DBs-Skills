#!/usr/bin/env python3
"""Detect and report the state of a Craft Anything setup. Detects only: never installs, downloads, edits or uses the network.

Run:  python scripts/check_env.py [--json] [--no-exec] [--run-doctor] [--cli PATH] [--timeout SECONDS]
      python scripts/check_env.py --selftest
Standard library only (Python 3.8+). Exit 0 = nothing failed, 1 = a check failed, 2 = bad usage.

What it looks at:
  os          system, release, architecture, Linux distribution, WSL, display variables
  rust        rustc / cargo / rustup versions against the 1.97 floor, host triple, RUSTUP_TOOLCHAIN
  linux libs  the Debian/Ubuntu package list of the verified build recipe (dpkg only)
  cli         craft-anything-cli on PATH, duplicates, `--version`, `doctor --help`
  clients     per agent app: does the config file exist, is there a `craft-anything` entry, does its
              argument list end with `--all-tools` (the setup trap), does it carry `--allow-run`
  keys        names of provider key variables that are set, ai-keys.toml presence and permissions

Executes only the user's own installed programs: `craft-anything-cli --version`, `craft-anything-cli doctor --help`,
`rustc|cargo|rustup --version`, `rustc -vV`, `dpkg-query`. The real `craft-anything-cli doctor` runs only with
--run-doctor, because it starts the MCP server for a self-test and probes the configured AI backends (it can
contact them). --no-exec skips every program and uses file and PATH checks only.

Privacy: config files are parsed in memory and reduced to booleans. No file content, no key value, no
environment value other than RUSTUP_TOOLCHAIN is ever printed. Client config paths are not printed, only client ids.
"""

from __future__ import annotations

import json
import os
import platform
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

RUST_FLOOR = (1, 97)
SERVER_NAME = "craft-anything"
CLI_NAME = "craft-anything-cli"
DEBIAN_PACKAGES = [
    "build-essential", "libxkbcommon-dev", "libxkbcommon-x11-0", "libwayland-dev", "libx11-dev",
    "libxrandr-dev", "libxi-dev", "libgl1-mesa-dev", "libgtk-3-dev",
]
KEY_VARS = [
    "ANTHROPIC_API_KEY", "OPENAI_API_KEY", "OPENROUTER_API_KEY", "GEMINI_API_KEY", "XAI_API_KEY",
    "OPENCODEGO_API_KEY", "OPENCODE_GO_API_KEY", "MOONSHOT_API_KEY",
]
BUILDER_PROGRAMS = [
    "claude", "codex", "copilot", "grok", "gemini", "agy", "opencode", "hermes", "qwen", "goose",
    "maki", "aider", "dsh", "devin", "kimi", "zcode",
]
DESKTOP_CLAUDE_MARKERS = ("anthropicclaude", "claude.app", "windowsapps")

OK, WARN, INFO, FAIL = "ok", "warn", "info", "fail"


class Host:
    """The machine as seen by the checks. Injectable so the selftest never touches the real one."""

    def __init__(self, system, home, env, run, which, release="", machine=""):
        self.system = system          # "Linux" | "Darwin" | "Windows"
        self.home = Path(home)
        self.env = dict(env)
        self.run = run                # run(argv, timeout) -> (returncode, text) or None when it cannot start
        self.which = which            # which(name) -> str | None
        self.release = release
        self.machine = machine

    def var(self, key):
        value = self.env.get(key, "")
        return value if value else None

    def expand(self, value):
        if value == "~":
            return self.home
        if value.startswith(("~/", "~\\")):
            return self.home.joinpath(*[p for p in re.split(r"[\\/]", value[2:]) if p])
        path = Path(value)
        return path if path.is_absolute() else self.home / path

    def xdg_config(self):
        v = self.var("XDG_CONFIG_HOME")
        return self.expand(v) if v else self.home / ".config"

    def app_data(self):
        if self.system == "Windows":
            v = self.var("APPDATA")
            return self.expand(v) if v else self.home / "AppData" / "Roaming"
        if self.system == "Darwin":
            return self.home / "Library" / "Application Support"
        return self.xdg_config()


def real_host():
    if os.name == "nt":
        first, second = "USERPROFILE", "HOME"
    else:
        first, second = "HOME", "USERPROFILE"
    home = os.environ.get(first) or os.environ.get(second) or str(Path.home())

    def run(argv, timeout):
        try:
            done = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, shell=False,
                                  stdin=subprocess.DEVNULL, errors="replace")
        except (OSError, subprocess.TimeoutExpired):
            return None
        return done.returncode, (done.stdout or "") + (done.stderr or "")

    return Host(platform.system(), home, os.environ, run, shutil.which, platform.release(), platform.machine())


# ---------------------------------------------------------------- parsing helpers (pure, tested by --selftest)

def parse_rust_version(text):
    """`rustc 1.100.0 (abc 2026-01-01)` -> (1, 100, 0). None when no version is found."""
    m = re.search(r"\b(\d+)\.(\d+)\.(\d+)\b", text or "")
    return tuple(int(x) for x in m.groups()) if m else None


def at_least(version, floor):
    return version is not None and tuple(version[: len(floor)]) >= tuple(floor)


def strip_jsonc(text):
    """Remove // and /* */ comments and trailing commas outside strings. A leading BOM is dropped."""
    text = text.lstrip("\ufeff")
    out, i, n = [], 0, len(text)
    in_str = False
    while i < n:
        c = text[i]
        if in_str:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(text[i + 1])
                i += 1
            elif c == '"':
                in_str = False
        elif c == '"':
            in_str = True
            out.append(c)
        elif c == "/" and i + 1 < n and text[i + 1] == "/":
            while i < n and text[i] != "\n":
                i += 1
            continue
        elif c == "/" and i + 1 < n and text[i + 1] == "*":
            i += 2
            while i + 1 < n and not (text[i] == "*" and text[i + 1] == "/"):
                i += 1
            i += 2
            continue
        else:
            out.append(c)
        i += 1
    return re.sub(r",(\s*[}\]])", r"\1", "".join(out))


def command_words(entry):
    """The full command line (program + args) of a registration entry, whatever its shape. None if unknown."""
    if not isinstance(entry, dict):
        return None
    cmd = entry.get("command")
    args = entry.get("args")
    words = []
    if isinstance(cmd, list):
        words = [str(x) for x in cmd]
    elif isinstance(cmd, str):
        words = [cmd]
    else:
        return None
    if isinstance(args, list):
        words += [str(x) for x in args]
    return words


def flags_of(words):
    if not words:
        return {"entry": "present", "ends_with_all_tools": None, "allow_run": None}
    return {"entry": "present", "ends_with_all_tools": words[-1] == "--all-tools", "allow_run": "--allow-run" in words}


def json_entry(text, table):
    try:
        data = json.loads(strip_jsonc(text))
    except ValueError:
        return {"entry": "unreadable"}
    node = data
    for key in table:
        node = node.get(key) if isinstance(node, dict) else None
    if not isinstance(node, dict) or SERVER_NAME not in node:
        return {"entry": "absent"}
    words = command_words(node[SERVER_NAME])
    return flags_of(words) if words else {"entry": "present", "ends_with_all_tools": None, "allow_run": None}


def toml_entry(text, table):
    try:
        import tomllib  # Python 3.11+
        data = tomllib.loads(text)
        node = data
        for key in table:
            node = node.get(key) if isinstance(node, dict) else None
        if not isinstance(node, dict) or SERVER_NAME not in node:
            return {"entry": "absent"}
        words = command_words(node[SERVER_NAME])
        return flags_of(words) if words else {"entry": "present", "ends_with_all_tools": None, "allow_run": None}
    except ImportError:
        pass
    except ValueError:
        return {"entry": "unreadable"}
    header = re.compile(r"^\s*\[\s*" + re.escape(".".join(table)) + r"\s*\.\s*\"?" + re.escape(SERVER_NAME) + r"\"?\s*\]\s*$", re.M)
    m = header.search(text)
    if not m:
        return {"entry": "absent"}
    body = text[m.end():]
    nxt = re.search(r"^\s*\[", body, re.M)
    body = body[: nxt.start()] if nxt else body
    am = re.search(r"^\s*args\s*=\s*\[(.*?)\]", body, re.M | re.S)
    if not am:
        return {"entry": "present", "ends_with_all_tools": None, "allow_run": None}
    return flags_of(re.findall(r'"([^"]*)"', am.group(1)))


def yaml_entry(text, table):
    """Best-effort scan of a block-style YAML servers table. Anything unusual is reported as unknown."""
    lines = text.splitlines()
    top = table[0]
    start = next((i for i, ln in enumerate(lines) if re.match(r"^\s*" + re.escape(top) + r"\s*:\s*(#.*)?$", ln)), None)
    if start is None:
        return {"entry": "absent"}
    base = len(lines[start]) - len(lines[start].lstrip())
    name_re = re.compile(r"^(\s+)[\"']?" + re.escape(SERVER_NAME) + r"[\"']?\s*:\s*(#.*)?$")
    for j in range(start + 1, len(lines)):
        ln = lines[j]
        if ln.strip() and not ln.strip().startswith("#") and len(ln) - len(ln.lstrip()) <= base:
            break
        m = name_re.match(ln)
        if not m:
            continue
        indent = len(m.group(1))
        words = []
        for k in range(j + 1, len(lines)):
            body = lines[k]
            if body.strip() and len(body) - len(body.lstrip()) <= indent:
                break
            flow = re.match(r"^\s*args\s*:\s*\[(.*)\]\s*$", body)
            if flow:
                words = [w.strip().strip("\"'") for w in flow.group(1).split(",") if w.strip()]
                break
            if re.match(r"^\s*args\s*:\s*$", body):
                for item in lines[k + 1:]:
                    im = re.match(r"^\s*-\s*(.+?)\s*$", item)
                    if not im:
                        break
                    words.append(im.group(1).strip("\"'"))
                break
        return flags_of(words) if words else {"entry": "present", "ends_with_all_tools": None, "allow_run": None}
    return {"entry": "absent"}


def strict_json_problem(text):
    """Why a strict-JSON client (Pi, ZCode) would reject the file, or None. Names the problem, never shows content."""
    if text.startswith("\ufeff"):
        return "starts with a byte-order mark"
    if not text.strip():
        return "is empty (an empty file is invalid for this client)"
    try:
        json.loads(text)
    except ValueError:
        return "is not strict JSON (comments, a trailing comma or a syntax error)"
    return None


# ---------------------------------------------------------------- the 24 clients (from the setup crate's table)

def client_table(h):
    """id, display, config path (None = unknown), format, servers-table key path."""
    home = h.home
    var = h.var
    ex = h.expand
    claude_dir = ex(var("CLAUDE_CONFIG_DIR")) if var("CLAUDE_CONFIG_DIR") else None
    codex = ex(var("CODEX_HOME")) if var("CODEX_HOME") else home / ".codex"
    gem = ex(var("GEMINI_CLI_HOME")) if var("GEMINI_CLI_HOME") else home
    xdg = h.xdg_config()
    oc_dir = xdg / "opencode"
    if var("OPENCODE_CONFIG"):
        oc = ex(var("OPENCODE_CONFIG"))
    else:
        oc = oc_dir / ("opencode.jsonc" if (oc_dir / "opencode.jsonc").exists() else "opencode.json")
    hermes = ex(var("HERMES_HOME")) if var("HERMES_HOME") else (
        (ex(var("LOCALAPPDATA")) if var("LOCALAPPDATA") else home / "AppData" / "Local") / "hermes" if h.system == "Windows" else home / ".hermes")
    ag = (ex(var("ANTIGRAVITY_HOME")) if var("ANTIGRAVITY_HOME") else home) / ".gemini" / "config"
    grok = ex(var("GROK_HOME")) if var("GROK_HOME") else home / ".grok"
    devin = (h.app_data() if h.system == "Windows" else xdg) / "devin"
    pi = ex(var("PI_CODING_AGENT_DIR")) if var("PI_CODING_AGENT_DIR") else home / ".pi" / "agent"
    kimi = ex(var("KIMI_CODE_HOME")) if var("KIMI_CODE_HOME") else home / ".kimi-code"
    factory = (ex(var("FACTORY_HOME_OVERRIDE")) if var("FACTORY_HOME_OVERRIDE") else home) / ".factory"
    qwen = ex(var("QWEN_HOME")) if var("QWEN_HOME") else home / ".qwen"
    copilot = ex(var("COPILOT_HOME")) if var("COPILOT_HOME") else home / ".copilot"
    qoder = ex(var("QODER_CONFIG_DIR")) if var("QODER_CONFIG_DIR") else home / ".qoder"
    dsh = ex(var("DSH_HOME")) if var("DSH_HOME") else home / ".dsh"
    return [
        ("claude_code", "Claude Code", (claude_dir / ".claude.json") if claude_dir else home / ".claude.json", "jsonc", ["mcpServers"]),
        ("claude_desktop", "Claude Desktop", h.app_data() / "Claude" / "claude_desktop_config.json", "jsonc", ["mcpServers"]),
        ("codex", "Codex", codex / "config.toml", "toml", ["mcp_servers"]),
        ("cursor", "Cursor", home / ".cursor" / "mcp.json", "jsonc", ["mcpServers"]),
        ("gemini_cli", "Gemini CLI", gem / ".gemini" / "settings.json", "jsonc", ["mcpServers"]),
        ("windsurf", "Windsurf", home / ".codeium" / "windsurf" / "mcp_config.json", "jsonc", ["mcpServers"]),
        ("vscode", "VS Code", h.app_data() / "Code" / "User" / "mcp.json", "jsonc", ["servers"]),
        ("opencode", "OpenCode", oc, "jsonc", ["mcp"]),
        ("copilot_cli", "GitHub Copilot CLI", copilot / "mcp-config.json", "jsonc", ["mcpServers"]),
        ("qwen_code", "Qwen Code", qwen / "settings.json", "jsonc", ["mcpServers"]),
        ("hermes", "Hermes", hermes / "config.yaml", "yaml", ["mcp_servers"]),
        ("antigravity", "Antigravity", ag / "mcp_config.json", "jsonc", ["mcpServers"]),
        ("grok_build", "Grok Build", grok / "config.toml", "toml", ["mcp_servers"]),
        ("trae", "Trae", h.app_data() / "Trae" / "User" / "mcp.json", "jsonc", ["mcpServers"]),
        ("qoder", "Qoder", qoder / "settings.json", "jsonc", ["mcpServers"]),
        ("devin", "Devin", devin / "mcp_config.json", "jsonc", ["mcpServers"]),
        ("commandcode", "Command Code", home / ".commandcode" / "mcp.json", "jsonc", ["mcpServers"]),
        ("omp", "OMP", home / ".omp" / "agent" / "mcp.json", "jsonc", ["mcpServers"]),
        ("pi", "Pi", pi / "mcp.json", "strict", ["mcpServers"]),
        ("zcode", "ZCode", home / ".zcode" / "cli" / "config.json", "strict", ["mcp", "servers"]),
        ("kimi_code", "Kimi Code", kimi / "mcp.json", "jsonc", ["mcpServers"]),
        ("factory_droid", "Factory Droid", factory / "mcp.json", "jsonc", ["mcpServers"]),
        ("workbuddy", "WorkBuddy", home / ".workbuddy" / "mcp.json", "jsonc", ["mcpServers"]),
        ("dsh", "DeepSeek harness", dsh / "cordis.patch.yml", "manual", []),
    ]


def scan_client(spec):
    cid, display, path, fmt, table = spec
    rec = {"id": cid, "display": display, "config_exists": False, "entry": "n/a", "ends_with_all_tools": None,
           "allow_run": None, "format_problem": None}
    try:
        exists = path.is_file()
    except OSError:
        exists = False
    rec["config_exists"] = exists
    if not exists or fmt == "manual":
        return rec
    try:
        text = path.read_text(encoding="utf-8", errors="strict")
    except (OSError, UnicodeDecodeError):
        rec["entry"] = "unreadable"
        return rec
    if fmt == "strict":
        rec["format_problem"] = strict_json_problem(text)
    if not text.strip():
        rec["entry"] = "absent"
        return rec
    parsed =json_entry(text, table) if fmt in ("jsonc", "strict") else toml_entry(text, table) if fmt == "toml" else yaml_entry(text, table)
    rec.update(parsed)
    return rec


# ---------------------------------------------------------------- checks

def check_os(h, add):
    release = h.release or ""
    add("os", INFO, "os", f"{h.system} {release} {h.machine}".strip())
    wsl = False
    if h.system == "Linux":
        try:
            wsl = "microsoft" in Path("/proc/version").read_text(errors="replace").lower() or bool(h.var("WSL_DISTRO_NAME"))
        except OSError:
            wsl = bool(h.var("WSL_DISTRO_NAME"))
        try:
            osr = dict(re.findall(r'^(ID|VERSION_ID)=\"?([^\"\n]*)\"?$', Path("/etc/os-release").read_text(errors="replace"), re.M))
            if osr:
                add("os", INFO, "distro", f"{osr.get('ID', '?')} {osr.get('VERSION_ID', '?')} (verified recipe: ubuntu 24.04 and debian 13, not confirmed elsewhere)")
        except OSError:
            pass
        shown = [k for k in ("DISPLAY", "WAYLAND_DISPLAY", "WAYLAND_SOCKET") if h.var(k)]
        if shown:
            add("os", OK, "display", "display variable set: " + ", ".join(shown))
        else:
            add("os", INFO, "display", "no DISPLAY, WAYLAND_DISPLAY or WAYLAND_SOCKET: the desktop app cannot open a window here; the CLI and MCP server do not need one")
    if wsl:
        add("os", WARN, "wsl", "WSL detected: a setup run here configures the Linux home only; Windows-side agent apps read Windows config files. WSL behavior of Craft Anything is not confirmed")
    if h.system == "Windows":
        for prog in ("rc.exe", "cl.exe"):
            add("os", OK if h.which(prog) else INFO, prog, "found on PATH" if h.which(prog) else "not on PATH (only needed to build from source; a Developer prompt puts it there)")


def check_rust(h, add, no_exec):
    floor = ".".join(map(str, RUST_FLOOR))
    for prog in ("rustc", "cargo", "rustup"):
        if not h.which(prog):
            add("rust", WARN if prog != "rustup" else INFO, prog, "not on PATH (needed only to build from source; prebuilt releases do not need it)")
            continue
        if no_exec:
            add("rust", INFO, prog, "found on PATH (not executed: --no-exec)")
            continue
        res = h.run([prog, "--version"], 15)
        ver = parse_rust_version(res[1]) if res else None
        if prog == "rustc":
            if ver is None:
                add("rust", WARN, prog, "found but `--version` gave no parseable version")
            elif at_least(ver, RUST_FLOOR):
                add("rust", OK, prog, ".".join(map(str, ver)) + f" (floor {floor}, edition 2024)")
            else:
                add("rust", WARN, prog, ".".join(map(str, ver)) + f" is below the {floor} floor: run `rustup update`")
        else:
            add("rust", OK if res and res[0] == 0 else WARN, prog, "version " + (".".join(map(str, ver)) if ver else "unknown"))
    if h.var("RUSTUP_TOOLCHAIN"):
        add("rust", INFO, "RUSTUP_TOOLCHAIN", "set to " + h.var("RUSTUP_TOOLCHAIN") + ": it overrides the toolchain rustup would pick")
    if not no_exec and h.which("rustc"):
        res = h.run(["rustc", "-vV"], 15)
        m = re.search(r"^host:\s*(\S+)", res[1], re.M) if res else None
        if m:
            add("rust", INFO, "host-triple", m.group(1))


def check_linux_libs(h, add, no_exec):
    if h.system != "Linux":
        return
    add("libs", OK if h.which("cc") or h.which("gcc") else WARN, "c-compiler", "cc or gcc on PATH" if h.which("cc") or h.which("gcc") else "no C compiler: the link step fails with 'linker cc not found' (install build-essential)")
    if no_exec or not h.which("dpkg-query"):
        add("libs", INFO, "packages", "dpkg-query not used (not Debian/Ubuntu, or --no-exec): verify the build libraries by hand; names differ on other distributions")
        return
    missing = []
    for pkg in DEBIAN_PACKAGES:
        res = h.run(["dpkg-query", "-W", "-f=${Status}", pkg], 15)
        if not res or res[0] != 0 or "install ok installed" not in res[1]:
            missing.append(pkg)
    if missing:
        add("libs", WARN, "packages", "missing for the desktop app build: " + " ".join(missing) + " (the CLI alone may need fewer: not confirmed)")
    else:
        add("libs", OK, "packages", "all " + str(len(DEBIAN_PACKAGES)) + " packages of the verified recipe are installed")


def find_all_on_path(h, name):
    found, seen = [], set()
    exts = [""] + ([e.lower() for e in h.env.get("PATHEXT", ".EXE;.CMD;.BAT").split(";") if e] if h.system == "Windows" else [])
    for d in h.env.get("PATH", "").split(os.pathsep):
        if not d:
            continue
        for ext in exts:
            p = Path(d) / (name + ext)
            try:
                if p.is_file():
                    key = str(p.resolve()).lower()
                    if key not in seen:
                        seen.add(key)
                        found.append(str(p))
            except OSError:
                pass
    return found


def check_cli(h, add, no_exec, run_doctor, cli_path, timeout):
    path = cli_path or h.which(CLI_NAME)
    if not path:
        add("cli", WARN, CLI_NAME, "not found on PATH. Registrations store an absolute path, so an app may still work; install it (see the setup reference) or pass --cli PATH")
        return None
    add("cli", OK, CLI_NAME, "found: " + path)
    dupes = find_all_on_path(h, CLI_NAME) if not cli_path else []
    if len(dupes) > 1:
        add("cli", WARN, "duplicates", f"{len(dupes)} copies on PATH; the first one wins. doctor reports the same")
    if no_exec:
        add("cli", INFO, "exec", "skipped (--no-exec)")
        return path
    res = h.run([path, "--version"], timeout)
    if res is None:
        add("cli", FAIL, "version", "could not run `--version` (not executable, or it timed out)")
        return path
    add("cli", OK if res[0] == 0 else FAIL, "version", (res[1].strip().splitlines() or ["(no output)"])[0][:120] + ("" if res[0] == 0 else f" (exit {res[0]})"))
    res = h.run([path, "doctor", "--help"], timeout)
    add("cli", OK if res and res[0] == 0 else WARN, "doctor-available", "`doctor --help` works" if res and res[0] == 0 else "`doctor --help` failed: this build may predate doctor; probe `--help`")
    if run_doctor:
        res = h.run([path, "doctor"], max(timeout, 90))
        if res is None:
            add("cli", FAIL, "doctor", "timed out or could not start")
        else:
            lines = res[1].splitlines()
            problems = [ln.strip()[:200] for ln in lines if re.match(r"^\s*\[(warn|FAIL)\]", ln)]
            tail = next((ln.strip() for ln in reversed(lines) if ln.strip()), "(no output)")
            add("cli", OK if res[0] == 0 else FAIL, "doctor", f"exit {res[0]}: {tail[:120]}")
            for ln in problems[:10]:
                add("cli", WARN, "doctor-line", ln)
    else:
        add("cli", INFO, "doctor", "not run (it starts the MCP server self-test and probes AI backends); add --run-doctor to run it")
    return path


def check_clients(h, add):
    recs = [scan_client(s) for s in client_table(h)]
    present = [r for r in recs if r["config_exists"]]
    add("clients", INFO, "config-files", f"{len(present)} of {len(recs)} known client config files exist: " + (", ".join(r["id"] for r in present) or "none"))
    for r in present:
        cid = r["id"]
        if r["format_problem"]:
            add("clients", WARN, cid, "config " + r["format_problem"] + ": setup will be blocked for this client until it is fixed by hand")
        if r["entry"] == "absent":
            add("clients", INFO, cid, "no craft-anything entry")
        elif r["entry"] == "unreadable":
            add("clients", WARN, cid, "config could not be parsed here (setup would report it blocked); content not shown")
        elif r["entry"] == "present":
            if r["ends_with_all_tools"]:
                add("clients", WARN, cid, "entry ends with --all-tools: do NOT run `setup --yes` for this client, it rewrites the plain `mcp` command and drops it")
            elif r["ends_with_all_tools"] is False:
                add("clients", OK, cid, "entry present, plain command (setup will not drop anything)")
            else:
                add("clients", INFO, cid, "entry present, arguments could not be read")
            if r["allow_run"]:
                add("clients", WARN, cid, "entry carries --allow-run: every tool that runs code or changes a device is allowed without asking")
    return recs


def config_dir_candidates(h, cli_path):
    cands = []
    if h.var("CRAFT_ANYTHING_CONFIG_DIR"):
        cands.append(("CRAFT_ANYTHING_CONFIG_DIR", h.expand(h.var("CRAFT_ANYTHING_CONFIG_DIR"))))
    if cli_path:
        try:
            exe_dir = Path(cli_path).resolve().parent
            if (exe_dir / "portable.txt").exists():
                cands.append(("portable.txt", exe_dir / "CraftAnythingData"))
        except OSError:
            pass
    cands.append(("platform default", h.app_data() / "craft-anything"))
    return cands


def check_keys(h, add, cli_path):
    names = [k for k in KEY_VARS if h.var(k)]
    add("keys", INFO, "env-vars", "set: " + (", ".join(names) if names else "none") + " (names only; the OS keychain is not checked here)")
    if h.var("CRAFT_ANYTHING_NO_KEYCHAIN"):
        add("keys", INFO, "keychain", "CRAFT_ANYTHING_NO_KEYCHAIN is set: the keychain is skipped, keys fall back to the file or the environment")
    source, directory = config_dir_candidates(h, cli_path)[0]
    for source, directory in config_dir_candidates(h, cli_path):
        if (directory / "config.toml").exists() or (directory / "ai-keys.toml").exists() or source != "platform default":
            break
    add("keys", INFO, "config-dir", f"resolved from {source}; config.toml {'exists' if (directory / 'config.toml').exists() else 'not found'}")
    if (directory / "config.toml.broken").exists():
        add("keys", WARN, "config.toml.broken", "exists: the app set aside an unreadable config.toml")
    keyfile = directory / "ai-keys.toml"
    if keyfile.exists():
        mode_note = ""
        level = INFO
        if h.system != "Windows":
            try:
                mode = stat.S_IMODE(keyfile.stat().st_mode)
                if mode & 0o077:
                    level, mode_note = WARN, f" with mode {mode:o}: it should be 0600"
                else:
                    mode_note = " with mode 0600"
            except OSError:
                pass
        add("keys", level, "ai-keys.toml", "exists (the file store is the fallback after the keychain)" + mode_note)
    else:
        add("keys", INFO, "ai-keys.toml", "not present")


def check_builders(h, add):
    found = []
    for prog in BUILDER_PROGRAMS:
        p = h.which(prog)
        if p:
            found.append(prog)
            if prog == "claude" and any(m in p.lower().replace("\\", "/").replace("/", "") for m in DESKTOP_CLAUDE_MARKERS):
                add("builders", WARN, "claude", "the `claude` on PATH looks like the Claude desktop app, which cannot build; install Claude Code separately")
    add("builders", INFO, "agent-programs", "on PATH: " + (", ".join(found) if found else "none") + " (sign-in is not checked; run the agent once in a terminal)")


def collect(h, no_exec=False, run_doctor=False, cli_path=None, timeout=20):
    rows = []

    def add(section, status, name, message):
        rows.append({"section": section, "status": status, "name": name, "message": message})

    check_os(h, add)
    check_rust(h, add, no_exec)
    check_linux_libs(h, add, no_exec)
    cli = check_cli(h, add, no_exec, run_doctor, cli_path, timeout)
    check_clients(h, add)
    check_keys(h, add, cli)
    check_builders(h, add)
    return rows


def render(rows):
    tag = {OK: "[ok]  ", WARN: "[warn]", INFO: "[info]", FAIL: "[FAIL]"}
    out, last = [], None
    for r in rows:
        if r["section"] != last:
            out.append(f"\n== {r['section']}")
            last = r["section"]
        out.append(f"{tag[r['status']]} {r['name']}: {r['message']}")
    counts = {s: sum(1 for r in rows if r["status"] == s) for s in (OK, WARN, INFO, FAIL)}
    out.append(f"\nsummary: {counts[OK]} ok, {counts[WARN]} warn, {counts[FAIL]} fail, {counts[INFO]} info. This script only detects; it changed nothing.")
    return "\n".join(out).lstrip("\n")


# ---------------------------------------------------------------- selftest

def selftest():
    errors = []

    def check(cond, label):
        if not cond:
            errors.append(label)

    check(parse_rust_version("rustc 1.100.0 (abcdef 2026-11-01)") == (1, 100, 0), "parse rustc version")
    check(parse_rust_version("no digits") is None, "parse none")
    check(at_least((1, 97, 0), RUST_FLOOR) and at_least((1, 100, 0), RUST_FLOOR) and not at_least((1, 96, 9), RUST_FLOOR), "version floor")
    check(not at_least(None, RUST_FLOOR), "none below floor")

    jsonc = '{\n // note\n "mcpServers": {"craft-anything": {"command": "C:\\\\x\\\\craft-anything-cli.exe", "args": ["mcp", "--all-tools",],}, /* c */ "other": {"command": "x"},},\n}'
    r = json_entry(jsonc, ["mcpServers"])
    check(r["entry"] == "present" and r["ends_with_all_tools"] is True and r["allow_run"] is False, "jsonc all-tools detected")
    r = json_entry('{"mcpServers": {"craft-anything": {"command": "c", "args": ["mcp"]}}}', ["mcpServers"])
    check(r["ends_with_all_tools"] is False, "plain entry not flagged")
    r = json_entry('{"mcpServers": {"craft-anything": {"command": "c", "args": ["mcp", "--allow-run"]}}}', ["mcpServers"])
    check(r["allow_run"] is True and r["ends_with_all_tools"] is False, "allow-run detected")
    r = json_entry('{"mcp": {"craft-anything": {"type": "local", "command": ["c", "mcp", "--all-tools"], "enabled": true}}}', ["mcp"])
    check(r["ends_with_all_tools"] is True, "opencode array command")
    check(json_entry('{"mcp": {"servers": {"x": {}}}}', ["mcp", "servers"])["entry"] == "absent", "nested table absent")
    check(json_entry("{not json", ["mcpServers"])["entry"] == "unreadable", "unreadable json")
    check(strip_jsonc('{"u": "http://a//b"} // tail') == '{"u": "http://a//b"} ', "comment markers inside strings are kept")

    toml = '[mcp_servers.craft-anything]\ncommand = "c"\nargs = ["mcp", "--all-tools"]\nstartup_timeout_sec = 30\n[mcp_servers.other]\nargs = ["x"]\n'
    check(toml_entry(toml, ["mcp_servers"])["ends_with_all_tools"] is True, "toml all-tools")
    check(toml_entry('[mcp_servers.other]\nargs = ["x"]\n', ["mcp_servers"])["entry"] == "absent", "toml absent")

    yaml_flow = "mcp_servers:\n  craft-anything:\n    command: c\n    args: [mcp, --all-tools]\n    enabled: true\nother: 1\n"
    yaml_block = "mcp_servers:\n  craft-anything:\n    command: c\n    args:\n      - mcp\n    enabled: true\n"
    check(yaml_entry(yaml_flow, ["mcp_servers"])["ends_with_all_tools"] is True, "yaml flow args")
    check(yaml_entry(yaml_block, ["mcp_servers"])["ends_with_all_tools"] is False, "yaml block args")
    check(yaml_entry("mcp_servers:\n  other:\n    command: x\n", ["mcp_servers"])["entry"] == "absent", "yaml absent")

    check(scan_client(("vscode", "VS Code", Path(tempfile.gettempdir()) / "check-env-missing-file.json", "jsonc", ["servers"]))["entry"] == "n/a", "missing file reports n/a")
    check(strict_json_problem("") is not None and strict_json_problem("\ufeff{}") is not None, "strict: empty and BOM")
    check(strict_json_problem('{"a": 1,}') is not None and strict_json_problem("{}") is None, "strict: trailing comma and valid")

    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp) / "home"
        (home / ".cursor").mkdir(parents=True)
        (home / ".codex").mkdir()
        (home / ".pi" / "agent").mkdir(parents=True)
        secret = "SECRET-TOKEN-123456"
        (home / ".cursor" / "mcp.json").write_text(
            '{"mcpServers": {"craft-anything": {"command": "/opt/craft-anything-cli", "args": ["mcp", "--all-tools"], "env": {"K": "%s"}}}}' % secret, encoding="utf-8")
        (home / ".codex" / "config.toml").write_text('[mcp_servers.craft-anything]\ncommand = "c"\nargs = ["mcp"]\n', encoding="utf-8")
        (home / ".pi" / "agent" / "mcp.json").write_text("", encoding="utf-8")
        cfg = home / ".config" / "craft-anything"
        cfg.mkdir(parents=True)
        (cfg / "ai-keys.toml").write_text('"Claude" = "%s"\n' % secret, encoding="utf-8")
        if os.name != "nt":
            os.chmod(cfg / "ai-keys.toml", 0o644)

        calls = []

        def fake_run(argv, timeout):
            calls.append(list(argv))
            if argv[-1] == "--version":
                return 0, "craft-anything-cli 0.7.0\n" if "craft" in argv[0] else "rustc 1.100.0 (abc 2026-01-01)\n"
            if argv[-1] == "--help":
                return 0, "usage"
            if argv[-1] == "doctor":
                return 1, "[ok] binary: fine\n[FAIL] mcp:self-test: no answer\nproblems found\n"
            return 0, ""

        which_map = {"craft-anything-cli": "/opt/craft-anything-cli", "rustc": "/usr/bin/rustc", "cargo": "/usr/bin/cargo", "claude": "/usr/bin/claude"}
        env = {"PATH": "", "ANTHROPIC_API_KEY": secret, "XDG_CONFIG_HOME": str(home / ".config")}
        host = Host("Linux", home, env, fake_run, which_map.get, "6.1", "x86_64")
        rows = collect(host, no_exec=False, run_doctor=True)
        text = render(rows)
        check(secret not in text, "no secret or file content leaks into the report")
        check(str(home) not in text, "no config path leaks into the report")
        by = {(r["section"], r["name"]): r for r in rows}
        check(by[("clients", "cursor")]["status"] == WARN and "all-tools" in by[("clients", "cursor")]["message"], "trap flagged for cursor")
        check(by[("clients", "codex")]["status"] == OK, "plain codex entry ok")
        check(any(r["name"] == "pi" and r["status"] == WARN for r in rows), "empty strict-JSON file flagged for pi")
        check(by[("keys", "env-vars")]["message"].startswith("set: ANTHROPIC_API_KEY"), "key variable names listed")
        if os.name != "nt":
            check(by[("keys", "ai-keys.toml")]["status"] == WARN, "loose key file mode flagged")
        check(by[("cli", "version")]["status"] == OK and by[("cli", "doctor")]["status"] == FAIL, "cli version ok, failing doctor reported")
        check(any(c[-1] == "doctor" and c[1:] == ["doctor"] for c in calls), "doctor ran only because --run-doctor was given")
        calls.clear()
        rows2 = collect(host, no_exec=False, run_doctor=False)
        check(not any(c[1:] == ["doctor"] for c in calls), "doctor not run by default")
        calls.clear()
        collect(host, no_exec=True)
        check(not calls, "--no-exec runs no program")
        check(render(rows2).count("== ") >= 6, "report has sections")

    if errors:
        for e in errors:
            print("SELFTEST FAIL:", e, file=sys.stderr)
        return 1
    print("check_env --selftest: OK")
    return 0


def main(argv):
    if argv == ["--selftest"]:
        return selftest()
    as_json, no_exec, run_doctor, cli_path, timeout = False, False, False, None, 20
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--json":
            as_json = True
        elif a == "--no-exec":
            no_exec = True
        elif a == "--run-doctor":
            run_doctor = True
        elif a in ("--cli", "--timeout") and i + 1 < len(argv):
            i += 1
            if a == "--cli":
                cli_path = argv[i]
            else:
                try:
                    timeout = int(argv[i])
                except ValueError:
                    print("error: --timeout needs a whole number of seconds", file=sys.stderr)
                    return 2
        else:
            print("usage: check_env.py [--json] [--no-exec] [--run-doctor] [--cli PATH] [--timeout SECONDS] | --selftest", file=sys.stderr)
            return 2
        i += 1
    if run_doctor and no_exec:
        print("error: --run-doctor and --no-exec contradict each other", file=sys.stderr)
        return 2
    rows = collect(real_host(), no_exec, run_doctor, cli_path, timeout)
    print(json.dumps(rows, indent=2) if as_json else render(rows))
    return 1 if any(r["status"] == FAIL for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
