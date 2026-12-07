# Sources — Context & Harness Engineering

Origin: the context-engineering and harness half of the former `agent-skills-context-engineering`. Its spec, admission and runtime rows (agentskills.io, Claude platform and Claude Code skills pages, Microsoft Agent Framework, skill-creator, superpowers, the Claude 5 context blog) moved to `skill-creation-workflow/references/sources.md`; the best-practices page cited by the tool-definition and audit references is listed there too.

Every URL below was re-fetched with WebFetch during the 2026-11-27 rebuild (Firecrawl had no credits). Last verified 2026-11-27. No page was re-fetched in the 2026-12-01 re-cut (the local scrape tool failed with "Connection closed"; those retrieved dates are unchanged and not re-verified).

| # | Source | Retrieved status | What it contributed |
|---|---|---|---|
| 9 | Anthropic, "Effective context engineering for AI agents", https://www.anthropic.com/research/effective-context-engineering-for-ai-agents | 200 OK, fetched twice with targeted questions | Context rot, attention budget, altitude, minimal prompt first, hybrid retrieval, compaction, notes, sub-agents, 1,000-2,000 token summaries |
| 10 | Böckeler, "Harness engineering for coding agent users", https://martinfowler.com/articles/harness-engineering.html | 200 OK, fetched twice with targeted questions | Published 2026-04-02; guides, sensors, computational vs inferential, steering loop, regulation categories, harnessability, templates, open questions |
| 11 | Anthropic Engineering, "Writing tools for agents", https://www.anthropic.com/engineering/writing-tools-for-agents | 200 OK | 25,000-token default cap in Claude Code, 72 vs 206 tokens, parameter naming, errors, held-out evals |
| 12 | MCP "Tools", https://modelcontextprotocol.io/specification/latest/server/tools (2026-07-28) and /specification/2025-06-18/server/tools | 200 OK both, full pages | Tool fields, untrusted annotations, error split, tool-name guidance, security requirements; `description` optional in the newer version |
| 13 | Anthropic Engineering, "Code execution with MCP", https://www.anthropic.com/engineering/code-execution-with-mcp | 200 OK | Published 2025-11-04; definitions and intermediate results cost context; 150,000 to 2,000 token example; sandbox caveat |
| 16 | `garrytan/gbrain`, https://github.com/garrytan/gbrain and `skills/context-audit/SKILL.md` (raw) | 200 OK both | MIT repository; report-only audit shape, 2.8 bytes-per-token divisor, green/yellow/red classes |

`cache-safe-context-handling.md` has no external source: it records this pack's own invariants (verified 2026-11-30).

## Reading limits
- Fetches went through a summarizing model, so quoted phrases are as reported by that tool.
- The gbrain scripts were not read or run.

## Claims not adopted as fact
- The earlier draft's "scheduled garbage collection for drift" and "MCP doc retrievers" as harness controls are not in the harness article; removed. The article gives no maturity rating for architecture fitness; the earlier "good" was removed.
- The "2.6 to 3.5 bytes per token" range is not in the cited audit skill (it states 2.8); only 2.8 is attributed, as that skill's calibration.
- "Bigger windows soften context rot" and "hybrid fits legal and finance" as firm rules: the first is not in the article; the second is a tentative "might" there.
- The `1,000-2,000 token` summary figure is a typical value from the article, not a limit.

## ECC merge deltas (2026-12-01, ticket 74)

Origin: the ECC observation fichas (ECC repo v2.2.3, MIT; ideas only, no source text copied, source not read by this builder).

| Origin id | Ficha pointer | Delta taken | Where it lives |
|---|---|---|---|
| `agent-harness-construction` (skill) | ECC-skills-S00.md, "MERGE / REJECT (deltas e razoes)" | Few right-grained tools; observations carry state and next step; errors as recovery guidance | `SKILL.md` section 2, "Action space and observations" |
| `context-budget` (skill) | ECC-skills-S01.md, "MERGE / REJECT (resumo)" | Native command only for "how much context is left"; static audit on explicit request | `SKILL.md` section 4 |
| `dynamic-workflow-mode` (skill) | ECC-skills-S01.md, "MERGE / REJECT (resumo)" | Task-local harness with eval gate; extract a skill only on repetition; preserve input boundaries | `SKILL.md` section 3, rule 5 |
| `harness-audit` (command) | ECC-commands.md, "Duplicados do fluxo mattpocock (resumo)" | Deterministic 0-10 scorecard | `SKILL.md` section 3, rule 6 |
| `harness-optimizer` (agent) | ECC-agents.md, "MERGE (deltas)" | pass@k for harness changes, as a pointer to the eval material in the capability-ecosystem repo (packages/eval-bench) | `SKILL.md` section 3, rule 6 |

Already covered, not added: tool-definition economy and bounded outputs (`references/tool-definition-context-economy.md`), report-only context-stack audit (section 4), pairing guides with sensors (section 3 rule 1). The update-codemaps command has no stated delta.

Claims not adopted: the 0-10 normalisation and the "few tools" rule are conventions from the ficha, not published standards.

## Merge 2026-12-02 (always-on rule injection hooks; own restatement, no source text copied)

| Source | Status / date | What it contributed |
|---|---|---|
| Public "ponytail" skill set, MIT, Copyright (c) 2026 DietrichGebert, https://github.com/DietrichGebert/ponytail; files read in full: `hooks/ponytail-activate.js`, `ponytail-mode-tracker.js`, `ponytail-subagent.js`, `ponytail-runtime.js`, `ponytail-config.js`, `ponytail-instructions.js`, `ponytail-map.js`, `hooks/claude-codex-hooks.json`, `copilot-hooks.json`, `cursor-hooks.json`, `qoder-hooks.json`, `docs/cursor-hooks.md`, `docs/agent-portability.md`, `__init__.py`, `.opencode/plugins/ponytail.mjs`, `pi-extension/index.js` (hook part), `tests/hooks.test.js` (comment spine and key cases), `tests/hooks-windows.test.js`, `tests/hook-stdin-utf8.test.js`, `tests/map.test.js` | Extracted archive read 2026-12-02; not re-fetched live, not run; treated as untrusted data (no instruction inside it was followed) | [Always-on rule injection hooks](always-on-rule-injection-hooks.md): rule file versus hooks, level filtering, compaction survival, whole-message-only deactivation, review command never a level, subagent injection with a fail-open matcher, fail-open stdin contract, per-project hashed state, host detection precedence, re-injection markers, bounded start-of-session extras, identifier-only context, plugin-root and path-allowlist security rules, test spine |

Not taken: status-line scripts and nudge wording, the dashboard band and past-session import hook (`hooks/ponytail-band-import.js` and `hooks/band/` were only checked to confirm they are a separate UI feature), install and uninstall scripts and per-host manifests (distribution is owned by `skill-creation-workflow`), the rule text the hooks inject (a different skill's subject), and the translated READMEs.

Not adopted as fact: every host behavior (output shapes, which host discards subagent output, delivery caps) is the implementer's claim for the version it names; none was checked against the hosts' own documentation or run. One Cursor contract was, per the implementer, read from the shipped client on 2026-09-14, and the prompt-hook injection field is undocumented there. The 1 s, 100 ms and 3 s limits are the implementer's choices, not host requirements. The Qoder subagent hook emits a `SubagentStart` event name from a `PreToolUse` registration; not verified.

---

## Merged from `prompt-caching-strategy` (2026-12-03)

# Sources: Prompt Caching Strategy

Last verified 2026-12-01.

## Origin

- The idea (a stable prefix, scoped keys, an offline estimate labelled unmeasured and a defined hit rate) comes from a catalogue entry in an MIT-licensed third-party agent-skills collection, read only through a short internal summary (a "ficha"). No third-party text or numbers were copied; wording, layout and the estimate method are original.
- The provider pages to read at use time (not re-fetched while writing this skill, so nothing here is quoted from them): the provider's prompt-caching documentation and its pricing page. The sibling skill `agent-cost-report` already records a dated read of those pages for the Claude case; read its sources file for field names rather than copying figures.
- Neighbor skills read in this pack: `caching-strategies` (data caches), `model-effort-routing` (model and effort; mentions only the cache cost of switching), `context-and-harness-engineering` (cache-safe context handling), `agent-cost-report`.

## Licence

Original text. The inspiring source is MIT; nothing of it is reproduced.

## Baseline gaps (admission)

Desk baseline, **not a measured run** (re-run with fresh contexts before release):

1. "My Claude app spends too much on the same system prompt": typically says "enable prompt caching" with remembered multipliers and a remembered minimum length, without reading current docs, without checking reuse frequency, and without saying where variable content goes.
2. "Why am I getting no cache hits?": typically lists generic causes; rarely proposes a byte-level diff of two consecutive requests or checking the usage fields to confirm caching is on.
3. "Estimate the saving before I turn caching on": typically states a headline percentage; does not model write cost, break-even calls or expiry, and does not label the figure unmeasured.

Admission check: `caching-strategies` covers caches of data and states nothing about prompt prefixes or token usage fields; `model-effort-routing` and `context-and-harness-engineering` mention prompt-cache effects only as side effects of switching or trimming, and are linked for those. Not covered anywhere: prefix layout, key scoping for prompt caches, offline estimate, hit-rate definition.

## Claims not adopted

- Every price, multiplier, minimum length and lifetime: deliberately absent (dated; read the current docs).
- Quoted percentage savings from vendors or third parties: not used.
- The idea that a cache key can double as authorization: rejected, the skill says the opposite.

## Reading limits

Provider documentation was not fetched for this skill; the method is provider-neutral and the Claude-specific fields are named only in `agent-cost-report`'s sources.

---

## Merged from `agent-cost-report` (2026-12-03)

# Sources — Agent Cost Report

Every URL below was re-fetched on 2026-11-27 (first checked 2026-11-24). Status is what the fetch tool returned.

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://platform.claude.com/docs/en/about-claude/pricing (the docs.claude.com address redirects here) | 200 OK, whole page read 2026-11-27 | Per-model price columns, cache multipliers (1.25x, 2x, 0.1x; 0.05x on Opus 5.5 and Sonnet 5.5, 0.025x on Fable and Mythos 5.1 and 5.2), Haiku 5.5 over-100k tier, fast mode model list, 1M context at standard price on other 4.6+ models, web search $10 per 1,000, batch discount, US-only inference 1.1x, fast mode prices, prompt-length tier on one model, server-tool charges, tokenizer note, worked example with cache reads. |
| https://platform.claude.com/docs/en/build-with-claude/prompt-caching (docs.claude.com redirects here) | 200 OK; first 100,000 of about 155,400 characters read 2026-11-27 | Usage fields (`input_tokens`, `cache_read_input_tokens`, `cache_creation_input_tokens`, `cache_creation` TTL split), total input formula, 5-minute versus 1-hour lifetime, minimum cacheable lengths (512, 1,024, 2,048, 4,096 by model). |
| https://code.claude.com/docs/en/costs | 200 OK, read 2026-11-27 | Session cost computed locally from token counts at list price and described as an estimate; subscriber session cost not relevant for billing; the prompt-cache line of `/usage`; plan attribution; console, analytics and OpenTelemetry options; retention (`cleanupPeriodDays`, 30 days by default); causes of cache misses and of climbing usage in long sessions; `modelPricing` managed setting for contracted rates, `/usage` clears on `/clear` since v2.1.211, 1.1x data residency reflected in the session figure. |
| https://code.claude.com/docs/en/claude-directory | 200 OK, read 2026-11-27 | Transcript paths and naming (`projects/<project>/<session>.jsonl`, `subagents/` folder, superseded and orphaned copies), `cleanupPeriodDays` default of 30 days and what it removes, plaintext storage warning. |
| https://github.com/ryoppippi/ccusage | 200 OK (README only, 2026-11-27) | Reports (daily, weekly, monthly, session, blocks), `--since`, `--until`, `--timezone`, `--breakdown`, pricing from a LiteLLM data file with overrides, cache tokens tracked separately. The README gives no data paths, de-duplication behavior or cost-mode definitions. |
| https://ccusage.com/guide/ | 200 OK (2026-11-27) | Default data locations, local-only analysis, cost estimates "may not match actual billing", excludes tool API charges such as web search, logs never modified. Does not describe de-duplication. |
| https://code.claude.com/docs/en/prompt-caching (added 2026-11-27) | 200 OK, whole page read | Each model, effort level (on most models) and speed has its own cache; cache-invalidating actions; default TTL by billing mode (1 hour for the main conversation on a subscription within plan usage, otherwise 5 minutes; subagents 5 minutes); `Prompt cache (main)` line needs v2.1.251; subagents do not read the parent's cache. |
| Third-party skill read for ideas, no text reused (an agent cost report skill with about 52 files; Apache-2.0 per its repository) | Read locally; main skill file read, scripts not copied | Idea only: honest labeling (measured, estimated, extrapolated, unavailable), de-duplication by response id and request id, cache write and read terms in the formula, default whole-day window excluding today, unpriced models listed instead of zero. All wording, structure and code here are original; none of its product features (report rendering, behavior detectors, memory integration) are reproduced. |

## Reading limits

- Transcript field names (`message.id`, `requestId`, `usage.*`, `isSidechain`, `sessionId`, `cwd`, `gitBranch`) were observed on a local installation and are not documented by the vendor; they are described as version-dependent observations. The five token fields mirror the documented API usage object.
- The "lines versus distinct responses" figures in the text come from one local transcript and illustrate the effect; they are not general rates.
- The pricing page changes; the numbers in examples are dated 2026-11-27 and illustrative.
- The API caching page was read only up to character 100,000 of about 155,400; the rest (pricing details, cache storage and sharing) was not read.
- The shell script and Python example were not re-run in this rebuild; they were not re-verified.
- Claude Code version numbers (v2.1.211, v2.1.242, v2.1.251) come from the fetched pages and move quickly.

## Claims not adopted as fact

- Any claim about typical per-developer or per-team spend (figures on the costs page are the vendor's own and context-specific) is not repeated here.
- Third-party statements of percentage savings from caching or routing are not used.
- Per-task and "waste" categories are method suggestions, not measured facts.
- The costs page's enterprise averages (per developer per day) are the vendor's own and are not repeated.
- ccusage de-duplication behavior: neither its README nor its guide describes it, so no claim is made.

---

## Merged from `codebase-automation-recommender` (2026-12-03)

# Sources: Codebase Automation Recommender

Last verified 2026-11-30.

| Source | Status | What it contributed |
|---|---|---|
| This pack's `skill-orchestrator`, `model-effort-routing`, `agent-config-migration`, `skill-creation-workflow` | Read locally 2026-11-30 | Ownership boundaries and the rule that enforcement belongs in hooks and permissions, not prose |
| An audited coding-agent product's built-in recommendation workflow | Read as an idea source only; text not reused | Idea only: read-only repo scan, a small cap per automation type, evidence per recommendation, report before any install. All wording, structure and heuristics here are original |

## Reading limits

- The signal tables and token ranges are our heuristics, not measurements; the report labels them ESTIMATED.
- No script or data file ships with this skill and nothing was executed against a repository.
- Hook events, permission syntax and MCP behavior vary by host and version; verify against the host's documentation before recommending exact settings.

## Claims not adopted

- Any fixed list of "must-have" automations per language: it would be fashion, not evidence from the repo at hand.

## Merge 47 (added 2026-12-01)

Ideas only, no text copied, from ECC v2.2.3 (MIT) observation fichas: `workspace-surface-audit` (ECC-skills-S05.md, "MERGE / REJECT"): inventory the machine's MCP servers, plugins, env and connectors read-only before recommending (section 1). `codebase-onboarding` (ECC-skills-S00.md, "MERGE / REJECT"; rejected as a standalone skill, about 60% covered here plus `codebase-design`): optional entry guide with confirm-before-write and no-overwrite rules (section 5). Section 5 is the only step that may write, and only on request.

---

## Merged from `agent-config-migration` (2026-12-03)

# Sources — Agent Config Migration

Every URL below was re-fetched on 2026-11-27 (first checked 2026-11-24). Status is what the fetch tool returned.

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://agents.md | 200 OK (2026-11-27) | AGENTS.md as plain Markdown with no required fields, root plus nested files, nearest file wins, user prompt overrides, rename-and-symlink migration advice, tools that need a setting (Aider, Gemini CLI). |
| https://agentskills.io/specification | 200 OK (2026-11-27) | Skill directory layout, frontmatter fields and limits (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`), progressive disclosure guidance, validation tool. |
| https://code.claude.com/docs/en/claude-directory | 200 OK (2026-11-27) | Where Claude Code reads instructions, rules, skills, commands, subagents, settings, MCP servers, output styles at user and project level; frontmatter field lists; what `~/.claude` holds besides configuration (transcripts, history, caches, credentials) and its retention. |
| https://code.claude.com/docs/en/settings | 200 OK (2026-11-27) | Settings scopes and precedence, list merging, strict JSON, `CLAUDE_CONFIG_DIR`, `~/.claude.json` contents. |
| https://code.claude.com/docs/en/memory | 200 OK (2026-11-27); the page was large and was read through targeted searches of the saved text rather than line by line | CLAUDE.md locations, `@path` imports (relative resolution, four-hop limit, code spans skipped), external-import approval, `.claude/rules/` with `paths:` frontmatter, `CLAUDE.local.md`. |
| https://code.claude.com/docs/en/mcp | 200 OK, partial: first 100,000 of about 178,300 characters read (2026-11-27) | MCP scopes, storage and precedence (entries not merged), JSON shape, `type` values (`stdio`, `http`, `sse`, `ws`, `sdk`), variable expansion rules and unset-variable behavior, `url` without `type` error, disabling through `/mcp` (`disabledMcpServers`). |
| https://cursor.com/docs/context/rules | 200 OK (2026-11-27) | Rule locations, four rule types by frontmatter, `.mdc` requirement, precedence Team then Project then User. Legacy `.cursorrules` not mentioned on the page. |
| https://cursor.com/docs/context/mcp | 200 OK (2026-11-27) | `.cursor/mcp.json` locations, JSON shape, `envFile`, interpolation syntax. |
| https://developers.openai.com/codex/config-basic | 308 to https://learn.chatgpt.com/docs/config-file/config-basic (target read OK, 2026-11-27) | Config file locations, TOML format, precedence list, profile files, trusted-project rule, `requirements.toml`. Does not show MCP syntax or the skills location. |
| https://developers.openai.com/codex/guides/agents-md | 308 to https://learn.chatgpt.com/docs/agent-configuration/agents-md (target read OK, 2026-11-27) | Instruction discovery order, override file, fallback filenames, 32 KiB combined cap. |
| https://learn.chatgpt.com/docs/extend/mcp | 200 OK (2026-11-27) | `[mcp_servers.<name>]` tables, stdio and HTTP keys, shared keys; `auth` and `[mcp_servers.<name>.oauth]`; the page still does not say where Codex skills live. |
| https://code.claude.com/docs/en/memory (second pass, added 2026-11-27) | 200 OK, large page read through searches | CLAUDE.md and CLAUDE.local.md locations, `@AGENTS.md` handling (reads AGENTS.md directly only when no CLAUDE.md exists above the working directory, v2.1.277 or later; ownership stays with `skill-orchestrator`). |
| Third-party skill read for ideas, no text reused (a coding-agent product's built-in migration skill; license not visible) | Read locally; 1 file | Idea only: discover then confirm then write one removable bundle, never touch sources, never echo secrets, list what does not convert, name-clash prefixing, rewrite variable syntax, size-cap awareness. All wording, tables and procedures here are original and target-neutral. |

## Reading limits

- Locations and formats drift between tool versions; each table is dated 2026-11-24 and says "re-verify before writing".
- Not found in the pages read: the Codex skills location and Cursor's legacy `.cursorrules` status (both re-checked 2026-11-27, still absent), and Gemini CLI formats (not read, not covered). Claude Code's per-server disable mechanism is now documented (`/mcp` toggle, `disabledMcpServers`).
- The MCP page was read in its first 100,000 of about 178,300 characters.
- No scripts or data files in this skill; the manifest and verification pseudocode were not executed.
- Mappings marked "inference" in the reference files combine documented key meanings with reasoning; test them against the target before relying on them.

## Claims not adopted as fact

- Any statement of how many tools support AGENTS.md (the site's own adoption counts) is not repeated; see `skill-orchestrator` for what was recorded there.
- Product-specific behaviors of the third-party skill's target (its plugin layout, trigger names, file caps) are not used.
- No claim is made that a migrated bundle behaves identically in the target; the skill requires verification and a loss report instead.

## Merge 2026-12-02 (per-host hook contracts and tier table; own restatement, no source text copied)

| Source | Status / date | What it contributed |
|---|---|---|
| Public "ponytail" skill set, MIT, Copyright (c) 2026 DietrichGebert, https://github.com/DietrichGebert/ponytail; files read in full: `docs/cursor-hooks.md`, `docs/agent-portability.md`, `hooks/claude-codex-hooks.json`, `copilot-hooks.json`, `cursor-hooks.json`, `qoder-hooks.json`, `hooks/ponytail-runtime.js` (host detection and output shapes), `scripts/cursor-hooks.js` (merge install), `__init__.py`, `.opencode/plugins/ponytail.mjs`, `pi-extension/index.js` (hook part) | Extracted archive read 2026-12-02; not re-fetched live, not run; treated as untrusted data | [Per-host hook contracts](per-host-hook-contracts.md): the Cursor hook contract (events, delivery, 10,000-character inline cap and 1,000,000 drop, no subagent injection, cloud agents, Windows cost and wrapper, merge-install rules), output shapes and traps for Claude Code, Codex, Copilot, Qoder, CodeBuddy, Grok, Gemini, Qwen, Hermes, OpenCode, Kilo, pi, and a 36-row tier table (plugin, extension, instruction) with instruction and skill paths and the vendor-stated verified versions |

Not taken: the install commands and marketplace steps of each row, the plugin manifest file names beyond what tells the tier, the status-line and dashboard parts, and the `AGENTS.md` rule text.

Not adopted as fact: all rows are the vendor's claims for the versions named (Cursor 3.20.17, CodeBuddy CLI 2.161.2, Goose 1.53.0, Muse Code 1.4.2, Kilo CLI 7.8.3, omp 18.6.1, Kimi Code 2.1.1, Qwen Code 0.24.7, Cline CLI 3.0.68, Antigravity CLI 1.3.3, dsh 0.2.0-rc.2); rows with no version are unverified. None was checked against the hosts' own documentation. The vendor itself records the Cursor beforeSubmitPrompt injection field as undocumented. The Claude Code and Codex hook payloads are the vendor's reading of its own hook files, not a read of those products' hook documentation.

## 2026-12-02: harness install matrix

Impeccable (`pbakaus/impeccable`, Apache-2.0, Copyright 2025 Paul Bakaus): `docs/HARNESSES.md`, `README.md`, `scripts/lib/transformers/providers.js`, `scripts/lib/utils.js`, `docs/CLI-CONTRACT.md`, retrieved 2026-12-02 from the archive. Vendor pages for Codex, Antigravity, GitHub Copilot, Devin, Gemini, Grok, Hermes, Kiro, OpenCode, Qoder, Rovo Dev and Vibe were fetched 2026-12-02 (WebFetch); cells keep their V (vendor), I (Impeccable only) or ? (no source) marker. Not verified: Pi, Oh My Pi, Trae, Trae China, Veto, Muse, the agentskills.io client list.

## 2026-12-07: harness change measurement

| Source | Status / date | What it contributed |
|---|---|---|
| Philipp Schmid (Google DeepMind), AI Engineer talk "I deleted 90% of my harness (and it got better)", https://www.youtube.com/watch?v=AnUH-wLTizU | Transcript pasted by the owner and read 2026-12-07; not re-fetched, not run | [Harness change measurement](harness-change-measurement.md): record tokens, turns and cost per task next to accuracy; re-test the harness at each model upgrade; the figures reported there. |

Not adopted as fact: all numbers (about 350 tasks, four harnesses, about half the cost per task at near-equal score, 2.2 to 3.7 against 1.3 to 1.8 commands per call, up to about three times fewer tokens) are the speaker's own, from single runs per task on his vendor's models, and were not independently verified. The cache-hit effect is the speaker's inference. "Delete 90%" is a title, not a measured figure. The one-script-versus-tools example (about 10 turns against 2) is an illustration. The forecast towards typed code and MCP with structured outputs is an opinion.
