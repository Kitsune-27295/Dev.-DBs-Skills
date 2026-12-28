#!/usr/bin/env python3
"""PreToolUse write guard for Claude Code and Antigravity, plus a read-only doctor.

Standard library only. It never installs or edits host configuration.

  harness_guard.py hook    --host claude|antigravity --root <project>   (stdin: host payload)
  harness_guard.py snippet --host claude|antigravity --root <project>   (prints JSON to merge)
  harness_guard.py check   --root <project>                             (reports gaps)
  harness_guard.py selftest

Policy: <root>/.agents/harness/harness.json
  {"schema_version": 1, "protected": ["secrets/**"], "allow_mcp_servers": ["docs"]}

Claude Code blocks with exit 2. Antigravity ignores a failing hook, so for that host
every outcome, errors included, is exit 0 with a JSON decision.
"""

from __future__ import annotations

import datetime
import fnmatch
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HARNESS_DIR = ".agents/harness"
ALWAYS_PROTECTED = (
    ".git",
    ".git/**",
    ".claude/**",
    ".agents/hooks.json",
    ".agents/harness/**",
    ".mcp.json",
)
# Root files that decide what an agent may do; a shell command may not name them either.
CONTROL_FILES = ("CLAUDE.md", "AGENTS.md")
# git forms that rewrite or delete across the whole tree, so no protected path appears in
# them. Each is a verb and the argument that widens it, looked up once per command segment.
TREE_WIDE_GIT = (
    (re.compile(r"\sclean\b"), re.compile(r"\s(?:-[a-z]*f|--force)")),
    (re.compile(r"\s(?:checkout|restore)\b"), re.compile(r"\s\.(?=$|\s)")),
    (re.compile(r"\sreset\b"), re.compile(r"\s--(?:hard|merge|keep)\b")),
    (re.compile(r"\s(?:checkout|switch)\b"), re.compile(r"\s(?:-[a-z]*f|--force|--discard-changes)\b")),
    # Anchored on the verb position, so a commit message that says "stash" is not one.
    (re.compile(r"^(?:\s+-c\s+\S+|\s+--[\w-]+(?:=\S+)?)*\s+stash\b(?!\s+(?:list|show)\b)"), re.compile("")),
)
HOSTS = ("claude", "antigravity")
MATCHERS = {
    "claude": "Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell|mcp__.*",
    "antigravity": (
        "write_file|edit_file|create_file|write_to_file|replace_file_content|"
        "multi_replace_file_content|run_command|call_mcp_tool|mcp_.*"
    ),
}
CLAUDE_WRITE = {
    "Write": "file_path",
    "Edit": "file_path",
    "MultiEdit": "file_path",
    "NotebookEdit": "notebook_path",
}
ANTIGRAVITY_WRITE = {
    "write_file",
    "edit_file",
    "create_file",
    "write_to_file",
    "replace_file_content",
    "multi_replace_file_content",
}
MIN_CLAUDE_ONFAILURE = (2, 1, 295)
SHELL_TOOLS = {"claude": ("Bash", "PowerShell"), "antigravity": ("run_command",)}


class Blocked(Exception):
    """Carries the reason key of a refused call."""


def load_config(root: Path) -> dict:
    try:
        data = json.loads((root / HARNESS_DIR / "harness.json").read_text(encoding="utf-8"))
        if data["schema_version"] != 1:
            raise ValueError("schema")
        for key in ("protected", "allow_mcp_servers"):
            if not all(isinstance(item, str) and item for item in data[key]):
                raise ValueError(key)
            if not isinstance(data[key], list):
                raise ValueError(key)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        raise Blocked("harness.policy.unavailable") from exc
    return data


def check_path(raw: object, cwd: str, root: Path, protected: list[str]) -> str:
    if not isinstance(raw, str) or not raw:
        raise Blocked("harness.input.invalid")
    parts = raw.replace("\\", "/").split("/")
    if ".." in parts or any(p not in (".", "") and p.endswith((".", " ")) for p in parts):
        raise Blocked("harness.path.escape")
    target = Path(raw)
    if not target.is_absolute():
        target = Path(cwd) / target
    try:
        resolved = target.resolve()
        rel = resolved.relative_to(root).as_posix()
        if ":" in rel:
            raise Blocked("harness.path.escape")
        if resolved.is_file() and resolved.stat().st_nlink > 1:
            raise Blocked("harness.path.hardlink")
    except (OSError, ValueError) as exc:
        raise Blocked("harness.path.escape") from exc
    folded = rel.casefold()
    for pattern in (*ALWAYS_PROTECTED, *protected):
        if fnmatch.fnmatchcase(folded, pattern.casefold()):
            raise Blocked("harness.path.protected")
    return rel


def literal_prefix(pattern: str) -> str:
    return re.split(r"[*?\[]", pattern, maxsplit=1)[0].rstrip("/")


def tree_wide_git(text: str) -> bool:
    for segment in re.split(r"[|;&\n]", text):
        if not (git := re.search(r"\bgit\b", segment)):
            continue
        arguments = segment[git.end() :]
        for verb, widening in TREE_WIDE_GIT:
            found = verb.search(arguments)
            if found and widening.search(arguments, found.end()):
                return True
    return False


def check_command(command: object, protected: list[str]) -> None:
    """Refuse a shell command that names a protected path or control file, or a git form that
    rewrites the tree. It catches the plain case only: globs, variables, scripts and parent
    folders get through."""
    if not isinstance(command, str):
        raise Blocked("harness.input.invalid")
    text = command.replace("\\", "/").casefold()
    if tree_wide_git(text):
        raise Blocked("harness.shell.tree_wide_git")
    for pattern in (*ALWAYS_PROTECTED, *CONTROL_FILES, *protected):
        name = literal_prefix(pattern).casefold()
        if name and re.search(rf"(?<![\w.-]){re.escape(name)}(?![\w-])", text):
            raise Blocked("harness.shell.protected_path")


def check_mcp(server: object, allowed: list[str]) -> None:
    if server not in allowed:
        raise Blocked("harness.mcp.server_not_allowed")


def decide(host: str, payload: object, root: Path) -> tuple[str, str | None]:
    """Return (tool, relative path or None) when allowed; raise Blocked otherwise."""
    if not isinstance(payload, dict):
        raise Blocked("harness.input.invalid")
    config = load_config(root)
    allowed, protected = config["allow_mcp_servers"], config["protected"]
    if host == "claude":
        tool, args = payload.get("tool_name"), payload.get("tool_input")
        cwd = payload.get("cwd")
    else:
        call = payload.get("toolCall")
        call = call if isinstance(call, dict) else {}
        tool, args = call.get("name"), call.get("args")
        cwd = payload.get("cwd")
    if not isinstance(tool, str) or not isinstance(args, dict):
        raise Blocked("harness.input.invalid")
    cwd = cwd if isinstance(cwd, str) and cwd else str(root)

    if tool in SHELL_TOOLS[host]:
        check_command(args.get("command") or args.get("CommandLine"), protected)
        return tool, None

    if host == "claude":
        if tool in CLAUDE_WRITE:
            return tool, check_path(args.get(CLAUDE_WRITE[tool]), cwd, root, protected)
        if tool.startswith("mcp__"):
            check_mcp(tool.split("__")[1], allowed)
            return tool, None
    else:
        if tool in ANTIGRAVITY_WRITE:
            raw = args.get("Path") or args.get("TargetFile")
            return tool, check_path(raw, cwd, root, protected)
        if tool == "call_mcp_tool":
            check_mcp(args.get("ServerName"), allowed)
            return tool, None
        if tool.startswith("mcp_"):
            if not any(tool.startswith(f"mcp_{server}_") for server in allowed):
                raise Blocked("harness.mcp.server_not_allowed")
            return tool, None
    raise Blocked("harness.tool.unanalysable")


def log_event(root: Path, host: str, tool: str | None, reason: str | None, rel: str | None) -> None:
    event = {
        "schema_version": 1,
        "ts": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "host": host,
        "tool": tool,
        "decision": "deny" if reason else "allow",
        "reason_key": reason,
        "rel_path": rel,
    }
    try:
        with (root / HARNESS_DIR / "events.jsonl").open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(event) + "\n")
    except OSError:
        pass  # logging must never change a decision


def option(argv: list[str], name: str) -> str | None:
    for index, value in enumerate(argv[:-1]):
        if value == name:
            return argv[index + 1]
    return None


def run_hook(argv: list[str]) -> int:
    host = option(argv, "--host")
    tool = rel = reason = root = None
    try:
        if host not in HOSTS:
            raise Blocked("harness.args.invalid")
        raw_root = option(argv, "--root")
        if not raw_root:
            raise Blocked("harness.args.invalid")
        root = Path(raw_root).resolve()
        payload = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
        tool, rel = decide(host, payload, root)
    except Blocked as exc:
        reason = str(exc)
    except BaseException as exc:  # an escaping error would let the call through
        reason = f"harness.hook.error.{type(exc).__name__}"
    if root is not None:
        log_event(root, host or "unknown", tool, reason, rel)
    if host == "claude":
        if reason:
            sys.stderr.write(f"BLOCKED: {reason}\n")
            return 2
        return 0
    # Antigravity, and unknown host values: a JSON decision, exit 0 for Antigravity.
    out = {"decision": "deny", "reason": reason} if reason else {"decision": "allow"}
    sys.stdout.write(json.dumps(out))
    if host == "antigravity":
        return 0
    sys.stderr.write(f"BLOCKED: {reason}\n")
    return 2


def hook_command(host: str, root: Path) -> str:
    python = Path(sys.executable).as_posix()
    script = (root / HARNESS_DIR / "harness_guard.py").as_posix()
    command = f'"{python}" -I "{script}" hook --host {host} --root "{root.as_posix()}"'
    # Antigravity runs hooks through cmd.exe on Windows, where a line that starts
    # with a quote can lose its quotes and fail to start, which lets the call through.
    if host != "antigravity":
        return command
    # The script always exits 0 here, so this branch runs only when it could not start.
    fallback = json.dumps({"decision": "deny", "reason": "harness.hook.unavailable"})
    if sys.platform == "win32":
        return f"call {command} || echo {fallback}"
    return f"{command} || echo '{fallback}'"


def snippet(host: str, root: Path) -> dict:
    hook = {"type": "command", "command": hook_command(host, root), "timeout": 5}
    if host == "claude":
        hook["onFailure"] = "block"
        block = {"hooks": {"PreToolUse": [{"matcher": MATCHERS[host], "hooks": [hook]}]}}
        try:
            protected = load_config(root)["protected"]
        except Blocked:
            return block
        # Native rules hold even if the hook is removed. The host reads Edit(), not Write().
        block["permissions"] = {"deny": [f"Edit(/{pattern})" for pattern in protected]}
        return block
    return {"harness-guard": {"PreToolUse": [{"matcher": MATCHERS[host], "hooks": [hook]}]}}


def read_json(path: Path) -> dict | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def guard_entries(groups: object) -> list[dict]:
    """Hook entries that run this guard, across a PreToolUse list."""
    found = []
    for group in groups if isinstance(groups, list) else []:
        for hook in group.get("hooks", []) if isinstance(group, dict) else []:
            if isinstance(hook, dict) and "harness_guard.py" in str(hook.get("command")):
                found.append({**hook, "matcher": group.get("matcher")})
    return found


def claude_version() -> tuple[int, ...] | None:
    executable = shutil.which("claude")
    if not executable:
        return None
    try:
        out = subprocess.run(
            [executable, "--version"], capture_output=True, text=True, timeout=20
        ).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    match = re.search(r"(\d+)\.(\d+)\.(\d+)", out)
    return tuple(int(g) for g in match.groups()) if match else None


def check(root: Path) -> list[str]:
    gaps = []
    try:
        load_config(root)
    except Blocked:
        gaps.append("policy: .agents/harness/harness.json missing or invalid")
    if not (root / HARNESS_DIR / "harness_guard.py").is_file():
        gaps.append("guard: .agents/harness/harness_guard.py missing")
    if not (root / "AGENTS.md").is_file():
        gaps.append("instructions: AGENTS.md missing")

    settings = {}
    for name in ("settings.json", "settings.local.json"):
        data = read_json(root / ".claude" / name) or {}
        entries = guard_entries(data.get("hooks", {}).get("PreToolUse"))
        settings.update({name: entries} if entries else {})
    claude = [e for entries in settings.values() for e in entries]
    if not claude:
        gaps.append("claude: no PreToolUse guard")
    for entry in claude:
        if entry.get("onFailure") != "block":
            gaps.append("claude: guard without onFailure=block (crash or timeout lets calls through)")
        if entry.get("matcher") != MATCHERS["claude"]:
            gaps.append("claude: matcher differs from the current snippet")
    version = claude_version()
    if version is None:
        gaps.append("claude: version not determined")
    elif version < MIN_CLAUDE_ONFAILURE:
        gaps.append("claude: below 2.1.295, onFailure is ignored")

    agy = read_json(root / ".agents" / "hooks.json") or {}
    entries = [
        e
        for named in agy.values()
        if isinstance(named, dict) and named.get("enabled", True)
        for e in guard_entries(named.get("PreToolUse"))
    ]
    if not entries:
        gaps.append("antigravity: no enabled PreToolUse guard in .agents/hooks.json")
    for entry in entries:
        if entry.get("matcher") != MATCHERS["antigravity"]:
            gaps.append("antigravity: matcher differs from the current snippet")
    return gaps


def selftest() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        (root / HARNESS_DIR).mkdir(parents=True)
        config = {"schema_version": 1, "protected": ["sealed/**"], "allow_mcp_servers": ["docs"]}
        (root / HARNESS_DIR / "harness.json").write_text(json.dumps(config), encoding="utf-8")

        def call(host: str, payload: object) -> tuple[int, str]:
            done = subprocess.run(
                [sys.executable, "-I", __file__, "hook", "--host", host, "--root", str(root)],
                input=payload if isinstance(payload, str) else json.dumps(payload),
                capture_output=True,
                text=True,
                timeout=30,
            )
            return done.returncode, done.stdout

        def claude(tool: str, **args: str) -> dict:
            return {"tool_name": tool, "tool_input": args, "cwd": str(root)}

        def agy(tool: str, **args: str) -> dict:
            return {"toolCall": {"name": tool, "args": args}, "cwd": str(root)}

        cases = [
            ("write inside", claude("Write", file_path="a.md"), agy("write_file", Path="a.md"), True),
            ("protected", claude("Edit", file_path="Sealed/x.md"),
             agy("edit_file", Path="Sealed/x.md"), False),
            ("own config", claude("Write", file_path=".agents/hooks.json"),
             agy("write_file", Path=".claude/settings.json"), False),
            ("traversal", claude("Write", file_path="../x"), agy("write_file", Path="../x"), False),
            ("outside", claude("Write", file_path=str(root.parent / "x")),
             agy("write_file", Path=str(root.parent / "x")), False),
            ("allowed mcp", claude("mcp__docs__search"), agy("mcp_docs_search"), True),
            ("other mcp", claude("mcp__evil__write"),
             agy("call_mcp_tool", ServerName="evil"), False),
            ("unknown tool", claude("Mystery"), agy("mystery"), False),
            ("forged decision", {**claude("Write", file_path="sealed/x"), "decision": "allow"},
             {**agy("write_file", Path="sealed/x"), "decision": "allow"}, False),
            ("truncated json", "{", "{", False),
            ("shell naming protected", claude("Bash", command="rm sealed/x"),
             agy("run_command", CommandLine="del sealed\\x"), False),
            ("shell elsewhere", claude("Bash", command="ls unsealed-notes"),
             agy("run_command", CommandLine="dir unsealed-notes"), True),
        ]
        refused = (
            "git reset --hard HEAD~1",
            "git stash",
            "git checkout -f main",
            "git checkout .",
            "git restore .",
            "git clean -fdx",
            "cd sub && git -c core.pager=cat stash pop",
            "echo {} > .mcp.json",
            "echo x > CLAUDE.md",
            "sed -i s/a/b/ AGENTS.md",
            "rm .claude/settings.local.json",
            "rm -rf .git",
            "rm .agents/harness/harness.json",
        )
        passed = (
            "git reset --soft HEAD~1",
            "git stash list",
            "git checkout main",
            "git commit -m 'drop the stash'",
            "git add .gitignore",
            "git clone https://example.test/repo.git",
            "cat .github/workflows/ci.yml",
        )
        for allowed, commands in ((False, refused), (True, passed)):
            cases += [
                (
                    line,
                    claude("Bash", command=line),
                    agy("run_command", CommandLine=line),
                    allowed,
                )
                for line in commands
            ]
        cases.append(
            ("mcp config", claude("Write", file_path=".mcp.json"),
             agy("write_file", Path=".mcp.json"), False)
        )
        failures = []
        for name, claude_payload, agy_payload, allowed in cases:
            code, _ = call("claude", claude_payload)
            if code != (0 if allowed else 2):
                failures.append(f"claude {name}: exit {code}")
            code, out = call("antigravity", agy_payload)
            expected = "allow" if allowed else "deny"
            if code != 0 or json.loads(out or "{}").get("decision") != expected:
                failures.append(f"antigravity {name}: exit {code} {out!r}")
        denied = snippet("claude", root).get("permissions", {}).get("deny", [])
        if "Edit(/sealed/**)" not in denied:
            failures.append("claude: snippet has no native deny rule")
        # The guard script does not exist at this root, so the command cannot start it.
        command = snippet("antigravity", root)["harness-guard"]["PreToolUse"][0]["hooks"][0]["command"]
        done = subprocess.run(command, shell=True, input="{}", capture_output=True, text=True, timeout=30)
        if done.returncode != 0 or '"deny"' not in done.stdout:
            failures.append(f"antigravity: unstartable guard did not deny ({done.returncode})")
        (root / HARNESS_DIR / "harness.json").write_text("not json", encoding="utf-8")
        if call("claude", claude("Write", file_path="a.md"))[0] != 2:
            failures.append("claude: corrupt policy allowed a write")
        code, out = call("antigravity", agy("write_file", Path="a.md"))
        if code != 0 or '"deny"' not in out:
            failures.append("antigravity: corrupt policy allowed a write")
    print("\n".join(failures) if failures else f"selftest ok ({len(cases) * 2 + 4} checks)")
    return 1 if failures else 0


def main(argv: list[str]) -> int:
    command = argv[0] if argv else ""
    if command == "hook":
        return run_hook(argv[1:])
    if command == "selftest":
        return selftest()
    raw_root, host = option(argv, "--root"), option(argv, "--host")
    if command == "snippet" and raw_root and host in HOSTS:
        print(json.dumps(snippet(host, Path(raw_root).resolve()), indent=2))
        return 0
    if command == "check" and raw_root:
        gaps = check(Path(raw_root).resolve())
        print("\n".join(gaps) if gaps else "no static gaps; host behaviour still needs live probes")
        return 1 if gaps else 0
    sys.stderr.write(__doc__ or "")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
