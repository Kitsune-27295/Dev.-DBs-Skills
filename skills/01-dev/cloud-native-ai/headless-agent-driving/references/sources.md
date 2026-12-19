# Sources: headless-agent-driving

Dates are when the material was really read. Nothing was copied: facts, flag names and field names (interfaces) are restated in this pack's own words, and quotes stay under about 15 words.

| Source | Read | Licence | Contributed | Not adopted |
|---|---|---|---|---|
| Craft Anything (`storytold/craft-anything`), `crates/ai/src/cli_agents/` (runner, adapters for Claude Code, Codex, Gemini CLI, OpenCode, Antigravity, Aider, DSH, ZCode, Copilot, Grok, Kimi; ACP client; grants table), `keys.rs`, `detect.rs`, `http.rs`, `failure.rs`, `claude_cost.rs`, `unfinished.rs`, `rebuild/ledger.rs`, `rebuild/limits.rs`, `agent.rs` | production code read by analysis agents, December 2026 (batch report craft-05); the Kimi adapter cites a Kimi project read 2026-11-20 | MIT OR Apache-2.0 (repository licence files; no per-file SPDX) | per-agent invocation, ACP state machine, grants table idea, refusals, key store order, spend gate, supervision, failure taxonomy, unfinished-session sweep | The product's UI texts ("Settings -> AI"), the `app/` folder and tool names, the cards, issue numbers as authority, and every price and model id in its tables |
| Craft Anything `crates/ai/src` outline and `rebuild/`, `providers.rs`, `ssh.rs`, `openai.rs` (batch reports craft-02, craft-06, craft-07) | December 2026, partly by structure | same | provider variables, local server list, window probes, SSH rules, the `CRAFT_ANYTHING_AGENT` idea (an inherited variable that carries the run's mode to tools the agent starts), builder tools | Default model ids and prices ("checked 2026-10"), the stack catalogue, product workflow |
| Craft Anything `crates/setup`, `crates/mcp`, `docs/` (batch report craft-03) | December 2026 | same | config locations per agent, `doctor` idea, host quirks (Codex does not reload tools; Claude Code output limit), known failure messages | The 24-client registration engine and its backup and rollback code (a different skill) |
| Craft Anything `README`, `AGENTS.md`, grants and maturity statements (batch report craft-01) | December 2026 | same | maturity admissions ("not verified live") | Org-wide rule text copied from another repository (data, not adopted), brand assets (ArtCraft marks are not open source) |
| Live probe on the author's machine | 2026-12-19 | n/a | `claude --version` printed 2.1.241 (Windows 11, npm shim `claude.CMD`); `claude --help` listed `--output-format`, `stream-json`, `--strict-mcp-config`, `--mcp-config`, `--allowedTools`, `--disallowedTools`, `--resume` and did not list `--permission-prompt-tool`; no other agent CLI was installed there | nothing else was run |
| `scripts/check_agents.py` | written for this skill | pack licence | n/a | n/a |

## Claims to treat with caution

- The orchestrator's own docs say Codex "hasn't been verified on a real install yet" and Kimi "hasn't been run live". The Kimi adapter's author notes that no real run proved the tools of the orchestrator's server reach the session.
- Antigravity runs with `--dangerously-skip-permissions` in the analysed orchestrator: documented here as a hazard, never as a recipe.
- OpenCode `--auto` and Hermes `-z` are named as approval-off switches in the reports; they are listed to be avoided.
- Windows and WSL paragraphs in `setup-and-boot.md` marked "general knowledge" are not from the analysed repos and were not verified here.
- Statement of what Claude Code sends to a permission-prompt tool and the reply JSON it expects: not in the analysed code, not stated as fact in this skill.
- Version numbers in `setup-and-boot.md` come from code comments, not from running those versions.
- The claude hidden-flag observation is one machine, one version.

## Reading limits

The analysis read the production code of the agent-driving modules in full (26 of 53 files in `crates/ai/src`) and the rest by structure; inline test blocks were not read. Not read: the Hermes, Maki and Devin adapters, `models.rs`, `context.rs`, `price.rs`, `prompt.rs`, `pace.rs`, `window.rs` bodies; the exact value of the approval-tool constant, `AGENT_APP_PREAPPROVED_TOOLS`, `MAX_LIMIT`, the `kind` strings of backend config, and the preamble text. No command of the source repository was executed, and nothing was installed. The author of this skill ran only `claude --version` and `claude --help` (via the script) and the script's own selftest.

## What was deliberately not taken

The orchestrator's product-specific method (reconstructing programs from evidence, clean-room product rules), its builder workspace layout, its price table, model lists, beta header names and defaults, and any wording of its prompts or UI.
