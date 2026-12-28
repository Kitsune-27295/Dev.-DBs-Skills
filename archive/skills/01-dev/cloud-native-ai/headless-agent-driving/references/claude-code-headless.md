# Claude Code in headless mode

Read when driving `claude -p` from code. Facts come from the adapter code of one orchestrator (Craft Anything, read December 2026), plus the Claude Code version that its comments cite for the rate-limit event schema (2.1.332). Confirm flags with `claude --help` on your machine.

Contents: 1 Command shapes; 2 Environment; 3 Stream-json events; 4 Sessions and cost; 5 Sign-in and plan limits; 6 Failure mapping; 7 Probing the permission-prompt tool.

## 1. Command shapes

Build or normal mode:

```
claude [extra args] -p --output-format stream-json --verbose
  --append-system-prompt "<preamble>" [--model M] [--resume SESSION]
  --tools "<fixed list>"
  [--permission-prompt-tool mcp__<server>__<approval-tool> --disallowedTools AskUserQuestion]
  [--settings '<json with a PostToolUse hook>']
  --strict-mcp-config --mcp-config '{"mcpServers":{"<server>":{"command":"..","args":[..]}}}'
  --allowedTools "mcp__<server>__*" [Read Glob Grep TodoWrite]
  [--max-budget-usd N.NN]
```

- Prompt: stdin. This avoids the Windows command-line limit (error 206 / 8,191 characters).
- `--model` only when the user chose one; do not override a custom model.
- `--tools`: a fixed list. The analysed deep builder used Bash, PowerShell, Read, Write, Edit, MultiEdit, Glob, Grep, TodoWrite, NotebookEdit, Agent, ToolSearch; a restricted builder drops `Agent` (no subagents); a non-builder gets only `ToolSearch`.
- Restricted-read chat: `--disallowedTools` listing Read, Glob, Grep, LS, NotebookRead and also Write, Edit, MultiEdit, NotebookEdit, Bash, PowerShell, WebFetch, WebSearch, Task, TodoWrite, AskUserQuestion. A disallow wins over an allow rule. This raises the bar; it is not a sandbox.
- Question mode (read-only, no tool server): `-p --output-format stream-json --verbose --append-system-prompt <p> [--model] [--resume <id> --fork-session] --no-session-persistence --strict-mcp-config --disallowedTools <every changing tool> [--allowedTools Read Glob Grep]`.
- Hook for notes during a turn: `--settings` with `{"hooks":{"PostToolUse":[{"matcher":"*","hooks":[{"type":"command","command":"<your cli> <subcommand> <dir>","timeout":10}]}]}}`; use `/` in paths.
- Over SSH, give the MCP command as an absolute remote path (Claude Code starts the server with its own PATH and reports status `failed` for a bare name). Probe with `command -v <cli> || exit 127`.

## 2. Environment

Set for the child (values are that product's choices; choose your own):

| Variable | Effect | Their value |
|---|---|---|
| `MCP_TOOL_TIMEOUT` (ms) | tool call limit | builder 24 h; chat 40 min |
| `CLAUDE_CODE_MCP_TOOL_IDLE_TIMEOUT` | idle limit for MCP tools | `0` (off) |
| `CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS` | when a tool call goes to background | builder `0`, chat 120000 |
| `BASH_DEFAULT_TIMEOUT_MS`, `BASH_MAX_TIMEOUT_MS` | shell command limits you set | default = min(builder ceiling, your default); max = your ceiling |
| `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` | how long `-p` waits for background work | builder 8 h; chat 10 min |
| `CLAUDE_CODE_EFFORT_LEVEL` | effort | set by env, not flag: env has precedence and old versions ignore the flag |
| `CLAUDE_CONFIG_DIR` | a separate config and sign-in folder | per backend, optional |

Remove from an inherited environment (only when `CLAUDECODE` is set, meaning you run inside Claude Code): `CLAUDECODE`, `CLAUDE_PID`, `CLAUDE_EFFORT`, `CLAUDE_AGENT_SDK_*`, `CLAUDE_PREVIEW_*`, `CLAUDE_CODE_*` except `CLAUDE_CODE_USE_*`. Keep `CLAUDE_CONFIG_DIR` and `ANTHROPIC_*`.

Before the first approval, run `<your cli> --version`: if your own helper program (the one that serves MCP) cannot start, Claude Code stops with a stack trace at the first approval. Treat a timeout of that check as OK.

## 3. Stream-json events (one JSON object per line)

- `session_id` can appear on any line.
- `system` / `init`: has `mcp_servers[]`. If your server's `status` is `failed` or `needs-auth`, kill the process and report "tools did not start".
- `rate_limit_event`: `rate_limit_info{status allowed|allowed_warning|rejected, rateLimitType, utilization, resetsAt, unifiedWindows{...}}`.
- `assistant`: `message.content[]` blocks `text` and `tool_use`; an `error` field (for example `rate_limit`) means failure.
- `user`: `message.content[]` with `tool_result{tool_use_id, is_error, content}`.
- `result`: `total_cost_usd`, `usage{input_tokens, cache_read_input_tokens, cache_creation_input_tokens, output_tokens}`, `is_error`, `result`, `subtype`, `num_turns`, `errors[]`.
- Strip your server prefix from tool names for display (`mcp__<server>__`).
- Stdout lines that are not JSON are status text (cut to about 200 characters).
- After the terminal event the process may hang in a shutdown hook: stop it after about 5 seconds and do not count that as a failure.

## 4. Sessions and cost

- Resume with `--resume <id>`. Missing session: `is_error` true with `num_turns` 0 and the text "No conversation found with session ID". Full session: result text begins "Prompt is too long". Both: start a fresh session with the original brief.
- `total_cost_usd` is the session's cumulative total, not the turn's. Turn cost = total minus the total saved after the previous turn of that session (measured by the analysed team on 2026-11-09). A new session: the total. A resumed session with no saved total: unknown. Persist totals in a small file with atomic writes; do not rewrite a file with a newer version number or one you cannot read.
- A session file on disk lives under the config dir in `projects/<working dir with every non-alphanumeric character replaced by "-">/<uuid>.jsonl`. Only write a restored session if its id is 64 characters or fewer, `[A-Za-z0-9-]`, not already present, and the file contains that id; write it privately.
- `--max-budget-usd` caps one run; give it the remaining budget from your spend ledger.

## 5. Sign-in and plan limits

- `claude auth status --json` (15 s timeout, cap output near 64 KiB): read the first JSON object in stdout and tolerate banners before it. Fields used: `loggedIn`, `authMethod` (`claude.ai` is a plan; a value with `key` or `console` is an API key), `apiProvider` (not `firstParty` means a cloud provider, billed by key), `subscriptionType`. Do not print `email` or organisation names into logs.
- Sign-in fix text: `claude auth login` (or `/login` inside). With a separate config dir: set `CLAUDE_CONFIG_DIR` for that command. "does not support this model" means the `claude` is too old: `claude update`.
- Plan limit: rate-limit kinds such as `five_hour` and `seven_day*` mean "the plan limit is used up until the reset time": tell the user the reset time, do not retry.
- A `claude` in a desktop-app path (`AnthropicClaude\`, `Claude.app`, `WindowsApps\Claude_*`) is the desktop app. Reject it: "install Claude Code apart from the desktop app, sign in once in a terminal".

## 6. Failure mapping

`assistant.error` values seen: `authentication_failed`, `oauth_org_not_allowed`, `cloud_credential_error` map to authentication; `billing_error`, `account_on_hold` to billing; `invalid_request`, `model_not_found` to configuration; `rate_limit` to rate limited; `server_error`, `overloaded` to transient. Full taxonomy: `supervision-and-failures.md`.

## 7. Probing the permission-prompt tool

Observed 2026-12-19 on Windows 11 with Claude Code 2.1.241: `claude --help` did **not** list `--permission-prompt-tool` (it did list `--output-format`, `stream-json`, `--strict-mcp-config`, `--mcp-config`, `--allowedTools`, `--disallowedTools` and `--resume`). The flag may be hidden from help or renamed; the analysed adapter code uses it. Treat a help miss as unconfirmed and prove the flag with a probe: start a throwaway MCP server whose approval tool records each call, run `claude -p` with a prompt that forces one tool use in an empty temp directory (owner approval needed, it signs in and may bill), and check that the tool was called and its allow or deny was honoured.

The analysed code names the approval tool through a constant it does not show here: the literal is **not confirmed**. Your own MCP server defines the name, so there is nothing to look up for your server. What Claude Code sends to that tool and the JSON it expects back (allow or deny, with the possibly edited input or a message) come from Claude Code's own documentation, not from the analysed code: check them with `claude --help` and a probe run in a temp directory before relying on them. A tool that is missing from `mcp_servers` shows up as `MCP tool mcp__<server>__<tool> ... not found. Available MCP tools: none`: that means the server never started; reproduce it by running the server command in a terminal.
