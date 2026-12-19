# Per-agent headless facts

Read in steps 3 and 4 of the skill, and when adding or auditing an adapter.

Contents: 1 How to read this file; 2 Summary table; 3 Claude Code; 4 Codex; 5 Gemini CLI; 6 OpenCode; 7 Antigravity; 8 ACP-only agents (Copilot, Grok, Kimi); 9 Other ACP agents (Hermes, Maki, Devin, goose, Qwen); 10 Aider; 11 DeepSeek Harness; 12 ZCode; 13 Plain (unknown) agents; 14 Maturity and what is not confirmed.

## 1. How to read this file

Every flag below was read in one orchestrator's adapter code (Craft Anything, a product that runs these agents as subprocesses) in December 2026, not run on a live install by the author of this skill. Agent versions move: treat each flag as a hint and confirm it with `scripts/check_agents.py` or `<agent> --help` (skill step 6). The "binary" column is the program name searched on PATH. Where a fact is "not confirmed", the analysed code did not read it; probe it.

## 2. Summary table

| Agent (ids) | Binary | Transport | Prompt goes in | Orchestrator approvals | Your tool server | Notes |
|---|---|---|---|---|---|---|
| Claude Code (`claude-code`) | `claude` | argv, JSON stream | stdin | Yes (`--permission-prompt-tool`) | Yes (`--mcp-config`) | Only adapter with the full contract |
| Codex (`codex`) | `codex` | argv, JSONL | stdin (`-`) | No (cannot ask; pre-approved tools only) | Yes (`-c` overrides) | Not verified on a real install by its integrator |
| Gemini CLI (`gemini-cli`) | `gemini` | argv, JSON stream | stdin with `-p ""` | No | No | No resume |
| OpenCode (`opencode`) | `opencode` | argv, JSON | stdin | No (`--auto`) | Yes (config file) | Needs 2.x |
| Antigravity (`antigravity`, `agy`) | `agy` | argv, JSON stream | argv | No | No | The analysed orchestrator disables its permissions in build mode; do not copy |
| Copilot (`copilot`) | `copilot` | ACP | ACP prompt | Yes (ACP permission request) | Yes (ACP + extra MCP flag) | ACP-only |
| Grok Build (`grok`) | `grok` | ACP | ACP prompt | Yes, but only build is accepted | Yes (ACP session) | ACP-only |
| Kimi Code (`kimi-code`, `kimi`) | `kimi` | ACP | ACP prompt | Yes, but only build is accepted | Yes in theory; no live proof | ACP-only |
| Hermes, Maki, Devin | `hermes`, `maki`, `devin` | ACP (`acp`) | ACP prompt | Via ACP when enabled | Not by default | CLI adapters not read |
| goose, Qwen Code | `goose`, `qwen` | ACP, or plain | | | | No adapter of their own |
| Aider (`aider`) | `aider` | argv, text | message file | No | No | Refuses restricted read |
| DeepSeek Harness (`dsh`) | `dsh` | argv, text | stdin | NotYet | Yes (YAML overlay) | headless profile asks nothing |
| ZCode (`zcode`) | `zcode` or `ZCode.exe` | argv, text | argv only | NotYet | NotYet | Windows only, length limit |

## 3. Claude Code

Full flag list, stream events, session and cost facts: `claude-code-headless.md`. Short form: `claude -p --output-format stream-json --verbose`, prompt on stdin, `--strict-mcp-config --mcp-config '<json>'`, `--permission-prompt-tool mcp__<server>__<tool>`, a fixed `--tools` list, `--allowedTools`, `--disallowedTools`, `--resume <id>`, `--max-budget-usd`. Read-only question mode in the analysed orchestrator: `--no-session-persistence`, `--fork-session` when resuming, no tool server, and a `--disallowedTools` list of every tool that changes something.

## 4. Codex

```
codex exec --json [--skip-git-repo-check] [--sandbox workspace-write]
  -c mcp_servers.<server>.command="<cli>" -c mcp_servers.<server>.args=[...]
  -c mcp_servers.<server>.tools.<tool>.approval_mode="approve"
  [-m <model>] [resume -- <thread id>] -
```

- The message is read from stdin (the trailing `-`).
- `--skip-git-repo-check`: the project need not be a git repository.
- `--sandbox workspace-write` for build mode: native shell commands run inside Codex's own sandbox with no approval from you.
- `approval_mode = "approve"` per tool is the only way to let `codex exec` call a tool that is not read-only, because it cannot ask. Pre-approve only tools your own server already limits.
- Start your server with every tool enabled: Codex does not re-read the tool list after a "enable toolset" meta-call.
- If the approval is missing the text is "requires approval, but approval policy is never".
- TOML pitfall: appending `[mcp_servers.<s>.tools.<t>]` after an inline `tools = { ... }` table fails with "cannot extend value of type inline table with a dotted key". Edit by merging into the inline table or use `-c` overrides per run.
- Events (JSON lines): `thread_id` (the session), `item.started|updated|completed` with item types `todo_list`, `agent_message`, `reasoning`, `mcp_tool_call`, `command_execution`; `turn.completed` with usage (accumulate); `turn.failed` and `error`. An authentication failure shows as text such as unauthorized, not logged in, token expired, login required.
- Missing session: stderr "no rollout found for thread id".
- Login check: `codex login status` (prints whether it is a ChatGPT or an API-key login). If the Codex config selects a non-OpenAI `model_provider`, do not check login.
- Model list: `codex debug models` (JSON; entries whose visibility is `list`).
- Required help flag: `codex exec --help` lists `--json`. No plain fallback (the plain form opens an interactive UI).

## 5. Gemini CLI

`gemini [-m <model>] --output-format stream-json -p ""` with the message on stdin. The empty `-p` keeps it headless and avoids the npm shim limit. Required help text: `--output-format` and `stream-json`. Events: `init{session_id}`, `message{role, content}`, `tool_use`, `tool_result`, `error`, `result{status, stats}`. No flag or env attaches a tool server, no approvals from you, no resume. Do not promise tools or approvals.

## 6. OpenCode

- Needs OpenCode 2.x. `opencode run --standalone [--model <m>[#<variant>]] [extra args] --format json`, message on stdin. Without `run` the first argument is read as a directory. Required text in `opencode run --help`: `--format` and `--standalone`. On 1.x the error should say to install 2.x and remove the old package.
- No MCP flag. The analysed adapter writes a private JSON config and passes `OPENCODE_CONFIG=<path>`; the 2.x line ignored `OPENCODE_CONFIG_CONTENT`. Shape: `{"mcp":{"<server>":{"type":"local","command":[cmd, args...],"enabled":true}}}` plus optional deny permissions on files you own. **Delete that file after the run** (skill step 10).
- `--auto` means build without asking. Shell commands are not covered by any deny rule. The skill does not recommend `--auto`; if the owner accepts it, say so in the log.
- Stream (JSON per line): `sessionID`, `type` text | reasoning | `tool_use` | `step_finish` (tokens and cost, sum them) | `error` (`ProviderAuthError` is authentication; `APIError` carries status code and `retry-after`).
- A turn cut off mid-run stays "running" and a shared service may resume and re-run its commands. Clean up with `opencode session delete --standalone <id>`; "Session not found" counts as success; refuse an id that starts with `-`.

## 7. Antigravity

`agy [extra args] [--model M] [--conversation <id>] --output-format stream-json -p "<preamble><prompt>"`. Prompt in argv. Required help text: `--output-format`, `stream-json`. No tool server, no approval tool. **Safety warning:** the analysed orchestrator adds `--dangerously-skip-permissions` in build mode. Do not do that. Refuse build access for this agent, or ask the owner. Stream: `init{conversation_id}`, `step_update{step_type, state, text_delta, tool_info}`, `result{status SUCCESS|ERROR, response, error, usage}`, `error`. Safer options to probe instead (named in a harness note of `poteto-help`, **not confirmed** by the analysed adapter code): `agy --help` may list `--read-only` and `--sandbox`, and `agy models` lists models; detect denied write or MCP tool calls from the logs instead of trusting exit codes. The agent repeats an old error in each result: treat an ERROR result that also has a non-empty response as status text only.

## 8. ACP-only agents

State machine and message shapes: `acp-client.md`.

- **Copilot:** `copilot --acp --stdio` plus restriction flags the adapter adds: `--disable-builtin-mcps`, `--no-ask-user`, `--no-auto-update`, `--no-custom-instructions`, `--secret-env-vars=GH_TOKEN`, `--available-tools=<list>`, `--allow-tool=<server>`, `--model`, `--context default|long_context`, `--reasoning-effort`. Add your server with `--additional-mcp-config='{"mcpServers":{"<s>":{"type":"stdio","command":..,"args":[..],"tools":["*"],"timeout":..}}}'` because CLI 1.0.105 did not expose tools from the ACP `session/new` list alone. Set `COPILOT_ALLOW_ALL=false` and `COPILOT_ASSISTED_APPROVAL=false` so an inherited blind approval cannot bypass your policy. An empty `--available-tools=` list restored the native tools in that version, so a read-only mode names one disabled tool instead. User-supplied extra args are refused. Login: `copilot login`.
- **Grok Build:** `grok agent [--model X] --no-leader [--reasoning-effort E] stdio`. Flags of the mode go between `agent` and the final `stdio`; `--no-leader` stops it joining a shared Grok session. The MCP server entry needs `"type":"stdio"`. `--model` does not survive `session/new`: set model, then reasoning effort, with `session/set_config_option` (value as a JSON string; a `{"value":...}` object is rejected). Only build with deep access is accepted. Login: `grok login`; existence of `auth.json` under `$GROK_HOME` or `~/.grok` suggests sign-in, absence is unknown (`XAI_API_KEY` also authenticates).
- **Kimi Code:** `kimi acp`, nothing before `acp`; extra args refused because `--yolo` or `--auto` would approve everything. Its `-p` mode takes the message only as the flag value, does not receive your server and auto-approves, which is why ACP is used. `session/new` answers only with a signed-in session (else error `-32000`, `authRequired`); it advertises a terminal `login` method the host does not run; set the model with `session/set_config_option` and `configId:"model"`. Never call `authenticate`. Only build with deep access is accepted. Login: `kimi login`; sign-in hint is a `.json` file in `$KIMI_CODE_HOME` or `~/.kimi-code/credentials` (names only, do not open). The adapter's author notes no live run showed your tools reaching the session.

## 9. Other ACP agents

ACP start arguments in the analysed code: Gemini CLI and Qwen Code `--experimental-acp`; OpenCode, goose, Hermes, Maki, Devin `acp`; Copilot `--acp --stdio`; Grok `agent ... stdio`; Kimi `acp`. Model flags that go after the ACP args: Maki `-m`, Grok `--model`, Devin `--model`. Devin can authenticate with a stored key only if `initialize` lists an auth method with id `devin-browser`. goose and Qwen Code have no CLI adapter and fall back to "plain" (`goose <prompt>` can start an interactive session: do not run plain for them). The Hermes, Maki and Devin CLI adapters were not read: their flags are not confirmed. One report notes Hermes `-z` turns approvals off: do not use it.

## 10. Aider

```
aider [--model M] --no-check-update --no-show-release-notes --no-pretty --no-fancy-input
  --no-git --no-gitignore --no-analytics --no-detect-urls --no-suggest-shell-commands
  --no-show-model-warnings --disable-playwright [--dry-run when not building]
  --message-file <private file>
```

Set `BROWSER=true` so no page opens. **Do not use `--yes-always`.** Output is plain text. Required help text: `--message-file`, `--message`, `--no-fancy-input`, `--no-git`; there is no plain fallback (the bare form reads the prompt as a file name). Pre-flight: refuse when there is no model and no key (Aider would offer an OpenRouter browser login and wait about five minutes): look for `AIDER_MODEL`, provider keys (`OPENROUTER_API_KEY`, `ANTHROPIC_API_KEY`, `DEEPSEEK_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`, `VERTEXAI_PROJECT`, also with an `AIDER_` prefix), `--api-key`/`--set-env`, `.env` files and `.aider.conf.yml` keys, without printing values. No tool server, no approvals: restricted-read access is refused. Over SSH the message goes as `--message "<text>"`.

## 11. DeepSeek Harness

`dsh [extra args] --profile headless [--patch <overlay.yml>]`, task on stdin, the last message as text on stdout (reasoning on stderr). Needs a version whose headless profile reads stdin (0.2.2-rc.1 was the one checked). Required help text: `--profile`. No sessions: restart from the brief. Your server is attached by a generated YAML overlay in the per-run directory that inserts an MCP client entry; name it differently from any other client (the harness refuses two with the same name). A non-default model needs overlay entries copied from the user's profile: that is intrusive, prefer the default. Approvals: NotYet ("the headless profile asks nothing of the host").

## 12. ZCode

Electron app with a CLI inside. Windows only for the analysed adapter: run `ZCode.exe` on `resources/glm/zcode.cjs` with `ELECTRON_RUN_AS_NODE=1`, or `node` on a script. Only execute `ZCode.exe` when the script is exactly that app's `resources/glm/zcode.cjs` and the exe sits beside it. Invocation: `--mode build|plan -p "<preamble><prompt>"` (modes: build, edit, plan, yolo, guarded; never choose `yolo`). Message only in argv: refuse over about 32,000 UTF-16 units on Windows or 131,000 bytes elsewhere. Connection test is `--help`, required text `--prompt`. No stdin, file, model flag, session, tool server or approvals. Refuses SSH and restricted-read. stderr "select a model before sending a message" means a model must be chosen once in its UI.

## 13. Plain (unknown) agents

Argv is the user's extra args plus `<preamble><prompt>` as the last argument; stdout is the answer. No JSON, no tools, no approvals. Allowed only after `--help` shows a non-interactive mode. Report in the run log that nothing about it was verified.

## 14. Maturity and what is not confirmed

- Claude Code was supported first and in depth. The integrator's own docs say Codex "hasn't been verified on a real install", Kimi "hasn't been run live", Maki and Devin were run live, and the rest of the ACP agents are only swappable by config.
- Not read by any analysis: Hermes, Maki, Devin CLI adapters; the exact approval tool literal; the Codex pre-approved tool list; the preamble text.
- ACP shows no usage or cost: report "unknown" and let the spend guard count it as the limit.
