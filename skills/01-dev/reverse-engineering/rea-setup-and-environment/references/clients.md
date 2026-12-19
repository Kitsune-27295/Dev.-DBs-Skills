# REA client registration: the 45-client matrix, shapes and rules

Read when you must register REA in a specific coding agent, explain where a client keeps its MCP config, repair a `stale`, `foreign` or `invalid` registration, or work around a client limit (tool count, timeout, Claude Desktop on Windows). For anything not listed here, run `rea setup --help`, `rea mcp add --help`, `rea doctor --client <id> --json` and read the plan: they are the live truth.

## Contents
- How to choose and run
- Client matrix (45 ids)
- What setup writes (shapes by format)
- Launcher, ownership and states
- Backups and transactions
- Client deadlines and catalog limits
- Claude Code
- Claude Desktop on Windows (MSIX)
- Verification status and not confirmed

## How to choose and run

1. Pick the `--client` id from the matrix (aliases and `-`/`_`/space are normalised: `claude-code`, `github-copilot`, `gemini`, `grok`, `kilocode`, `kimi`, `kiro`, `mastra`, `pi-agent`, `hermes-agent`, `cline-vscode`, `codeium`, `cascade`, `factory`, `droid`). Without `--client`, setup shows a picker (interactive TTY only).
2. Always preview: `rea setup --client <id> --dry-run --json` (status `planned`, exit 0). Add `--skill=false` to leave the bundled skill alone, `--skill-client <id|shared>` to choose where the skill goes (it replaces the whole destination list).
3. Apply only after approval: `rea setup --client <id> --yes`. Without `--yes` and without a TTY the result is `needs_confirmation` (exit 1, nothing written). Cancel is exit 0. `--yes` alone touches only registrations REA already owns; `--all-detected` adds every detected client. `--client` and `--all-detected` combine as a union.
4. Fully quit and restart the client. Desktop apps (Claude Desktop, Cursor, Windsurf, VS Code): quit from the menu, and on Windows also from the tray icon.
5. Project scope: setup writes **user scope only**. For a project file use `rea mcp add --agent <id> --no-global` (Claude Code writes `.mcp.json`) and remove it later with `rea uninstall --project <dir>`.
6. Minimum npm release per client (docs): `droid`, `dsh`, `kimi`, `qoder`, `trae`, `workbuddy`, `zcode` 6.5.0; `freebuff` 6.8.0; `lm_studio` above 6.8.0; the five `cline_*`, `kiro`, `mastracode`, `zed`, `amp`, `mcporter`, `fx`, `junie`, `goose`, `kilo` above 6.9.0; `vibe` above 7.0.0; `muse` and `pi` declare none (a documentation gap). `mcporter` is never auto-selected.
7. A client that is not listed (or `grok_bot`, a hosted connector): register manually over stdio with an **absolute** `node` path and the absolute `rea.mjs` path followed by `mcp`, or keep using the CLI. Grok Bot: ask it in chat to add a custom MCP server named `rea` running `npx -y rea-agents@<version> mcp`, with no credentials in the command.

## Client matrix (45 ids)

`H` = home folder, `XDG` = `$XDG_CONFIG_HOME` when absolute else `H/.config`, `APPDATA` = roaming app data (Windows). "Key" is the container of server entries. Format names are REA's dialects (section "What setup writes").

| id | Config file | Key / format | Notes |
|---|---|---|---|
| `claude_code` | `$CLAUDE_CONFIG_DIR/.claude.json` or `H/.claude.json` | `mcpServers` (strict JSON) | skill in `.../.claude/skills`; managed policy files override (see Claude Code) |
| `claude_desktop` | mac `H/Library/Application Support/Claude/claude_desktop_config.json`; Linux `XDG/Claude/...`; Windows: three possible places (see MSIX section) | `mcpServers` | quit the app first |
| `codex` | `$CODEX_HOME/config.toml` or `H/.codex/config.toml` | TOML `[mcp_servers.rea]` (+ `.env`) | project file `.codex/config.toml` only for trusted projects; tool timeout default 300 s |
| `cursor` | `H/.cursor/mcp.json` | `mcpServers` | skill via shared `H/.agents/skills` |
| `codebuddy` | `H/.codebuddy/mcp.json` | `mcpServers`, stdio only | skills `H/.codebuddy/skills` |
| `cline` (CLI) | `~/.cline/data/settings/cline_mcp_settings.json` (overrides `CLINE_MCP_SETTINGS_PATH`, `CLINE_DATA_DIR`, `CLINE_DIR`) | `mcpServers`, command nested under `transport` | IDE variants below; relative overrides refused |
| `gemini_cli` | `$GEMINI_CLI_HOME/.gemini/settings.json` or `H/.gemini/settings.json` | `mcpServers` | auto-detect of `.gemini` is shared with Antigravity: pass `--client gemini_cli`; timeout default 600 s |
| `windsurf` | the Devin file below | `mcpServers` | aliases `codeium`, `cascade` |
| `devin` | Windows `APPDATA/devin/mcp_config.json`; else `XDG/devin/mcp_config.json` | `mcpServers` | also reads `.devin/mcp_config.json` in a project |
| `opencode` | `opencode.json` or `opencode.jsonc` in `$OPENCODE_CONFIG_DIR` or `XDG/opencode` | `mcp` (`type: local`) | layered with system files (read-only); V1 `mcp.rea`, V2 `mcp.servers` |
| `antigravity` | `H/.gemini/config/mcp_config.json` | `mcpServers` | skill `H/.gemini/config/skills`; timeout 180 s |
| `copilot_cli` | `$COPILOT_HOME/mcp-config.json` or `H/.copilot/mcp-config.json` | `mcpServers`, adds `type:"stdio"` and `tools:["*"]` | alias `github-copilot`; project `.github/mcp.json`, `.mcp.json` |
| `commandcode` | `H/.commandcode/mcp.json` | `mcpServers` with `transport:"stdio"`, `enabled:true` | |
| `qwen_code` | `$QWEN_HOME/settings.json` or `H/.qwen/settings.json` | `mcpServers` | `${PATH}` expressions are not expanded; workaround `env: node: No such file` is an absolute node path |
| `kimi` | `$KIMI_CODE_HOME/mcp.json` or `H/.kimi-code/mcp.json` | `mcpServers`, no `type` | tool timeout 450000 ms |
| `vscode` | `<VS Code user dir>/mcp.json` (alias `vscode_local`: the deprecated Local harness) | `servers` + `type:"stdio"` | for the current Copilot harness use `copilot_cli` |
| `trae` | Windows `APPDATA/Trae/User/mcp.json`; mac `H/Library/Application Support/Trae/User/`; Linux `XDG/Trae/User/` | `mcpServers` | skills `H/.trae/skills` |
| `workbuddy` | `H/.workbuddy/mcp.json` | `mcpServers`, stdio only | skills `H/.workbuddy/skills` |
| `lm_studio` | `<LM Studio home>/mcp.json`; home = path in `H/.lmstudio-home-pointer`, else `H/.cache/lm-studio` if it exists, else `H/.lmstudio` | `mcpServers` (strict) | an unreadable pointer is an error |
| `grok_build` | `$GROK_HOME/config.toml` or `H/.grok/config.toml` | TOML `[mcp_servers.rea]` | alias `grok` |
| `omp` | `<agent dir>/mcp.json`, agent dir `H/.omp/agent` (`PI_CONFIG_DIR`, `OMP_PROFILE`, `PI_CODING_AGENT_DIR`) | `mcpServers` + `type:"stdio"` | |
| `pi` | `$PI_CODING_AGENT_DIR/mcp.json` or `H/.pi/agent/mcp.json` | `mcpServers` + `type:"stdio"` | project `.pi/mcp.json` needs a trusted project |
| `hermes` | `<hermes home>/config.yaml` (`HERMES_HOME`; Windows `%LOCALAPPDATA%\hermes`) | YAML `mcp_servers` | timeout 300 s |
| `qoder` | `$QODER_CONFIG_DIR/settings.json` or `H/.qoder/settings.json` | `mcpServers` | skills `.../skills` |
| `droid` | `$FACTORY_HOME_OVERRIDE` or `H` + `/.factory/mcp.json` | `mcpServers` | aliases `droid`, `factory` |
| `zcode` | `H/.zcode/cli/config.json` (fallback `H/.agents/mcp.json`) | `mcp` | uninstall will not remove the last native server if that would activate the fallback |
| `dsh` | `$DSH_HOME/cordis.patch.yml` or `H/.dsh/cordis.patch.yml` | Cordis YAML entry `id: rea-mcp` | an unknown expression is kept ("retained"); use `--tool-families session --no-skill`; keep `full` catalog |
| `freebuff` | `H/.agents/mcp.json` | `mcpServers` | shared with other agents; not verified with the native app |
| `cline_vscode`, `cline_vscode_insiders`, `cline_vscodium`, `cline_cursor`, `cline_windsurf` | `<editor user dir>/globalStorage/saoudrizwan.claude-dev/settings/cline_mcp_settings.json` | `mcpServers` | the editor's own data folder name differs per variant |
| `kiro` | `$KIRO_HOME/settings/mcp.json` or `H/.kiro/settings/mcp.json` (+ `agents/*.json`) | `mcpServers` | `KIRO_HOME` ignored if it is a root, home or ancestor |
| `mastracode` | `H/.mastracode/mcp.json` | `mcpServers` | alias `mastra`; `MASTRACODE_DISABLE_MCP` blocks it |
| `zed` | mac `H/.config/zed/settings.json`; Windows `APPDATA/Zed/settings.json`; Linux `XDG/zed/settings.json` or Flatpak | `context_servers` | timeout 60 s (max 600) |
| `amp` | `H/.config/amp/settings.json` or `.jsonc` (both present = error) | literal key `amp.mcpServers` | project scope unsupported with `--no-global` |
| `mcporter` | `$MCPORTER_CONFIG`, else `XDG/mcporter/mcporter.json[c]`, else `H/.mcporter/` | `mcpServers` | |
| `fx` | `$FX_HOME/mcp.json` or `H/.fx/mcp.json` | `type:"local"`, command array | private profile: folder 0700, file 0600; relative `FX_HOME` refused |
| `junie` | `$JUNIE_HOME/mcp/mcp.json` or `H/.junie/mcp/mcp.json` | `mcpServers` | `JUNIE_MCP_DEFAULT_LOCATIONS=false` blocks it |
| `goose` | Windows `APPDATA/Block/goose/config/config.yaml`; else `XDG/goose/config.yaml` (or `$GOOSE_PATH_ROOT/config/config.yaml`) | YAML `extensions.rea` | system layers read-only; timeout 300 s |
| `kilo` | `$XDG_CONFIG_HOME/kilo` or `H/.config/kilo` (all OS) | `mcp.rea` (`type:"local"`) | aliases `kilo`, `kilocode`; `KILO_CONFIG_CONTENT` never edited |
| `muse` | `XDG/muse/settings.json` | `type:"stdio"`; needs `schema_version: 1` | refuses both `mcp_servers` and `mcpServers`; not verified in a native session |
| `vibe` | `$VIBE_HOME/config.toml` or `H/.vibe/config.toml` | TOML `[[mcp_servers]]` name `rea` | `enable_mcp=false` blocks it |
| `grok_bot` | not a file | unsupported | manual chat step (see above) |

Shared skill folder: `H/.agents/skills` is read by Cursor, Windsurf, Command Code, Cline, Kimi, Qwen, Vibe, Grok Build, Pi and FreeBuff. With no client chosen setup offers it (default No).

## What setup writes (shapes by format)

The server key is always `rea`. Add an `env` block only when provider settings exist.

| Dialect | Block |
|---|---|
| default (json, claude_desktop, cursor, codex TOML, grok, hermes) | `command`, `args`, optional `env` |
| `vscode`, `omp`, `pi`, `copilot_cli` | the default plus `"type":"stdio"` (copilot also `"tools":["*"]`) |
| `muse` | `type`, `command`, `args` |
| `commandcode` | `transport:"stdio"`, `command`, `args`, `enabled:true` |
| `vibe` | `name:"rea"`, `transport:"stdio"`, `command`, `args` |
| `opencode`, `kilo`, `fx` | `type:"local"`, `command` is ONE array (exe plus args), `enabled`, env under `environment` |
| `goose` | `type:"stdio"`, `cmd`, `args`, `name`, `envs` (`env` is an alias; both together is an error) |
| `cline` | the command nested in `transport:{type:"stdio",command,args,env}` |

Rewrites keep the user's unrelated fields, comments (JSONC, TOML, YAML editors) and other servers, and replace only managed keys. JSONC is tolerated by `json`, `vscode`, `opencode`, `commandcode`, `omp`, `amp`, `zed`, `kilo`; `fx` and `copilot_cli` are rewritten without comments; `claude_code`, `muse`, `kimi`, `lm_studio`, `mastracode`, `pi` and `zcode` are strict JSON.

## Launcher, ownership and states

- **Launcher:** setup writes the absolute `node` (or `bun`) executable, the absolute `rea.mjs` script and `mcp`. On macOS/Linux it may write a managed shim with a fallback runtime and prefers stable aliases of the same file, skipping transient paths (`fnm_multishells`, `XDG_RUNTIME_DIR`). **It never writes `npx` or `bunx`.** A registration in the old `npx -y rea-agents@<version> mcp` form is only recognised, and always reported `stale`. A manual `--command` string is split on spaces with single or double quotes; backslashes are literal; an empty executable, an unclosed quote, NUL or an `http(s)` URL is refused.
- **Why absolute:** a client started from an app or IDE can have a different `PATH` than your terminal, and the `#!/usr/bin/env node` shebang of an npm shim searches `PATH` even when the shim path is absolute.
- **Ownership** is decided by the saved launcher, not by a marker. `owned` (points at this or another installed `rea-agents`, or a removed npx cache), `foreign` (another package or an unrecognised command), `unknown` (relative paths, unresolvable symlink, `${PATH}` expressions). Setup refuses to overwrite a `foreign` or `unknown` entry named `rea`: rename or remove it by hand first. This check happens before any backup or write.
- **Doctor states** per client: `aligned`; `stale` (foreign launcher, a package runner such as npx, another installation, a pinned version different from the installed one, disabled entry, duplicates, deadlines to raise); `unknown`; `missing`; `invalid` (parse error, wrong transport, non-string env); `manual` (no automatic writer or managed policy). The word "drifted" is not a state. Read `command_identity` (`owned`/`foreign`/`unknown`) separately from `state`.
- `registration_environment:<client>` is informational: doctor used this terminal's environment because the client file does not record the provider variables. It never changes `healthy`.

## Backups and transactions

Before rewriting an existing file that will change, setup copies it to `<config>.rea.backup` (mode 0600, exclusive create). If that name already holds different bytes it uses `<config>.rea.backup.<sha256-of-original>.recovery`; if it holds the same bytes it reuses it. Then it writes, re-reads with symlinks rejected, and verifies the effective registration; if verification fails it restores the original. If nothing changes it reports `unchanged` and writes no backup. On Windows the 0600 mode is only requested. A concurrent edit of the same file is detected (`conflict`) and the newer file is preserved: do not edit client config while setup runs. The very first write of a new file needs a filesystem that supports hard links.

## Client deadlines and catalog limits

- REA recommends a client tool deadline of the provider allowance plus 120 s: **450 s** by default (Ghidra cold start is 330 s). Setup raises, never lowers, the client's own value where it can: Codex `tool_timeout_sec` (+ `startup_timeout_sec` 30, seconds, not milliseconds), Kimi `toolTimeoutMs`, Grok Build `startup_timeout_sec`, DeepSeek Harness `toolCallTimeoutMs`, Cline `timeout` (s, 1 to 3600, default 60), Zed `timeout` (s, max 600), Antigravity `timeoutSeconds` (180), Hermes and Goose (300), Gemini CLI `timeout` (ms). `REA_JADX_OPERATION_TIMEOUT_MS` does not add to it; `update_analysis_settings` never changes a client deadline.
- Host message `timed out awaiting tools/call` is the client's deadline, not REA's `provider_timeout`. Do not repeat the same call; raise the client deadline (in the registration) or reduce the work.
- Tool-count limits: VS Code Copilot 128 tools per request, Windsurf 100 in total. Fix with `rea setup --client <id> --tool-families <list including session>` and/or `--tool-catalog-profile hot-cold` (needs a client that re-reads tools after `list_changed`; Codex 0.165.0 additionally needs `mcp_tool_list_changed = true`; DeepSeek Harness 0.2.0-rc.2 must stay on `full`). To restore every tool, delete `REA_MCP_TOOL_FAMILIES` from the registration and restart.
- A client that fails with `Server-sent event exceeded the 1048576 byte limit` needs `REA_MCP_OUTPUT_SCHEMA_PROFILE=compact` and `REA_MCP_TOOL_CATALOG_PROFILE=full` in the registration (full catalog about 4.1 MB, compact about 0.6 MB).
- Codex approval is the client's decision: `MCP tool call requires approval, but approval policy is never` is not an REA fault and no reason to run setup again. Do not weaken the client's approval policy to make it go away; ask the owner.

## Claude Code

- Default: `mcpServers.rea` in `~/.claude.json` and the skill in `~/.claude/skills` (user scope, every project).
- Managed policy wins: `managed-mcp.json` and `managed-settings.json` (Windows `C:\Program Files\ClaudeCode`, mac `/Library/Application Support/ClaudeCode`, Linux/WSL `/etc/claude-code`); even an empty managed map overrides user entries. Doctor reports `manual`.
- Separate profile: `CLAUDE_CONFIG_DIR=<dir>` for both `rea setup --client claude_code` and every later `claude` and `rea doctor` call (PowerShell: set `$env:CLAUDE_CONFIG_DIR`, run, restore).
- One project only: install REA without registering it, then in that project, with `CLAUDE_CONFIG_DIR` unset: `claude mcp add --scope local rea -- "<absolute node>" "<absolute rea.mjs>" mcp` (no skill is installed; `rea doctor`, `uninstall`, `update` do not see local scope; remove with `claude mcp remove --scope local rea`). Avoid `--scope project`: it writes `.mcp.json` into the repository. This limits discovery, not what a shell command can do.
- Verify: `claude mcp list`, `rea doctor --client claude_code --skill --json`, then `binary_session` with `{}` in a session.
- With a non-first-party `ANTHROPIC_BASE_URL`, tool search can be off and the full catalog is about 120k tokens; use `--tool-families` or the hot-cold profile (documented; live session not verified).

## Claude Desktop on Windows (MSIX)

The app may keep its config in one of three places, and an app that is running can rewrite the file from memory and drop the entry.

1. Classic install: `%APPDATA%\Claude\claude_desktop_config.json`.
2. MSIX private copy: `%LOCALAPPDATA%\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\Claude\claude_desktop_config.json`.
3. Moved data: `%LOCALAPPDATA%\Claude-Data\<package family, lower case>\claude_desktop_config.json` (families seen: `claude_pzs8sxrjxfjjc`, `anthropicpbc.claude_fnn82j28hfe8t`).

REA resolves this itself and **refuses with an error** (it never guesses) when: the `Packages` folder is unreadable; an unknown Claude package family exists; more than one package exists; a `Claude-3p` folder (third-party deployment) exists next to moved data; an orphaned `Claude-Data` folder exists with no package; or the `AnthropicPBC...` family was never launched once. In all of these, doctor marks `claude_desktop` invalid and `rea uninstall` aborts before removing anything.

**Terminal rule:** a terminal started inside the app (for example the Code tab) sees redirected copies of `%APPDATA%` files. Setup, uninstall and `mcp add` detect this (`processView` redirected or unknown) and refuse. Quit Claude Desktop completely (tray icon too), open a normal terminal from the Start menu, then run the command. A runtime or script that lives under `...\Packages\<family>\LocalCache\...` is refused as a launcher: install Node and REA from a normal terminal (`npm install --global rea-agents`).

Claude Desktop on macOS "disclaims" privacy permissions, so Hopper automation through it can fail (Apple Events); register REA in Claude Code or Terminal instead (doctor advisory `registration_apple_events:claude_desktop`).

## Verification status and not confirmed

- The matrix has **no "verified" flag in the REA source**. The REA documents say loading was observed for CodeBuddy and WorkBuddy; they say Trae, FreeBuff, Muse (native session), the Claude Desktop Store build for setup/uninstall, Copilot CLI on Windows, DeepSeek live sessions, Unsloth and LM Studio on Linux/Windows were **not verified**, and the Zed, Kiro, Mastra and Amp rows follow each client's documentation without a run.
- The exact JSON written for `dsh`, the Cordis expression handling, the Kilo and Hermes home resolution and the shim format of the managed launcher were not read in full: **not confirmed**. Rely on the dry-run plan.
- Client versions named above (Codex 0.165.0, Copilot CLI 1.0.95, DeepSeek Harness 0.2.0-rc.2) are the ones REA's documents mention, not versions this skill tested.
- CLI flag spelling: the setup flags used here appear verbatim in REA's installation and CLI documents; the author of the batch reports inferred kebab-case for the rest from a camelCase schema. Run `rea <command> --help` before using a flag not shown in this skill.
