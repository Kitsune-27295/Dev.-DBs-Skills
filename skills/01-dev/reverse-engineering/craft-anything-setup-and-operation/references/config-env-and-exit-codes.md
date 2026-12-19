# Configuration, key storage, environment variables, exit codes and state folders

Read when you must find where Craft Anything keeps state, store or rotate a provider key, set an environment variable, isolate a test install, or interpret an exit code. Facts from the engine, `ai` and CLI crates at workspace version 0.7.0.

## Contents
- 1. Where state lives
- 2. `config.toml` layout
- 3. Key storage
- 4. Environment variables
- 5. Exit codes and output channels
- 6. Project folder layout

## 1. Where state lives

The state folder (settings, `ai-keys.toml`, logs, engine store, project index) is chosen in this order:

1. a process-locked override used by the nightly build (its profile id is `ai.storyteller.craft-anything.nightly`);
2. `CRAFT_ANYTHING_CONFIG_DIR`;
3. a `portable.txt` file beside the executable: then `CraftAnythingData` beside the executable;
4. the platform config folder plus `craft-anything`: `%APPDATA%\craft-anything` on Windows, `~/Library/Application Support/craft-anything` on macOS, `$XDG_CONFIG_HOME/craft-anything` (default `~/.config/craft-anything`) on Linux.

To test without touching the real state, set `CRAFT_ANYTHING_CONFIG_DIR` to an empty scratch folder and `CRAFT_ANYTHING_NO_KEYCHAIN=1`. The variable is refused in the nightly profile. The desktop app also keeps `desktop.log` and crash/renderer marker files beside the settings (`starting`, `renderer`, `chosen-renderer`, `app.ron`).

An unreadable `config.toml` is renamed `config.toml.broken`; a config written by a newer version is read but never rewritten.

## 2. `config.toml` layout

Top-level keys seen in the docs: `version`, `language`, `renderer` (`automatic`, `dx12`, `warp`, `vulkan`, `gl`), `deep_mode`, `runtime_study` (off by default), `default_projects_dir`, `project_folders`, `questions` (`ask` or `decide`), `[build]` (`good_enough`, `max_rounds`, `web_widths`, `max_pages`, `parallel`, `command_limit_minutes`, `spending_limit_usd`), `engines.tools.<id>`, `engines.ghidra.install_dir` and `java_home`. The exact set of keys is not confirmed; list what your version accepts from the app's Settings or by reading the file read-only.

AI section (example of the file's own documentation, abbreviated):

```toml
[ai]
fallback_chain = ["Claude", "OpenRouter", "Local Llama"]

[[ai.backends]]
name = "Claude"
kind = "anthropic"          # anthropic | openai | openrouter | gemini | openai_compatible | agent_cli
model = "<model id>"
effort = "high"             # low | medium | high | xhigh | max (nearest level below if unsupported)
tools = "auto"              # auto | lean | full

[ai.roles]                  # lead, worker, reviewer, builder, extractor
lead = "Claude"
```

Per-backend optional keys: `fallbacks_enabled`, `react_fallback`, `max_turns`, `context_tokens`, `requests_per_minute`, `timeout_secs`, `command` (program to run), `args` (extra arguments before the prompt), `cli_model`, `cli_thinking`, `cli_context`, `cli_reasoning_effort`, `acp`, `config_dir`, and `[ai.prices."<model>"]` with `input_per_mtok`, `output_per_mtok`. `craft-anything-cli ai add` accepts five kinds (not `gemini`); a Gemini backend is added by editing the file or in the app. The default role rules: lead is the first enabled non-agent backend, builder the first agent CLI. Do not hand-edit this section while the app runs; use `craft-anything-cli ai ...` (`list`, `detect`, `add`, `remove`, `key`, `on`, `off`, `program`, `model`, `effort`, `models`, `tools`, `test`) and probe `ai --help`.

MCP plugins (`[[plugins.mcp]]`: `id`, `name`, `command`, `args`, `consent`, `enabled`, `env`, `url`, `headers`) run foreign code: add one only with the owner's approval, never with `consent = false` on your own initiative. `env` and `headers` are hidden by `plugins_list` and `settings_show`.

## 3. Key storage

Lookup order for a backend's key: OS keychain (service `ai.storyteller.craft-anything`, account = backend name), then the file `ai-keys.toml` in the state folder (mode 0600, labelled as a fallback store), then the provider's environment variable. Setting a key writes the keychain and removes the file copy; if the keychain is unavailable it writes the file. Keychain calls have a 3 s deadline, so a locked keychain does not hang the app. Deleting is fail-closed: if the keychain still holds the key the delete reports an error and touches nothing. A file that is unreadable or not UTF-8 is never overwritten.

Rules to follow:
- Give a key only through `craft-anything-cli ai key ... --key-env NAME` or `--key-stdin` (limit 64 KiB; confirm with `ai key --help`), or the app's Settings. Never as a command-line value and never in a chat message.
- The tool `assets_key_set` takes the key as a tool parameter, so the key passes through the model's context and the transcript. Do not call it; use the app or `ai key`.
- The program never reads, copies or stores credentials of coding agents (Claude, Codex, Copilot, Grok, Kimi). Sign in with each agent's own login command.
- Environment variables read for provider keys: `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `OPENROUTER_API_KEY`, `GEMINI_API_KEY`, `XAI_API_KEY`, `OPENCODEGO_API_KEY` or `OPENCODE_GO_API_KEY`, `MOONSHOT_API_KEY`; asset keys use `assets:<provider>` (fal.ai: `assets:fal`) with the provider's own variable as fallback.
- Logs, results and the journal redact fields named like secrets, and API error logs keep only the status and known error codes. Still treat any log as sensitive.

## 4. Environment variables

| Variable | Meaning |
|---|---|
| `CRAFT_ANYTHING_CONFIG_DIR` | state folder (section 1) |
| `CRAFT_ANYTHING_LOG` | log level `off error warn info debug trace`; `--log` wins; an empty value counts as unset |
| `CRAFT_ANYTHING_NO_KEYCHAIN` | `1` skips the OS keychain |
| `CRAFT_ANYTHING_AGENT` | set by the app in agents it starts: `deep` or `clean-room` (do not set it by hand) |
| `CRAFT_ANYTHING_MCP_ALL_TOOLS`, `_RESTRICTED`, `_ALLOW_WEB`, `_ALLOW_CAPTURE`, `_MAX_RESPONSE_BYTES` | server options (`mcp-server-and-modes.md`); none exists for `--allow-run` |
| `CRAFT_ANYTHING_RENDERER` | `software` (WARP on Windows) when the window does not open; also `WGPU_BACKEND`, `WGPU_ADAPTER_NAME`, `WGPU_POWER_PREF`, `WGPU_DX12_COMPILER` |
| `CRAFT_ANYTHING_NO_DESKTOP_INTEGRATION` | `1`, `true` or `yes`: the AppImage does not install launcher entries |
| `CRAFT_ANYTHING_REQUIRE_WINRES` | `1`: a missing Windows resource compiler fails the build instead of warning |
| `CRAFT_ANYTHING_BUILD_CHANNEL`, `_VERSION`, `_BUILD_SHA`, `_BUILD_DATE` | release engineering; leave unset |
| `CRAFT_E2E` | `1` enables a live rebuild test that spends agent usage; never set it casually |
| `CRAFT_FONTS_DIR`, `CRAFT_FONTS_REQUIRED` | release font bundle |
| `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, `GROK_HOME`, `KIMI_CODE_HOME`, `DSH_HOME`, `OPENCODE_CONFIG` and the rest of the list in `clients-and-setup.md` | where each agent app keeps its config; honored by `setup` |
| `ALL_PROXY`, `HTTPS_PROXY`, `HTTP_PROXY`, `NO_PROXY` | used for engine downloads |

The app removes `CLAUDECODE`, `CLAUDE_PID`, `CLAUDE_EFFORT`, `CLAUDE_AGENT_SDK_*`, `CLAUDE_PREVIEW_*` and `CLAUDE_CODE_*` (except `CLAUDE_CODE_USE_*`) from the environment before it starts Claude Code as a builder, so a run launched from inside Claude Code behaves like a standalone one.

## 5. Exit codes and output channels

| Code | Meaning |
|---|---|
| 0 | success (`doctor`: healthy) |
| 1 | the command failed (a structured error), or `doctor` found a problem, or `setup` needs confirmation and has no terminal |
| 2 | usage error (unknown option, repeated option, missing target, `--deep` with `--clean-room`, `mcp` without process stdio) |
| 130 | interrupted (a second Ctrl-C exits at once); the project's usage doc also gives 128 plus the signal |

Results go to stdout, errors and progress to stderr; a failure prints `{"error": {"code","message","remediation","details"}}` on stdout and `error: <message>` on stderr. JSON is indented on a terminal and one line with `--compact`. `--format` or `--output-format` is one of json, jsonl, md, text, csv, tsv; `--output-format` always applies even if the tool has its own `--format`. CSV and TSV cells starting with `=`, `+`, `-`, `@`, tab or carriage return get a leading apostrophe against spreadsheet formula injection. Keys never go in the command line: `ai key` has no value option.

## 6. Project folder layout

New projects go in `Documents/Craft Anything` (fallback `~/Craft Anything`), one folder per project (slug of at most 40 characters): `craft.json` (manifest, version 11; a newer version opens read-only), `capture/` (what was recorded), `reference/` (user pictures), `app/` (the generated project, its own git repository), `checks/round-N/`, `investigation.cany/` (evidence, memory, journal), `inbox/` (locks, pending questions and approvals, `spending-holds.json`, `build-progress.json`), `attachments/`, `usage.json`, `feed.json`, `questions.json`, `pinned/`, `build-activity.log`. `craft.json` fields for budgets and approvals belong to the person; do not edit them by hand while a build runs, and use the project tools (`project_build_budget`, `project_approvals_set`) instead. `delete` removes only what the program created and never the user's own files.
