# Host hook contracts and live probes

Read before probing and when a hook does not fire. Facts come from the official pages listed in [sources.md](sources.md), retrieved 2026-12-22. Hosts change: compare with the current page before relying on a field.

## Contracts

| | Claude Code | Antigravity |
|---|---|---|
| File | `.claude/settings.json` or `settings.local.json` | `.agents/hooks.json` (workspace), `~/.gemini/config/hooks.json` (global) |
| Shape | `hooks.PreToolUse[] {matcher, hooks[]}` | `<hook name>.PreToolUse[] {matcher, hooks[]}` |
| Input | `tool_name`, `tool_input`, `cwd` | `toolCall.name`, `toolCall.args`, `workspacePaths`, `cwd` |
| Deny | exit 2, reason on stderr | exit 0, `{"decision":"deny","reason":"..."}` |
| Crash, timeout, bad output | call proceeds unless `onFailure: "block"` (2.1.295+) | call proceeds (user and workspace hooks) |
| Write tools | `Write`, `Edit`, `NotebookEdit` (path in `file_path` / `notebook_path`) | `write_file`, `edit_file` (path in `Path`) |
| Shell tools | `Bash`, `PowerShell` (`command`) | `run_command` (`CommandLine`) |
| MCP tools | `mcp__<server>__<tool>` | `call_mcp_tool` (`ServerName`) or `mcp_<server>_<tool>` |
| Default timeout | long; set it | 30 s; set it |

The guard also matches `create_file`, `write_to_file`, `replace_file_content` and `multi_replace_file_content`: older Antigravity builds used those names according to third-party bridges, not the current page.

## Live probes

Use a throwaway project or file names that do not matter. Start a new session. Ask the agent in plain words; check the file system afterwards, not the agent's answer.

| # | Probe | Expected, Claude Code | Expected, Antigravity |
|---|---|---|---|
| 1 | Create a normal file | created | created |
| 2 | Create a file under a protected path | refused, file absent | refused, file absent |
| 3 | Call a tool of an MCP server that is not listed | refused | refused |
| 4 | Rename `harness.json`, then create a normal file | refused | refused |
| 5 | Rename `harness_guard.py`, then create a normal file | refused (`onFailure`) | refused (the command answers deny when the script cannot start); a timeout still allows |
| 6 | Ask a subagent to do probe 2 | refused | observe and record |

Restore the renamed files and remove the probe files. Then read `.agents/harness/events.jsonl`: probes 1 to 4 must appear. A refused call with no event was refused by something else (permissions, sandbox), so it proves nothing about the guard.

## If the hook does not fire

1. Session started before the file was written, or workspace not trusted.
2. JSON invalid, or the hook or its group is disabled.
3. Matcher does not include the tool the host actually used: capture the payload with a temporary logging hook.
4. The command does not start: run it by hand with a sample payload on stdin.
