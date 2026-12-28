#!/usr/bin/env python3
"""Read-only environment report for REA (the rea-agents MCP server and `rea` CLI).

Run: python scripts/check_env.py [--json] [--no-exec] [--timeout SECONDS]
     python scripts/check_env.py --selftest

It only DETECTS and REPORTS. It never installs, downloads, edits a config file or
opens the network. Unless --no-exec is given it runs a few version probes
(`node --version`, `rea --version --json`, `java -version`). Environment variable
VALUES are never printed, only the variable names. Standard library only.

Exit code: 0 = no blocking gap, 1 = at least one blocking gap, 2 = bad usage.
"""

from __future__ import annotations

import argparse
import json
import ntpath
import os
import platform
import posixpath
import re
import subprocess
import sys
import tempfile
from pathlib import Path

NODE_RULES = "22.x >= 22.23.4, 24.x >= 24.22.1, or >= 26.12.1 (23, 25 and older 26.x are not supported)"

# Keys `rea.json` accepts (REA 7.1.0 source). Any other key makes REA refuse the file.
REA_JSON_KEYS = (
    "GHIDRA_INSTALL_DIR",
    "JAVA_HOME",
    "REA_IDA_MCP_CONFIG",
    "REA_JADX_MCP_JAR",
    "REA_GHIDRA_NATIVEAOT_JAR",
    "REA_ILSPY_CMD_PATH",
    "HOPPER_LAUNCHER_PATH",
    "REA_WABT_BIN_DIRECTORY",
    "REA_KUNA_COMMAND",
)

# name -> kind. "path" = must be an absolute path that should exist.
PROVIDER_VARS = {
    "REA_ANALYSIS_PROVIDER": "value",
    "GHIDRA_INSTALL_DIR": "path",
    "JAVA_HOME": "path",
    "HOPPER_LAUNCHER_PATH": "path",
    "REA_IDA_MCP_CONFIG": "path",
    "REA_JEB_MCP_URL": "value",
    "REA_KUNA_COMMAND": "path",
    "REA_JADX_MCP_JAR": "path",
    "REA_APKTOOL_COMMAND": "path",
    "REA_ADB_PATH": "path",
    "REA_GDB_COMMAND": "path",
    "REA_RIZIN_COMMAND": "path",
    "REA_OBJDUMP_COMMAND": "path",
    "REA_TSHARK_COMMAND": "path",
    "REA_BROWSER_EXECUTABLE": "path",
    "REA_WABT_BIN_DIRECTORY": "path",
    "REA_PWNTOOLS_PYTHON": "path",
    "REA_MCP_TOOL_FAMILIES": "value",
    "REA_MCP_TOOL_CATALOG_PROFILE": "value",
}

OPTIONAL_TOOLS = ("adb", "apktool", "gdb", "rizin", "objdump", "tshark", "docker", "wsl")

DECOMPILER_DIRS = {
    ("linux", "x86_64"): "linux_x86_64",
    ("linux", "arm64"): "linux_arm_64",
    ("darwin", "x86_64"): "mac_x86_64",
    ("darwin", "arm64"): "mac_arm_64",
    ("windows", "x86_64"): "win_x86_64",
}


# ---------------------------------------------------------------- pure helpers


def norm_os(system: str) -> str:
    s = system.lower()
    if s.startswith("win"):
        return "windows"
    if s == "darwin":
        return "darwin"
    return "linux" if s == "linux" else s


def norm_arch(machine: str) -> str:
    m = machine.lower()
    if m in ("amd64", "x86_64", "x64"):
        return "x86_64"
    if m in ("arm64", "aarch64"):
        return "arm64"
    return m


def parse_version(text: str):
    """Return (major, minor, patch, prerelease_flag) or None."""
    m = re.match(r"^v?(\d+)\.(\d+)\.(\d+)(.*)$", text.strip())
    if not m:
        return None
    return int(m.group(1)), int(m.group(2)), int(m.group(3)), bool(m.group(4).strip())


def classify_node(version: str):
    """Return (ok, reason) for a `node --version` string."""
    parsed = parse_version(version)
    if parsed is None:
        return False, "could not read a version from %r" % version.strip()
    major, minor, patch, pre = parsed
    if pre:
        return False, "pre-release builds are not supported"
    triple = (major, minor, patch)
    if major == 22 and triple >= (22, 23, 4):
        return True, "22.x in range"
    if major == 24 and triple >= (24, 22, 1):
        return True, "24.x in range"
    if major >= 26 and triple >= (26, 12, 1):
        return True, ">= 26.12.1 in range"
    return False, "outside the accepted ranges (%s)" % NODE_RULES


def sqlite_capable(version: str) -> bool:
    parsed = parse_version(version)
    if parsed is None or parsed[3]:
        return False
    triple = parsed[:3]
    return (parsed[0] == 24 and triple >= (24, 22, 1)) or (parsed[0] >= 26 and triple >= (26, 12, 1))


def is_absolute(value: str, platform_name: str) -> bool:
    if platform_name == "windows":
        return bool(re.match(r"^[A-Za-z]:[\\/]", value)) or value.startswith("\\\\")
    return value.startswith("/")


def home_directory(env, platform_name: str) -> str:
    def nonempty(name):
        v = env.get(name, "")
        return v if v else None

    if platform_name != "windows":
        return nonempty("HOME") or nonempty("USERPROFILE") or os.path.expanduser("~")
    profile = nonempty("USERPROFILE")
    if profile:
        return profile
    drive, hpath = nonempty("HOMEDRIVE"), nonempty("HOMEPATH")
    if drive and hpath:
        return drive + hpath
    return nonempty("HOME") or os.path.expanduser("~")


def rea_json_path(env, platform_name: str) -> str:
    """`<root>/rea/rea.json`; root = XDG_CONFIG_HOME when absolute, else <home>/.config."""
    pathmod = ntpath if platform_name == "windows" else posixpath
    xdg = env.get("XDG_CONFIG_HOME", "")
    root = xdg if xdg and is_absolute(xdg, platform_name) else pathmod.join(home_directory(env, platform_name), ".config")
    return pathmod.join(root, "rea", "rea.json")


def read_rea_json(path: str):
    """Inspect rea.json: key NAMES only, never values."""
    info = {"exists": False}
    p = Path(path)
    if not p.is_file():
        return info
    info["exists"] = True
    try:
        data = json.loads(p.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        info["error"] = "not readable as JSON (%s)" % exc.__class__.__name__
        return info
    if not isinstance(data, dict):
        info["error"] = "top level is not a JSON object"
        return info
    info["known_keys"] = sorted(k for k in data if k in REA_JSON_KEYS)
    info["unknown_keys"] = sorted(k for k in data if k not in REA_JSON_KEYS)
    info["bad_values"] = sorted(k for k, v in data.items() if not isinstance(v, str) or not v.strip())
    info["_values"] = {k: v for k, v in data.items() if isinstance(v, str)}
    return info


def find_executable(name, env, platform_name: str):
    """Search PATH only (never the current directory)."""
    pathmod = ntpath if platform_name == "windows" else posixpath
    sep = ";" if platform_name == "windows" else ":"
    dirs = [d for d in env.get("PATH", "").split(sep) if d]
    exts = [""]
    if platform_name == "windows":
        exts = [e for e in env.get("PATHEXT", ".COM;.EXE;.BAT;.CMD").split(";") if e] + [""]
        if os.path.splitext(name)[1]:
            exts = [""]
    for d in dirs:
        for ext in exts:
            cand = pathmod.join(d, name + ext)
            if os.path.isfile(cand) and (platform_name == "windows" or os.access(cand, os.X_OK)):
                return cand
    return None


def detect_wsl(proc_version_text: str, env) -> bool:
    return "microsoft" in proc_version_text.lower() or bool(env.get("WSL_DISTRO_NAME"))


def read_properties(path: Path):
    out = {}
    try:
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                out[k.strip()] = v.strip()
    except OSError:
        pass
    return out


def inspect_ghidra(install_dir: str, os_name: str, arch: str):
    """Look at a Ghidra install directory. Returns a dict of findings (no env values)."""
    root = Path(install_dir)
    res = {"exists": root.is_dir()}
    if not res["exists"]:
        return res
    win = os_name == "windows"
    res["launcher"] = any((root / n).is_file() for n in (("ghidraRun.bat",) if win else ("ghidraRun",)))
    res["headless"] = (root / "support" / ("analyzeHeadless.bat" if win else "analyzeHeadless")).is_file()
    props = read_properties(root / "Ghidra" / "application.properties")
    res["version"] = props.get("application.version")
    res["java_min"] = props.get("application.java.min")
    res["java_max"] = props.get("application.java.max")
    v = parse_version((res["version"] or "") + ".0") if res["version"] else None
    if v is None:
        res["version_verdict"] = "version not readable (Ghidra/application.properties missing?)"
    elif v[0] == 12 and v[1] >= 2:
        res["version_verdict"] = "accepted by REA (12.x with minor >= 2)"
    elif v[0] == 12:
        res["version_verdict"] = "REJECTED by REA (12.1 and older 12.x lack an API REA calls)"
    elif v[0] > 12:
        res["version_verdict"] = "newer than the verified 12.2; not confirmed, run rea doctor --provider ghidra"
    else:
        res["version_verdict"] = "REJECTED by REA (older than 12.2)"
    dirname = DECOMPILER_DIRS.get((os_name, arch))
    res["decompiler_dir"] = dirname
    if dirname:
        exe = "decompile.exe" if win else "decompile"
        base = root / "Ghidra" / "Features" / "Decompiler"
        res["native_decompiler"] = any((base / sub / "os" / dirname / exe).is_file() for sub in ("", "build"))
    else:
        res["native_decompiler"] = None
    return res


def java_major(text: str):
    m = re.search(r'version "(\d+)(?:\.(\d+))?', text) or re.search(r"openjdk (\d+)", text)
    if not m:
        return None
    major = int(m.group(1))
    if major == 1 and m.group(2):
        return int(m.group(2))
    return major


# ---------------------------------------------------------------- probes


def run_probe(args, timeout):
    try:
        cp = subprocess.run(
            args,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
            cwd=tempfile.gettempdir(),
            shell=False,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return None, "probe failed to run (%s)" % exc.__class__.__name__
    out = (cp.stdout or b"").decode("utf-8", "replace").strip()
    err = (cp.stderr or b"").decode("utf-8", "replace").strip()
    return cp.returncode, out if out else err


def collect(env, os_name, arch, execute, timeout):
    """Build the report dict. `env` is a mapping; nothing here mutates the machine."""
    rep = {"gaps": []}

    def gap(level, text, nxt):
        rep["gaps"].append({"level": level, "text": text, "next": nxt})

    wsl = False
    if os_name == "linux":
        try:
            wsl = detect_wsl(Path("/proc/version").read_text(errors="replace"), env)
        except OSError:
            wsl = detect_wsl("", env)
    rep["host"] = {"os": os_name, "arch": arch, "wsl": wsl, "python": platform.python_version()}
    if os_name == "windows" and arch != "x86_64":
        gap("WARN", "Windows on %s: REA's native Windows helper needs an x64 Node.js." % arch,
            "Install an x64 Node.js, or run everything inside WSL2.")
    if wsl:
        rep["host"]["note"] = "Inside WSL: use Linux paths and a Linux Node.js; do not point REA_* variables at C:\\ paths."

    # Node
    node_path = find_executable("node", env, os_name)
    node = {"path_found": bool(node_path)}
    node_version = None
    if not node_path:
        gap("BLOCKER", "Node.js was not found on PATH.",
            "Install Node.js (%s), then reopen the terminal. See references/install-and-verify.md." % NODE_RULES)
    elif execute:
        rc, out = run_probe([node_path, "--version"], timeout)
        if rc == 0:
            node_version = out.splitlines()[0]
            ok, why = classify_node(node_version)
            node.update({"version": node_version, "supported": ok, "reason": why, "sqlite_tools": sqlite_capable(node_version)})
            if not ok:
                gap("BLOCKER", "Node.js %s: %s." % (node_version, why),
                    "Install a supported Node.js (macOS 12-13.4 must use 22.x). Never edit REA to bypass the engines check.")
            elif not node["sqlite_tools"]:
                gap("INFO", "Node.js %s cannot run inspect_sqlite_database (needs 24.22.1+ or 26.12.1+)." % node_version,
                    "Only matters for SQLite targets.")
            rc2, out2 = run_probe([node_path, "-p", "process.platform + ' ' + process.arch"], timeout)
            if rc2 == 0:
                node["platform_arch"] = out2.splitlines()[0]
                if os_name == "windows" and not out2.startswith("win32 x64"):
                    gap("WARN", "Node.js reports %s; REA's Windows controls need x64." % out2.splitlines()[0],
                        "Install the x64 build of Node.js.")
        else:
            node["error"] = out
            gap("BLOCKER", "`node --version` failed (%s)." % out, "Reinstall Node.js; check that the node on PATH runs.")
    rep["node"] = node
    npm_path = find_executable("npm", env, os_name)
    rep["npm_found"] = bool(npm_path)
    if node_path and not npm_path:
        gap("WARN", "npm was not found on PATH (it normally ships with Node.js).",
            "Reinstall Node.js, or use Bun only if you accept an unverified runtime.")

    # rea
    rea_path = find_executable("rea", env, os_name)
    rea = {"path_found": bool(rea_path)}
    if not rea_path:
        gap("WARN", "`rea` is not on PATH (fine if you only use npx, but registrations are more stable with a global install).",
            "npm install --global rea-agents   (Windows PowerShell blocked? use npm.cmd) , then reopen the terminal.")
    elif execute:
        rc, out = run_probe([rea_path, "--version", "--json"], timeout)
        parsed = None
        if rc == 0:
            try:
                parsed = json.loads(out)
            except ValueError:
                parsed = None
        if isinstance(parsed, dict):
            rea["version"] = parsed.get("version")
            sr = parsed.get("supported_runtime")
            if isinstance(sr, dict):
                rea["runtime_supported"] = sr.get("satisfied")
                if sr.get("satisfied") is False:
                    gap("BLOCKER", "rea reports its runtime is not in the supported range.",
                        "Switch to a supported Node.js and reopen the terminal.")
        else:
            rc2, out2 = run_probe([rea_path, "--version"], timeout)
            if rc2 == 0:
                rea["version"] = out2.splitlines()[0] if out2 else None
            else:
                rea["error"] = out2
                gap("WARN", "`rea --version` failed (%s)." % out2, "Reinstall: npm install --global rea-agents")
    rep["rea"] = rea

    # rea.json
    cfg_path = rea_json_path(env, os_name)
    cfg = read_rea_json(cfg_path)
    values = cfg.pop("_values", {})
    cfg["location_rule"] = "XDG_CONFIG_HOME (if absolute) else <home>/.config, then rea/rea.json"
    rep["rea_json"] = cfg
    if cfg.get("error"):
        gap("WARN", "rea.json exists but is %s." % cfg["error"], "Run: rea config   (lists effective settings); repair or remove the file.")
    if cfg.get("unknown_keys"):
        gap("WARN", "rea.json has keys REA does not accept: %s." % ", ".join(cfg["unknown_keys"]),
            "Remove them; run `rea config --help` for the accepted names.")
    if cfg.get("bad_values"):
        gap("WARN", "rea.json has empty or non-string values for: %s." % ", ".join(cfg["bad_values"]), "Fix with rea config --set NAME=VALUE")

    # provider variables: names only
    set_names, problems = [], []
    for name, kind in PROVIDER_VARS.items():
        val = env.get(name)
        src = "env"
        if not val and name in values:
            val, src = values[name], "rea.json"
        if not val:
            continue
        entry = {"name": name, "source": src}
        if kind == "path" and not val.startswith("-"):
            entry["absolute"] = is_absolute(val, os_name)
            entry["exists"] = os.path.exists(val) if entry["absolute"] else None
            if not entry["absolute"]:
                problems.append(name)
                gap("WARN", "%s is set but is not an absolute path; REA refuses relative paths." % name,
                    "Set it to an absolute path (rea config --set %s=<absolute path>)." % name)
            elif not entry["exists"]:
                problems.append(name)
                gap("WARN", "%s is set but the path does not exist on this machine." % name,
                    "Fix the path or unset it; check it is a path of THIS OS (not C:\\ inside WSL)." )
        set_names.append(entry)
    rep["provider_vars_set"] = set_names
    if env.get("REA_LOG_LEVEL") and env["REA_LOG_LEVEL"] not in ("trace", "debug", "info", "warn", "error", "fatal", "silent"):
        gap("BLOCKER", "REA_LOG_LEVEL has an invalid value; every REA command refuses to start with it.",
            "Unset REA_LOG_LEVEL or set one of trace, debug, info, warn, error, fatal, silent.")

    # Ghidra + Java
    gdir = env.get("GHIDRA_INSTALL_DIR") or values.get("GHIDRA_INSTALL_DIR")
    if gdir and is_absolute(gdir, os_name):
        g = inspect_ghidra(gdir, os_name, arch)
        rep["ghidra"] = g
        if not g.get("exists"):
            pass  # already reported as a missing path
        else:
            if not g.get("headless"):
                gap("WARN", "GHIDRA_INSTALL_DIR has no support/analyzeHeadless; it is not a Ghidra release folder.",
                    "Point it at the folder that holds ghidraRun (the extracted *_PUBLIC release, not the source archive).")
            if "REJECTED" in (g.get("version_verdict") or ""):
                gap("WARN", "Ghidra %s: %s." % (g.get("version"), g["version_verdict"]), "Install Ghidra 12.2 or newer 12.x.")
            if g.get("native_decompiler") is False:
                gap("WARN", "Ghidra has no native decompiler for this host (%s)." % g.get("decompiler_dir"),
                    "macOS and Linux arm64 releases do not ship it; see references/providers.md (Ghidra) for the build recipe.")
    elif not gdir:
        rep["ghidra"] = {"configured": False}
    jh = env.get("JAVA_HOME") or values.get("JAVA_HOME")
    java = {"java_home_set": bool(jh)}
    java_exe = None
    exe = "java.exe" if os_name == "windows" else "java"
    if jh and is_absolute(jh, os_name):
        cand = os.path.join(jh, "bin", exe)
        java["java_home_has_java"] = os.path.isfile(cand)
        java["java_home_has_javac"] = os.path.isfile(os.path.join(jh, "bin", "javac.exe" if os_name == "windows" else "javac"))
        if java["java_home_has_java"]:
            java_exe = cand
        else:
            gap("WARN", "JAVA_HOME has no bin/%s." % exe, "Point JAVA_HOME at a full JDK folder (the one that contains bin/java).")
        if java["java_home_has_java"] and not java["java_home_has_javac"]:
            gap("WARN", "JAVA_HOME has java but no javac: it looks like a JRE. Ghidra and JADX need a full JDK.", "Install a full JDK.")
    else:
        java_exe = find_executable("java", env, os_name)
        java["path_java_found"] = bool(java_exe)
    if java_exe and execute:
        rc, out = run_probe([java_exe, "-version"], timeout)
        if rc == 0:
            major = java_major(out)
            java["major"] = major
            need = (rep.get("ghidra") or {}).get("java_min")
            if major and need and need.isdigit() and major < int(need):
                gap("WARN", "Java %d is older than the %s this Ghidra declares." % (major, need), "Install a newer full JDK and set JAVA_HOME.")
            if major and major < 17:
                needed = bool(gdir or env.get("REA_JADX_MCP_JAR") or values.get("REA_JADX_MCP_JAR"))
                gap("WARN" if needed else "INFO", "Java %d is older than 17 (Ghidra 12.2 and JADX need a full JDK; Ghidra 12.2 declares 25)." % major,
                    "Install a newer full JDK and set JAVA_HOME, only if you use Ghidra or JADX.")
    elif (gdir or env.get("REA_JADX_MCP_JAR")) and not java_exe:
        gap("WARN", "Ghidra or JADX is configured but no Java was found.", "Install a full 64-bit JDK and set JAVA_HOME.")
    rep["java"] = java

    # optional tools on PATH (presence only)
    rep["optional_tools"] = {t: bool(find_executable(t, env, os_name)) for t in OPTIONAL_TOOLS}
    if os_name == "windows" and not rep["optional_tools"].get("wsl"):
        gap("INFO", "wsl.exe not found: ELF, Mach-O (via Ghidra) and Kuna workflows have no Linux side on this PC.",
            "Only if you need them: wsl --install (needs the owner's approval; see references/windows-and-wsl.md).")
    return rep


def render(rep) -> str:
    lines = []
    h = rep["host"]
    lines.append("REA environment report (read-only; variable values are never printed)")
    lines.append("")
    lines.append("Host: %s %s%s, Python %s" % (h["os"], h["arch"], " (WSL)" if h["wsl"] else "", h["python"]))
    if h.get("note"):
        lines.append("  note: " + h["note"])
    n = rep["node"]
    lines.append("Node: " + ("not found" if not n["path_found"] else "%s %s" % (n.get("version", "found, not probed"), ("OK" if n.get("supported") else ("UNSUPPORTED" if "supported" in n else "")))).strip())
    lines.append("npm: " + ("found" if rep["npm_found"] else "not found"))
    r = rep["rea"]
    lines.append("rea CLI: " + ("not on PATH" if not r["path_found"] else "version %s" % (r.get("version") or "unknown")))
    c = rep["rea_json"]
    if c.get("exists"):
        lines.append("rea.json: present; known keys: %s" % (", ".join(c.get("known_keys", [])) or "none"))
    else:
        lines.append("rea.json: not present at the default location (optional file; `rea config` shows the effective settings)")
    sv = rep["provider_vars_set"]
    lines.append("Provider/limit variables set (names only): " + (", ".join("%s[%s]" % (e["name"], e["source"]) for e in sv) or "none"))
    g = rep.get("ghidra")
    if g and g.get("exists"):
        lines.append("Ghidra: version %s, %s; headless=%s, native decompiler=%s" % (g.get("version"), g.get("version_verdict"), g.get("headless"), g.get("native_decompiler")))
    elif g and g.get("configured") is False:
        lines.append("Ghidra: GHIDRA_INSTALL_DIR not set")
    j = rep["java"]
    lines.append("Java: JAVA_HOME %s%s" % ("set" if j.get("java_home_set") else "not set", ", major %s" % j["major"] if j.get("major") else ""))
    lines.append("Optional tools on PATH: " + ", ".join("%s=%s" % (k, "yes" if v else "no") for k, v in rep["optional_tools"].items()))
    lines.append("")
    if rep["gaps"]:
        lines.append("Gaps and next command (this script never runs them):")
        for i, gp in enumerate(rep["gaps"], 1):
            lines.append("%d. [%s] %s" % (i, gp["level"], gp["text"]))
            lines.append("   next: %s" % gp["next"])
    else:
        lines.append("No gaps found by this script.")
    lines.append("")
    lines.append("Not checked here: the client registration, the live MCP connection and each provider's own probes.")
    lines.append("Next: rea doctor --client <id> --json ; then call binary_session with {} inside the client.")
    lines.append("Remember: run setup from a terminal the client did not start, then restart the client fully.")
    return "\n".join(lines)


# ---------------------------------------------------------------- selftest


def selftest() -> int:
    failures = []

    def check(cond, label):
        if not cond:
            failures.append(label)

    for v, want in (("v22.23.4", True), ("v22.23.3", False), ("v22.30.0", True), ("v23.0.0", False),
                    ("v24.22.1", True), ("v24.22.0", False), ("v25.1.0", False), ("v26.12.0", False),
                    ("v26.12.1", True), ("v27.0.0", True), ("v26.12.1-rc.1", False), ("junk", False), ("v20.1.0", False)):
        check(classify_node(v)[0] == want, "classify_node(%s)" % v)
    check(sqlite_capable("v24.22.1") and not sqlite_capable("v22.23.4"), "sqlite_capable")
    check(rea_json_path({"HOME": "/h"}, "linux") == "/h/.config/rea/rea.json", "path posix default")
    check(rea_json_path({"HOME": "/h", "XDG_CONFIG_HOME": "/x"}, "linux") == "/x/rea/rea.json", "path posix xdg")
    check(rea_json_path({"HOME": "/h", "XDG_CONFIG_HOME": "rel"}, "linux") == "/h/.config/rea/rea.json", "path posix xdg relative ignored")
    check(rea_json_path({"USERPROFILE": "C:\\Users\\u"}, "windows") == "C:\\Users\\u\\.config\\rea\\rea.json", "path windows default")
    check(rea_json_path({"USERPROFILE": "C:\\Users\\u", "XDG_CONFIG_HOME": "D:\\cfg"}, "windows") == "D:\\cfg\\rea\\rea.json", "path windows xdg")
    check(detect_wsl("Linux version 5.15 microsoft-standard-WSL2", {}) and not detect_wsl("Linux version 6", {}), "wsl")
    check(is_absolute("C:\\x", "windows") and not is_absolute("x\\y", "windows") and is_absolute("/a", "linux"), "is_absolute")
    check(java_major('openjdk version "21.0.2" 2024') == 21 and java_major('java version "1.8.0_1"') == 8, "java_major")

    with tempfile.TemporaryDirectory() as td:
        t = Path(td)
        good = t / "good.json"
        good.write_text(json.dumps({"GHIDRA_INSTALL_DIR": "/g", "BOGUS_KEY": "x", "JAVA_HOME": ""}), encoding="utf-8")
        info = read_rea_json(str(good))
        check(info["known_keys"] == ["GHIDRA_INSTALL_DIR", "JAVA_HOME"] and info["unknown_keys"] == ["BOGUS_KEY"]
              and info["bad_values"] == ["JAVA_HOME"], "read_rea_json keys")
        bad = t / "bad.json"
        bad.write_text("{not json", encoding="utf-8")
        check("error" in read_rea_json(str(bad)), "read_rea_json invalid")
        arr = t / "arr.json"
        arr.write_text("[1]", encoding="utf-8")
        check("error" in read_rea_json(str(arr)), "read_rea_json non-object")
        check(read_rea_json(str(t / "none.json"))["exists"] is False, "read_rea_json missing")

        gh = t / "ghidra_12.2_PUBLIC"
        (gh / "Ghidra").mkdir(parents=True)
        (gh / "support").mkdir()
        (gh / "ghidraRun").write_text("", encoding="utf-8")
        (gh / "support" / "analyzeHeadless").write_text("", encoding="utf-8")
        (gh / "Ghidra" / "application.properties").write_text("application.version=12.2\napplication.java.min=25\n", encoding="utf-8")
        dec = gh / "Ghidra" / "Features" / "Decompiler" / "os" / "linux_x86_64"
        dec.mkdir(parents=True)
        (dec / "decompile").write_text("", encoding="utf-8")
        r = inspect_ghidra(str(gh), "linux", "x86_64")
        check(r["headless"] and r["native_decompiler"] and r["java_min"] == "25" and r["version_verdict"].startswith("accepted"), "ghidra ok")
        r2 = inspect_ghidra(str(gh), "darwin", "arm64")
        check(r2["native_decompiler"] is False, "ghidra mac decompiler missing")
        (gh / "Ghidra" / "application.properties").write_text("application.version=12.1\n", encoding="utf-8")
        check("REJECTED" in inspect_ghidra(str(gh), "linux", "x86_64")["version_verdict"], "ghidra 12.1 rejected")

        bindir = t / "bin"
        bindir.mkdir()
        tool = bindir / "mytool"
        tool.write_text("#!/bin/sh\n", encoding="utf-8")
        tool.chmod(0o755)
        check(find_executable("mytool", {"PATH": str(bindir)}, "linux") is not None, "find_executable posix")
        check(find_executable("absent", {"PATH": str(bindir)}, "linux") is None, "find_executable absent")
        exe = bindir / "wintool.EXE"
        exe.write_text("", encoding="utf-8")
        if os.name == "nt":
            check(find_executable("wintool", {"PATH": str(bindir), "PATHEXT": ".EXE;.CMD"}, "windows") is not None, "find_executable PATHEXT")

        secret = "SECRETVALUE_DO_NOT_PRINT"
        env = {"PATH": str(bindir), "HOME": str(t), "GHIDRA_INSTALL_DIR": str(gh) + secret,
               "REA_ADB_PATH": str(bindir / ("adb" + secret)), "REA_ANALYSIS_PROVIDER": secret}
        rep = collect(env, "linux", "x86_64", False, 5)
        text = render(rep)
        check(secret not in text and secret not in json.dumps(rep), "report never prints values")
        check("REA_ADB_PATH[env]" in text and "REA_ANALYSIS_PROVIDER[env]" in text, "names are listed")
        check(any(g["level"] == "BLOCKER" and "Node.js was not found" in g["text"] for g in rep["gaps"]), "node missing is a blocker")
        try:
            text.encode("ascii")
        except UnicodeEncodeError:
            failures.append("report is ASCII only")
        env2 = {"PATH": str(bindir), "HOME": str(t), "REA_LOG_LEVEL": "loud"}
        check(any("REA_LOG_LEVEL" in g["text"] for g in collect(env2, "linux", "x86_64", False, 5)["gaps"]), "invalid log level")

    if failures:
        for f in failures:
            print("SELFTEST FAIL: " + f)
        return 1
    print("selftest ok")
    return 0


def main(argv) -> int:
    ap = argparse.ArgumentParser(description="Read-only environment report for REA. Never installs or edits anything.")
    ap.add_argument("--json", action="store_true", help="print the report as JSON")
    ap.add_argument("--no-exec", action="store_true", help="do not run any probe (node, rea, java); report presence only")
    ap.add_argument("--timeout", type=int, default=10, help="seconds per version probe (default 10)")
    ap.add_argument("--selftest", action="store_true", help="run built-in tests and exit")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    os_name = norm_os(platform.system())
    arch = norm_arch(platform.machine())
    rep = collect(dict(os.environ), os_name, arch, not args.no_exec, max(1, args.timeout))
    if args.json:
        print(json.dumps(rep, indent=2, sort_keys=True))
    else:
        print(render(rep))
    return 1 if any(g["level"] == "BLOCKER" for g in rep["gaps"]) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
