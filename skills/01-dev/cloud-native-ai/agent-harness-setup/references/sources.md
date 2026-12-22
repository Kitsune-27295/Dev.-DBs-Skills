# Sources, licences and limits

Read when auditing where a fact came from. Retrieved 2026-12-22. All text here is written for this skill; no code or prose was copied.

| Source | Status | Contributed |
|---|---|---|
| https://code.claude.com/docs/en/hooks.md | full text downloaded; hook fields, failure and timeout sections read by search | exit codes, `onFailure` and its minimum version, Windows shell behaviour |
| https://antigravity.google/docs/hooks | page text extracted; file locations, events, tools, input, output and failure sections read | `.agents/hooks.json`, fail-open behaviour, payload, decisions, `cmd.exe` |
| `affaan-m/ECC` 2.2.3 (MIT, © 2026 Affaan Mustafa), local archive | about 30 of 5,263 files | plan, state, doctor and uninstall around installs; one thin adapter per host; least agency and event logging |
| `INK-Q/agy-fast` 0.4.0 (MIT, © 2026 agy-fast contributors), local archive | manifest, hooks, rules, security docs, parts of `src/` | counterexample: a write boundary based on a model-supplied `cwd`, batched write and shell tools that a narrow matcher misses |
| A short video on staged LLM integration (third party, no licence), via a written summary | summary only | the order of model-facing layers and "prompt changed, evals skipped" |

## Not adopted

Large skill and agent catalogues; inline `node -e` bootstraps; environment switches that turn guards off; automatic memory; `curl | sh` or `irm | iex` installers; skip-permissions flags; semantic cache and routing by default; any performance figure from the plugin's README (author's claim, not reproduced).

## Checked on one machine

Windows 11, Python 3.12: `selftest` (22 checks) passes; the Antigravity command line with the `call ` prefix runs under `cmd /c`, and without it did not start.

## Not verified

No probe ran inside Claude Code or Antigravity. Unconfirmed: Antigravity tool names for MCP and edits in the installed build, hooks in its subagents and headless mode, whether it loads `AGENTS.md`, the `mcp__.*` matcher on a given Claude Code version, macOS and Linux behaviour.
