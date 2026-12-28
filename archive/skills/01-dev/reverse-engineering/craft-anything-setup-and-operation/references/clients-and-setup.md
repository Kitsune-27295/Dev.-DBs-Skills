# Agent-app clients, `setup`, `doctor` and `uninstall`

Read when you register, check, repair or remove the `craft-anything` MCP entry in an agent app, or must write an entry by hand. Facts come from the setup crate's client table and the CLI's `setup_cmd` source at workspace version 0.7.0; confirm flags with `craft-anything-cli setup --help` first.

## Contents
- 1. Commands and flags
- 2. What setup does, step by step
- 3. The trap: `setup --yes` drops `--all-tools`
- 4. The 24 clients
- 5. Per-client notes
- 6. Skill files installed by setup
- 7. `uninstall`
- 8. Writing an entry by hand

## 1. Commands and flags

Flag spellings below were read in the CLI source (`setup_cmd.rs`, `lib.rs`) of the analysed version and are not confirmed against the binary you have: run `craft-anything-cli setup --help`, `doctor --help`, `mcp --help`.

| Command | Flags (read in source) | Behavior |
|---|---|---|
| `setup` | `--dry-run`, `--client <id>` (repeatable), `--all-detected`, `--yes` or `-y`, `--no-skill` | Builds a plan (create or update per file, a preview, skills, notes). Asks `[y/N]` only on a terminal. With no terminal and no `--yes` it prints status `needs_confirmation` and exits 1. Final statuses: `configured`, `unchanged`, `blocked`, `planned`, `failed` |
| `doctor` | `--client <id>` (repeatable) | Lines `[ok]`, `[warn]`, `[FAIL]`, `[info]` with a remediation line; last line `healthy` or `problems found`; exit 1 on any FAIL |
| `uninstall` | none | Removes only what Craft Anything created |
| global | `--format`/`--output-format`, `--json`, `--project`, `--allow-run`, `--deep`, `--clean-room`, `--compact`; `--log` goes before the command name | `--deep` and `--clean-room` exclude each other |

Client names accept `-` or `_` (`claude-code`, `claude_code`) and the alias `agy` for Antigravity. With neither `--client` nor `--all-detected`, setup refreshes every client that already holds a `craft-anything` entry (read in `plan.rs`): a bare `setup --yes` therefore hits the trap in section 3 on all of them. With no entry anywhere it only notes that no app is connected.

The registered command is `<absolute path to craft-anything-cli> mcp`, server name `craft-anything`.

## 2. What setup does, step by step

1. Detects clients: a client counts as detected when its config file or a marker folder exists.
2. Plans without writing; `--dry-run` stops here and prints the plan.
3. For each file: writes `<file>.craft-anything.backup` once (an older backup is never overwritten), keeps comments, CRLF and any byte-order mark, writes atomically with a private mode (0600 on Unix), reads the file back and checks it.
4. Any failed step rolls the earlier steps back in reverse order.
5. If the file changed after the plan was made it stops with a "file changed, run setup again" error.
6. Installs its skill into the client's skills folder (section 6) unless `--no-skill`.
7. Prints `Restart <clients> to load Craft Anything.` Agent apps read their MCP config at start: restart or reconnect, then check the tool list.

Only the `craft-anything` entry is added or updated. Other servers and settings you added inside the Codex entry (`env`, `enabled_tools`, approvals for other tools) are kept. If a config cannot be read (not valid UTF-8, invalid JSON for a strict client, YAML it cannot delimit) setup reports `blocked` with a fix and changes nothing for that client.

## 3. The trap: `setup --yes` drops `--all-tools`

`setup` always writes the plain command `<cli> mcp`. An entry written by hand as `<cli> mcp --all-tools` is judged "a different copy or shape of the command": `doctor` warns and tells you to run `setup`, and `setup` then rewrites the entry without `--all-tools`. The server falls back to the small core toolset and the agent loses most tools, with no error. The comparison is exact for every client (for Codex only the extra keys may differ; the argument array must still match).

Procedure before any `setup` on a client:

1. Run `scripts/check_env.py`. It reports per client whether the entry ends with `--all-tools`.
2. If it does: do not run `setup --yes` or `setup --client` for that client. Tell the user the `doctor` advice is wrong for this case.
3. To add a different client, run `setup --client <other-id>` naming only that client. Never run bare `setup --yes` or `--all-detected`: both include the first client.
4. If setup already ran: edit the entry back to `["mcp", "--all-tools"]` (section 8) and restart the app. The next `setup` run will drop it again.
5. State the cost to the user: `--all-tools` lists every tool of the current mode, which is more context for the agent and a larger surface. Clean room still refuses what looks inside the target.

Codex needs special attention: Codex does not reload its tool list after the server enables a toolset, so a plain entry leaves it on the core tools. The desktop app starts Codex builds with `--all-tools` on its own command line. For a setup-registered Codex entry whether the full list is reachable is not confirmed; probe with `core_session_show` and the live tool list.

## 4. The 24 clients

`~` is the home folder (Windows: `USERPROFILE`, then `HOME`). `<appdata>` is `%APPDATA%` on Windows, `~/Library/Application Support` on macOS, `$XDG_CONFIG_HOME` (default `~/.config`) on Linux. 23 clients are edited automatically; `dsh` is manual.

| id | Config file | Format, servers key | Entry shape | Skills folder |
|---|---|---|---|---|
| `claude_code` | `~/.claude.json` (`$CLAUDE_CONFIG_DIR/.claude.json`) | JSONC, `mcpServers` | `{command,args}` | `~/.claude/skills` or `$CLAUDE_CONFIG_DIR/skills` |
| `claude_desktop` | `<appdata>/Claude/claude_desktop_config.json` | JSONC, `mcpServers` | plain | shared |
| `codex` | `~/.codex/config.toml` (`$CODEX_HOME`) | TOML, `mcp_servers` | plain plus `startup_timeout_sec = 30` and `tools` approvals | shared |
| `cursor` | `~/.cursor/mcp.json` | JSONC, `mcpServers` | plain | shared |
| `gemini_cli` | `~/.gemini/settings.json` (`$GEMINI_CLI_HOME` replaces `~`) | JSONC, `mcpServers` | plain | `<home>/.agents/skills` |
| `windsurf` | `~/.codeium/windsurf/mcp_config.json` | JSONC, `mcpServers` | plain | shared |
| `vscode` | `<appdata>/Code/User/mcp.json` | JSONC, `servers` | `{type:"stdio",command,args}` | shared |
| `opencode` | `$OPENCODE_CONFIG`, else `<xdg>/opencode/opencode.jsonc` if present, else `opencode.json` | JSONC, `mcp` | `{type:"local",command:[cmd,...args],enabled:true}` | shared |
| `copilot_cli` | `~/.copilot/mcp-config.json` (`$COPILOT_HOME`) | JSONC, `mcpServers` | `{type:"stdio",command,args,tools:["*"]}` | shared |
| `qwen_code` | `~/.qwen/settings.json` (`$QWEN_HOME`) | JSONC, `mcpServers` | plain | shared |
| `hermes` | `~/.hermes/config.yaml` (Windows `%LOCALAPPDATA%\hermes`; `$HERMES_HOME`) | YAML, `mcp_servers` | `{command,args,enabled:true}` | `<hermes>/skills` |
| `antigravity` (`agy`) | `~/.gemini/config/mcp_config.json` (`$ANTIGRAVITY_HOME` replaces `~`) | JSONC, `mcpServers` | plain | `<config>/skills` |
| `grok_build` | `~/.grok/config.toml` (`$GROK_HOME`) | TOML, `mcp_servers` | `{command,args,startup_timeout_sec:30}`; removes `craft-anything` from `disabled_mcp_servers` | shared |
| `trae` | `<appdata>/Trae/User/mcp.json` | JSONC, `mcpServers` | plain | `~/.trae/skills` |
| `qoder` | `~/.qoder/settings.json` (`$QODER_CONFIG_DIR`) | JSONC, `mcpServers` | plain | `<qoder>/skills` |
| `devin` | `<appdata>/devin/mcp_config.json` on Windows, `<xdg>/devin/mcp_config.json` elsewhere | JSONC, `mcpServers` | plain | shared |
| `commandcode` | `~/.commandcode/mcp.json` | JSONC, `mcpServers` | `{transport:"stdio",enabled:true,command,args}` | shared |
| `omp` | `~/.omp/agent/mcp.json` | JSONC, `mcpServers` | `{type:"stdio",command,args}` | shared |
| `pi` | `~/.pi/agent/mcp.json` (`$PI_CODING_AGENT_DIR`) | **strict JSON**, `mcpServers`; an empty file is invalid | stdio | shared |
| `zcode` | `~/.zcode/cli/config.json` | **strict JSON**, nested `mcp` then `servers` | plain | `~/.zcode/skills` |
| `kimi_code` | `~/.kimi-code/mcp.json` (`$KIMI_CODE_HOME`) | JSONC, `mcpServers` | plain | shared |
| `factory_droid` | `~/.factory/mcp.json` (`$FACTORY_HOME_OVERRIDE` replaces `~`) | JSONC, `mcpServers` | plain | `<factory>/skills` |
| `workbuddy` | `~/.workbuddy/mcp.json` | JSONC, `mcpServers` | plain | `<workbuddy>/skills` |
| `dsh` | `~/.dsh/cordis.patch.yml` (`$DSH_HOME`) | **manual**, not edited | n/a | n/a |

"shared" is `~/.agents/skills`. Strict JSON means no comments, no trailing comma, no byte-order mark; setup refuses such a file rather than loosen it. The only environment variables setup reads for locations are: `XDG_CONFIG_HOME`, `APPDATA`, `LOCALAPPDATA`, `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, `GEMINI_CLI_HOME`, `OPENCODE_CONFIG`, `COPILOT_HOME`, `QWEN_HOME`, `HERMES_HOME`, `GROK_HOME`, `QODER_CONFIG_DIR`, `PI_CODING_AGENT_DIR`, `DSH_HOME`, `KIMI_CODE_HOME`, `FACTORY_HOME_OVERRIDE`, `ANTIGRAVITY_HOME`.

## 5. Per-client notes

- **Pi, ZCode (strict JSON).** If `doctor` or `setup` reports the file blocked, fix the file by hand (valid JSON, not empty). Writing `{}` into an empty Pi file is this skill's inference of the fix, not a documented step.
- **Codex (TOML).** `codex exec` cannot ask for approval, so a tool not marked read-only is refused ("requires approval, but approval policy is never") unless the entry approves it. Setup pre-approves only `rebuild_start` and the two asset-generation tools, which Craft Anything limits itself. The entry setup writes has no inbox, so a tool that runs code returns `consent_required` and nothing runs; adding `--allow-run` to the args makes every code-running tool allowed, so add it only for a Codex the user trusts. If you add approvals yourself, put them inside the inline `tools = { ... }` table: a separate `[mcp_servers.craft-anything.tools.x]` table after it is a TOML error ("cannot extend value of type inline table with a dotted key"). Setup overwrites a hand-set `approval_mode` for `rebuild_start`.
- **Hermes (YAML).** The YAML editor is hand-written and refuses a multi-line flow-style `mcp_servers` block instead of risking damage; edit that file by hand.
- **Copilot CLI.** The program drives Copilot over ACP and needs its own extra MCP config flag; the registration here only affects Copilot used by you directly.
- **Claude Code.** A Claude Code build started by the desktop app does not use this registration: the app passes its own server on the command line with `--strict-mcp-config`. The registration is for your interactive sessions.
- **Grok Build, Kimi, Copilot, Aider, ZCode as builders** are separate matters (see `mcp-server-and-modes.md`, section 6).
- **Windows.** Use the Windows home and Windows paths in every hand-written entry.

## 6. Skill files installed by setup

Setup installs a guide named `craft-anything` as `<skills folder>/craft-anything/SKILL.md` plus `references/recovery.md`. States: missing, current, outdated, foreign. A foreign `SKILL.md` of the same name (another author's) is never overwritten or removed. That guide is the investigation method; it is the vendored `craft-anything` skill of this pack. Do not install two copies under different folders for the same client.

## 7. `uninstall`

Removes entries whose command file is named `craft-anything-cli` (or `.exe`) with first argument `mcp`, and skill files carrying its own prefix; sweeps unfinished agent sessions. Keeps projects, evidence, settings, other MCP servers, unrelated skills and downloaded analysis engines. If any config is unreadable, nothing is removed and the status is `blocked` with the reason. Backup files `*.craft-anything.backup` stay; delete them yourself once you confirm the config is right. The program's own state folder is not removed; see `config-env-and-exit-codes.md`.

## 8. Writing an entry by hand

Write the program path as absolute. Plain form for a JSONC client:

```json
{ "mcpServers": { "craft-anything": { "command": "<absolute path to craft-anything-cli>", "args": ["mcp", "--all-tools"] } } }
```

Use the shape from the table (for example VS Code uses the key `servers` and `"type": "stdio"`; OpenCode uses `"mcp"` with a `command` array). Add `--restricted` for a shared or less trusted host. Never add `--allow-run` unless the owner asked for it and trusts that agent. Validate strict-JSON clients with a JSON parser, restart the app, then call `core_session_show`.
