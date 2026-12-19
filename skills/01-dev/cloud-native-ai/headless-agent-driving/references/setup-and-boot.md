# Setup and boot for driving agent CLIs

Read in step 2 of the skill. Everything needed to check an agent CLI, find where it keeps config, run a safe dry invocation, and decide what to do when an agent has no headless mode. This skill never installs anything for you: it tells you what to check and what the owner must approve.

Contents: 1 Prerequisites; 2 Check an agent is installed; 3 Pinned versions and where they were confirmed; 4 Where each agent keeps config; 5 Dry invocation in a temp directory; 6 Failure messages and fixes; 7 Windows and WSL; 8 Plan B when an agent has no headless mode; 9 What `check_agents.py` does and does not do.

## 1. Prerequisites

- A scripting language for the orchestrator (the helper script needs Python 3; it was tested on 3.12.10 only).
- The agent CLI itself, signed in once in a terminal by the person (do not sign in for them, do not read their credential files).
- An OS where the agent has a build: some are Windows-only (the analysed ZCode adapter), some are not on every OS.
- For ACP agents: nothing extra, but they need a local process (no SSH).
- A project folder that is not your own working folder.

Install commands change; do not copy install lines from this skill. Ask the agent's official docs, or the owner. If an install is needed, ask the owner first: installing runs vendor code on their machine.

## 2. Check an agent is installed

1. `python scripts/check_agents.py` (all known agents) or `--agents claude,codex`.
2. By hand: `<binary> --version`, then `<binary> --help` (or the subcommand's help: `codex exec --help`, `opencode run --help`).
3. Read the output for the flags in `agent-table.md`. A flag found in help is confirmed for that version only.
4. For sign-in, use the agent's own status command: `claude auth status --json`, `codex login status`. For agents with no status command (Grok, Kimi), only existence of the sign-in file can be checked, and "absent" means unknown.

Binary names as the analysed code searches them: `claude`, `codex`, `copilot`, `grok`, `gemini`, `agy`, `opencode`, `hermes`, `qwen`, `goose`, `maki`, `aider`, `dsh`, `devin`, `kimi`, `zcode`. A binary stored by the user wins over the usual name; a folder is ignored.

Desktop-app bundles on Windows (under `%LOCALAPPDATA%`): OpenCode may have its CLI at `Programs\ai.opencode.desktop\resources\opencode-cli.exe`; ZCode at `Programs\ZCode\ZCode.exe` with `resources\glm\zcode.cjs` beside it (run as Node). On macOS the Codex CLI can sit inside the ChatGPT or Codex app bundle. A stored Codex path that vanished after an update can be re-found in the newest sibling build folder (at most 256 entries).

## 3. Pinned versions and where they were confirmed

Nothing is pinned to "latest". Versions that appeared in the analysed material:

| Item | Version | Where it appeared |
|---|---|---|
| Claude Code rate-limit event schema | 2.1.332 | a comment in the adapter code, December 2026 |
| Copilot CLI behaviour (empty `--available-tools` restores native tools; extra MCP flag needed) | 1.0.105 | comments in the Copilot adapter |
| DeepSeek Harness headless profile reading stdin | 0.2.2-rc.1 | comment in the DSH adapter |
| ZCode desktop build | 0.17.1 | comment in the ZCode adapter (issue about a bundled runtime) |
| OpenCode | 2.x required (flags `--standalone`, `--format`) | the OpenCode adapter |
| Kimi ACP behaviour | read from the Kimi project on 2026-11-20 | comments in the Kimi adapter |

None of these was run by the author of this skill. A newer version may differ: probe.

## 4. Where each agent keeps config

These are the locations the analysed setup code used for MCP registration; they are config files, not credentials. Do not open credential files (`auth.json`, `oauth` stores, `.claude.json` account fields); use status commands.

| Agent | Config location | Home override variable |
|---|---|---|
| Claude Code | `~/.claude.json`; skills under `~/.claude/skills` | `CLAUDE_CONFIG_DIR` |
| Codex | `~/.codex/config.toml` (TOML `mcp_servers`) | `CODEX_HOME` |
| Gemini CLI | `~/.gemini/settings.json` | `GEMINI_CLI_HOME` |
| OpenCode | `opencode.jsonc` or `.json` in `$XDG_CONFIG_HOME/opencode` (default `~/.config`) | `OPENCODE_CONFIG` |
| Copilot CLI | `~/.copilot/mcp-config.json` | `COPILOT_HOME` |
| Qwen Code | `~/.qwen/settings.json` | `QWEN_HOME` |
| Hermes | `~/.hermes/config.yaml` (Windows: `%LOCALAPPDATA%\hermes`) | `HERMES_HOME` |
| Antigravity | `~/.gemini/config/mcp_config.json` | `ANTIGRAVITY_HOME` |
| Grok Build | `~/.grok/config.toml` | `GROK_HOME` |
| Devin | `devin/mcp_config.json` under the app-data or XDG folder | none seen |
| Kimi Code | `~/.kimi-code/mcp.json` | `KIMI_CODE_HOME` |
| ZCode | `~/.zcode/cli/config.json` (strict JSON) | none seen |
| DeepSeek Harness | `~/.dsh/` (profiles under `profiles/`) | `DSH_HOME` |
| Aider | `.aider.conf.yml`, `.env`, `~/.aider/oauth-keys.env` | `AIDER_*` variables |

`<appdata>` means `%APPDATA%` on Windows, `~/Library/Application Support` on macOS, `$XDG_CONFIG_HOME` (default `~/.config`) on Linux. Home on Windows: `USERPROFILE` first, then `HOME` (MSYS2 and Cygwin point `HOME` elsewhere). `~` expands to that home, and on Windows `~\` too.

To point an agent at a throwaway home for a dry run, set its override variable to a temp folder (the agent then looks signed out, which is the safe outcome).

## 5. Dry invocation in a temp directory

Goal: prove your argv, env, stdin and parser without spending money or touching a real project.

1. Create a new empty temp directory and use it as the working directory. Keep your scripts elsewhere.
2. Set the agent's home variable (table above) to a second empty temp folder, so it cannot use real config.
3. Run only `--version` and `--help` first (`scripts/check_agents.py` does this).
4. Test the parser and supervisor with a **fake agent**: a small script in your tests that prints canned stream lines for the transport (stream-json, ACP lines, plain text) and exits; add a variant that hangs, one that floods stdout, one that ignores SIGTERM.
5. A real prompt, even a trivial one, signs in and may bill: do it only with the owner's approval, in the temp directory, with the lowest limits you can set (a spend cap, a short deadline, read-only access), and record agent version and flags.
6. Afterward assert the per-run directory and the temp config files are gone.

## 6. Failure messages and fixes

| What you see | Meaning | Fix |
|---|---|---|
| "Claude Code isn't installed: the `claude` found (...) is the Claude desktop app" | PATH `claude` is the desktop app | install Claude Code separately, sign in once in a terminal |
| `claude auth status` says not logged in, or a failure containing "authenticat", "oauth", "log in", "api key", "unauthorized" | not signed in | `claude auth login` (set `CLAUDE_CONFIG_DIR` first if you use a separate dir) |
| "does not support this model" | Claude Code too old | `claude update` |
| "tools did not start in Claude Code (server status: failed)" | your MCP server did not start | run the server command in a terminal; use an absolute path |
| `MCP tool ... not found. Available MCP tools: none` | same | same |
| "requires approval, but approval policy is never" (Codex) | tool not pre-approved | pre-approve only tools your server limits |
| "no rollout found for thread id" (Codex) | session gone | start fresh with the brief |
| OpenCode "doesn't list --standalone ... looks like OpenCode 1.x" | too old | install OpenCode 2.x, remove the old package |
| "{agent} requires a local ACP connection" | SSH or ACP off | run locally, keep ACP on |
| Aider "has no model or API key set up" | would open a browser login and wait | give a model and a key in a private way |
| "This message is too long for ZCode" | argv limit | shorten, or use another agent |
| ZCode "select a model before sending a message" | model not chosen | choose once in its UI |
| "batch file arguments are invalid" | `.cmd` shim without Node | install Node or call the real binary |
| "The system keychain still has this key" | fail-closed delete | unlock the keychain and retry |

## 7. Windows and WSL

From the analysed material: on Windows `USERPROFILE` is the home; long prompts must not go through argv; `.cmd` shims need their interpreter; Windows has no `SIGTERM` for a process group, so use a Job Object or `taskkill /T` (and `/F` after the grace); a Claude Code build can only run if `claude` is the CLI. The extended path prefix `\\?\` broke one agent client (Hermes): strip it when it names the same file.

Windows terminal facts, general knowledge not from the analysed repos (verify): `shutil.which` returns the `.cmd` or `.exe` actually found; `subprocess` can run a `.cmd` from an argument list but quoting rules differ from POSIX, so test arguments that contain quotes or `%`.

WSL, general knowledge not from the analysed repos (verify with `wsl --help`): an agent installed inside WSL is a Linux process; start it from Windows as `wsl.exe -e <program> <args>` (or with `--cd <linux path>`), pass the prompt through stdin, and translate paths (`wslpath`) yourself. Windows and WSL keep **separate** home folders and PATH, so an agent signed in on one side is not signed in on the other, and its MCP server command must exist on the side where the agent runs. Variables cross the boundary only if listed in `WSLENV`. Do not put the project on the Windows drive when the agent runs in WSL and does heavy file work (slow); and never run a Windows `claude.exe` on a WSL path.

## 8. Plan B when an agent has no headless mode

In order:

1. Does it speak ACP? (`<agent> --help` mentioning `acp`, `--experimental-acp`, or an `agent ... stdio` mode.) Use the ACP client (`acp-client.md`).
2. Does it have a print or exec mode with a stream format? Check `--help` for `-p`, `--print`, `exec`, `--output-format`, `--format json`.
3. Does it take a message file or stdin? Use the plain adapter **only** if the mode is non-interactive; read the answer from stdout.
4. Use the vendor's API directly with your own loop and the spend gate (`secrets-and-spend.md`); you then own tools, approvals and context.
5. Do not drive a TUI by simulating keystrokes. If nothing above works, refuse: tell the owner this agent cannot be driven headless and which agents can.
6. If the only headless mode turns approvals off, step 5 of the skill applies: refuse or ask the owner.

## 9. What `check_agents.py` does and does not do

Does: finds binaries on PATH, runs `<binary> --version` and `<binary> [subcommand] --help` with a short timeout, closed stdin and an empty temp working directory, searches the help text for flag hints, flags a desktop-app `claude`, prints a table or JSON. Does not: run a prompt, use the network, install, download, edit any config, or read any credential file. Treat an unexpected `--version` output as "found, version unknown".
