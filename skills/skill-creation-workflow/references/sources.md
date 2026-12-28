# Sources — Skill Creation Workflow

> Historical record. Skill names here belong to earlier versions of the library: archived under `archive/skills/` or since renamed. None of them is served.

## Contents
- Re-verification and new official pages, 2026-12-03 (verbatim)
- Re-verification, 2026-12-01 (specification, best-practices, optimizing-descriptions and evaluating-skills pages: matched)
- Origin A: skill-creation-workflow (checked 2026-11-27)
- Origin B: agent-skills-context-engineering, spec / admission / runtime half (re-fetched with WebFetch 2026-11-27; Firecrawl had no credits)
- ECC merge deltas (2026-12-01, ticket 79)
- Origin: mattpocock/skills `productivity/writing-for-agents` (merged 2026-12-02)
- Wave 2: frontmatter, library upkeep, distribution, activation (added 2026-12-02)
- Later sources (2026-12-02)
- Reference repositories re-read, 2026-12-10

One file, one section per origin. Retrieved dates are the dates the pages were really fetched.

## Re-verification and new official pages, 2026-12-03 (verbatim)

All eight official `agentskills.io` pages below were read verbatim (full Markdown captures, 2026-12-03, no summarizing fetch tool):

| Page | Status | Delta applied |
|---|---|---|
| `https://agentskills.io/client-implementation/adding-skills-support` | New (verbatim 2026-12-03) | Added vendor-neutral 5-step client lifecycle (multi-scope `.agents/skills/` discovery, scan bounds, project-overrides-user collisions, repo trust gating, cloud/sandboxed provisioning, lenient YAML colon fallback, catalog disclosure/filtering/empty omission, file-read vs `activate_skill` enum, `<skill_content>`/`<skill_resources>` wrapping, skill-dir permission allowlisting, compaction exemption, activation deduplication) to `references/skill-runtime-providers-and-security.md` and `SKILL.md` step 10 |
| `https://agentskills.io/home` | New (verbatim 2026-12-03) | Recorded three-stage progressive disclosure terminology (Discovery → Activation → Execution) in `references/skill-spec-and-authoring-rules.md` |
| `https://agentskills.io/skill-creation/quickstart` | New (verbatim 2026-12-03) | Confirmed `.agents/skills/` minimal layout and cross-model tool-use reliability note (no new rules needed) |
| `https://agentskills.io/specification` | Re-verified verbatim 2026-12-03 | Matched every spec limit and field rule in `references/skill-spec-and-authoring-rules.md`; removed stale 2026-11-27 "not re-verified" notice |
| `https://agentskills.io/skill-creation/using-scripts` | Re-verified verbatim 2026-12-03 | Added relative script-path rule for `references/*.md` (resolves from skill directory root) in `references/scripts-for-agents.md` |
| `https://agentskills.io/skill-creation/optimizing-descriptions` | Re-verified verbatim 2026-12-03 | Added early-stopping tip and query-audit advice when ~5 iterations plateau in `references/description-writing-and-trigger-evals.md` |
| `https://agentskills.io/skill-creation/evaluating-skills` | Re-verified verbatim 2026-12-03 | Added non-brittle assertion guidance, reviewing assertions during grading, high-`stddev` diagnosis, and time/token outlier transcript inspection in `references/description-writing-and-trigger-evals.md` |
| `https://agentskills.io/skill-creation/best-practices` | Re-verified verbatim 2026-12-03 | Added 3 trace-waste causes, gotchas-in-`SKILL.md` placement rationale, and procedures-over-declarations framing in `references/creation-workflow-and-degrees-of-freedom.md` |

## Re-verification, 2026-12-01 (specification, best-practices, optimizing-descriptions and evaluating-skills pages: matched)

`ci_scrape` (three calls) and Firecrawl (out of credits) failed, so the specification page was re-read once with WebFetch on 2026-12-01 (HTTP 200, no visible page date). It matches this skill's spec file: `name` 1-64, lowercase letters, digits and hyphens, no leading, trailing or doubled hyphen, equal to the directory; `description` 1-1024; `compatibility` 1-500; optional `license`, `metadata`, experimental `allowed-tools`; SKILL.md under 500 lines; about 100 tokens of metadata and under 5,000 tokens of instructions recommended; file references one level deep; "Use when" is a wording example, not a rule. The best-practices page (HTTP 200, about 15,000 characters, no visible date) and the optimizing-descriptions page (HTTP 200, no visible date) were re-read the same day and match every claim attributed to them below: real-expertise sourcing, add what the agent lacks, coherent units, freedom matched to fragility, defaults not menus, gotchas, templates, checklists, validation loops, plan-validate-execute, bundled scripts, SKILL.md under 500 lines and 5,000 tokens; and for descriptions, imperative "Use this skill when ..." phrasing, about 20 queries (8-10 should-trigger, 8-10 near-miss should-not-trigger), 3 runs per query with a 0.5 threshold, a fixed 60/40 stratified train/validation split, about five iterations, best iteration chosen by validation rate, 1,024 characters. The evaluating-skills page (HTTP 200, about 16,700 characters, no visible date) was re-read the same day and matches the claims below: `evals/evals.json` with `id`, `prompt`, `expected_output`, optional `files`; start with 2-3 cases; with-skill vs without-skill (or `old_skill` snapshot) runs from a clean context; `timing.json`; assertions written after the first outputs; PASS only with evidence; `grading.json`, `benchmark.json`, `feedback.json`; drop assertions that pass in both arms; stop when results are satisfactory, feedback is empty or gains flatten. The guide gives no run counts or thresholds; those belong to optimizing-descriptions. Its mention of the `skill-creator` skill and the using-scripts page were not fetched.

### using-scripts page and `skill-creator` skill, 2026-12-01

https://agentskills.io/skill-creation/using-scripts (HTTP 200, about 12,300 characters, no visible date) was read and summarized in `references/scripts-for-agents.md` (original wording). The `skill-creator` SKILL.md (raw, HTTP 200, about 33,000 characters) was read in full: frontmatter `name` and `description` only; Apache-2.0 folder licence; process matches this skill's (2-3 test prompts in `evals/evals.json`, with-skill and baseline or snapshot runs in `iteration-N/eval-X/`, `timing.json`, `grading.json`, `benchmark.json`, `feedback.json`, optional blind A/B, description optimisation with 20 queries, 60/40 split, 3 runs per query, at most 5 iterations, best description chosen by held-out score; SKILL.md under 500 lines, a table of contents for references over 300 lines). It names helpers (`agents/grader.md`, `agents/comparator.md`, `agents/analyzer.md`, `scripts/aggregate_benchmark`, `scripts/run_loop`, `scripts/package_skill`, `eval-viewer/generate_review.py`) that were **not** read, and no pass-rate threshold (the 0.5 threshold is from optimizing-descriptions). Nothing was copied.

### Earlier attempt (all fetches failed)

The re-cut of this skill tried to re-check https://agentskills.io/specification and https://agentskills.io/skill-creation/best-practices with the local `capture-ingest` scrape (`ci_scrape`). All three calls returned "Connection closed", so **no page was fetched on 2026-12-01 and no `retrieved` date below was changed**. Every spec number (name 1-64, description 1-1024, compatibility 1-500, under 500 lines, about 5,000 tokens, about 100 tokens of metadata) and every best-practices claim is **not re-verified** since 2026-11-27. Corrections made in this re-cut that do not depend on a fetch: the "Use when" ending, the 1,000-character cap and the 500-line cap are labelled pack conventions (not spec), and the "13 KB" body budget was dropped in favour of the spec's 500 lines and about 5,000 tokens as recommendations.

## Origin A: skill-creation-workflow (checked 2026-11-27)

Every URL below was checked during skill authoring (2026-11-27).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://agentskills.io/specification | 200 OK (fetched, summarized) | Frontmatter fields and limits (name 64, description 1024, compatibility 500), directory layout, progressive disclosure numbers, `skills-ref validate` command |
| https://agentskills.io/skill-creation/best-practices | 200 OK | Real-expertise sourcing, add-what-the-agent-lacks, freedom vs fragility, gotchas, templates, validation loops, bundling scripts |
| https://agentskills.io/skill-creation/optimizing-descriptions | 200 OK | Description principles, 20-query eval set (8-10 / 8-10), near-miss negatives, 3 runs, 0.5 threshold, 60/40 split, 5 iterations, 1024 limit |
| https://agentskills.io/skill-creation/evaluating-skills | 200 OK | `evals/evals.json`, with-skill vs without-skill (or snapshot) runs, timing, assertions, grading, benchmark, human review |
| https://github.com/agentskills/agentskills (API metadata, tree, `skills-ref/README.md`, `validator.py`) | 200 OK | Apache-2.0, structure, demonstration-only statement, validator rules |
| https://github.com/anthropics/skills (API metadata, root contents, README, `template/SKILL.md`, `skills/skill-creator/SKILL.md` and folder listing) | 200 OK; git tree listing truncated by the fetch tool | Licence statements, template content, skill-creator process |
| https://github.com/google/skills (API metadata, tree, README, CONTRIBUTING, `skills` listing) | 200 OK | Apache-2.0, 6 top-level groups, install commands, contribution policy |
| https://github.com/openai/plugins (API metadata, contents, README) | 200 OK | Plugin layout, manifest path, null licence field |
| https://github.com/openai/skills (API metadata, README) | 200 OK | README states the repository is deprecated, points to openai/plugins |
| https://code.claude.com/docs/en/skills | 200 OK; last ~21,000 characters not read | Paths, frontmatter fields, 1,536-character listing cap, 500-line advice, strict keys outside Claude Code, testing advice |
| https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview | 200 OK | Surfaces, no cross-surface sync, runtime constraints, security considerations |
| https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | 200 OK | 1,024 cap, third person, degrees of freedom, evaluation-driven development, checklist |
| https://antigravity.google/docs/skills/ | 200 OK | Workspace and global skill paths, frontmatter, triggering |
| https://codelabs.developers.google.com/getting-started-with-antigravity-skills | 200 OK (gist only) | Corroborating Antigravity paths |
| https://developers.openai.com/api/docs/guides/tools-skills | 200 OK | Upload, `skill_reference`, limits (50 MB, 500 files, 25 MB), safety advice |
| https://developers.openai.com/codex/skills | 308 redirect to https://learn.chatgpt.com/docs/build-skills (followed, 200 OK) | Codex skill paths, fields, install, invocation |
| https://learn.microsoft.com/en-us/agent-framework/agents/skills | 200 OK; last ~228 characters not read | Discovery sources, four-stage loading, approval, security notes |
| https://modelcontextprotocol.io/specification/2026-07-28 | 200 OK | Page exists; lists "Skills over MCP" as an optional extension |
| https://raw.githubusercontent.com/a2aproject/A2A/main/docs/topics/what-is-a2a.md | 200 OK | MCP vs A2A relationship; does not define AgentSkill |
| https://cloud.google.com/blog/topics/developers-practitioners/behind-the-scenes-how-we-build-test-and-scale-google-agent-skills | 200 OK | With/without evals, CI linters, link checks; nothing on triggering or descriptions |
| https://www.anthropic.com/research/writing-tools-for-agents | 200 OK (gist only) | Not used for rules; tool-design pointer |
| https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf | Fetched as PDF but not readable as text | Not used |
| Firecrawl | Failed (no credits) | Not used; WebFetch used instead |

Not fetched (low weight, not needed): the conorbronsdon builder repository, the gist, building-effective-agents post, the ADK multi-agent patterns post, bkircher/skills, nexu-io/open-design, forums and blogs.

### Reading limits (origin A)

- Pages were read through a summarizing fetch tool (a small model answers a prompt over the page); wording and numbers may be compressed. Verbatim claims were requested but not byte-checked.
- No repository was cloned and no script from any repository was run.
- The anthropics/skills tree listing was truncated, so no skill count is claimed.
- The Anthropic PDF guide was not read.

### Claims not adopted as fact (origin A)

- "19 official skills" in the Anthropic repository (third-party guide): not confirmed; README states no count.
- "Hundreds of skills" in google/skills: not confirmed; the `skills` folder showed 6 group directories and the README states no count. The repository size field is not used.
- Apache-2.0 for the whole of anthropics/skills: not confirmed; API licence is null and the README says "many" skills are Apache 2.0; check each folder.
- MCP spec path 2026-07-28: the page loads, but no claim about its status relative to other versions is made.
- "Four-stage loading" is documented for Microsoft Agent Framework only; other hosts document three levels.
- Blog and third-party claims (Medium, Reddit, HN, verdent, claude-world, pinggy) were not used as rules.
- The numeric defaults (20 prompts, 60/40, 3 runs, 0.5, 5 iterations) are the specification guide's starting points, not measured optima.

## Origin B: agent-skills-context-engineering, spec / admission / runtime half (re-fetched with WebFetch 2026-11-27; Firecrawl had no credits)

Rows that repeat a URL already in origin A are listed once above in A; their B-specific contribution is noted here. The context-engineering and harness rows moved to `context-and-harness-engineering/references/sources.md`.

| # | Source | Retrieved status | What it contributed |
|---|---|---|---|
| 1 | Agent Skills specification, https://agentskills.io/specification | 200 OK, full page (2026-11-27); not re-fetched 2026-12-01 | Frontmatter table and limits, `name` rules, directory layout, progressive-disclosure numbers, 500-line advice, one-level file references, `skills-ref validate` |
| 2 | `agentskills/agentskills` repository, https://github.com/agentskills/agentskills | 200 OK | Licences (Apache-2.0 code, CC-BY-4.0 docs), "originally developed by Anthropic", layout; the page does not describe `skills-ref` or validation |
| 3 | `skills-ref` README, https://raw.githubusercontent.com/agentskills/agentskills/main/skills-ref/README.md | 200 OK | Commands `validate`, `read-properties`, `to-prompt`; "demonstration purposes only" caveat |
| 4 | Claude docs, "Skill authoring best practices", https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | 200 OK, full page | Conciseness, degrees of freedom, per-model testing, naming, third-person descriptions, ToC over 100 lines, one-level references, eval-first process, script advice, checklist |
| 5 | Claude docs, "Agent Skills" overview, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview | 200 OK, full page | Vendor `name`/`description` rules (XML tags, reserved words), three levels and token table, surface limits (API no network or installs), no sync across surfaces, security guidance |
| 6 | Claude Code docs, "Skills", https://code.claude.com/docs/en/skills | 200 OK, first 100,000 of 121,124 characters read | 20 accepted frontmatter keys, 1,536-character listing truncation, upload-time six-key restriction, reserved names |
| 7 | Microsoft Agent Framework, "Agent Skills", https://learn.microsoft.com/en-us/agent-framework/agents/skills | 200 OK, first 100,000 of 100,228 characters read | Runtime stages and tools, source types, MCP index and digest, decorators, cache isolation, approval defaults, runner and error-detail warnings, skills vs workflows |
| 8 | Anthropic Engineering, "Equipping agents for the real world with Agent Skills", https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills (also served at /research/) | 200 OK | Published 2025-10-16, update 2025-12-18 (open standard); three levels; code-versus-generation rationale; audit guidance |
| 14 | `anthropics/skills`, https://github.com/anthropics/skills and `skills/skill-creator/SKILL.md` (raw) | 200 OK both | README: many skills Apache-2.0, `spec/` and `template/` folders, no mention of evals; `SKILL.md`: baseline runs, snapshot baseline, description optimization |
| 15 | `obra/superpowers`, https://github.com/obra/superpowers and `skills/writing-skills/SKILL.md` (raw) | 200 OK both | MIT repository (Jesse Vincent); RED/GREEN/REFACTOR method and when not to create a skill, restated in new words |
| 17 | Host pages: https://antigravity.google/docs/skills/ , https://developers.openai.com/api/docs/guides/tools-skills , https://learn.chatgpt.com/docs/build-skills | 200 OK each | Install paths and API limits matched the host table in `validation-packaging-and-host-paths.md` (no discrepancy except the Claude Code sync note below) |
| 18 | Anthropic Engineering (Thariq Shihipar), "The new rules of context engineering for Claude 5 generation models", https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models | read 2026-11-30 | Published 2026-07-24: over 80% of the Claude Code system prompt removed with no measurable loss on its coding evaluations; over-constraint also in CLAUDE.md files and skills; `/doctor` rightsizing (basis of the off-switch test) |

### Reading limits (origin B)

- The Claude Code skills page and the Microsoft page were read only up to the 100,000-character window; the Claude Code tail (about 21,000 characters) and the last 228 characters of the Microsoft page were not read.
- Source 6 shows `claude.ai account` skills synced to `~/.claude/skills/synced/` in terminal sessions, while source 5 says Claude Code skills are separate from claude.ai; the host table states both and does not rule between them.
- The sample `skills-ref` code and the `skill-creator` scripts (`agents/*.md`, `scripts/*`, `eval-viewer/`, `references/schemas.md`) were not read or run.
- Fetches went through a summarizing model, so quoted phrases are as reported by that tool.

### Claims not adopted as fact (origin B)

- The `~100 tokens`, `5,000 tokens` and `500 lines` figures are recommendations from the sources, not hard parser limits.
- The five admission questions, the "delete obvious constraints / say every fact once" framing and the typosquatting caution are this skill's own synthesis, not quotations.
- Open-source repo contents beyond the pages read were not confirmed; the `skill-creator` folder licence (Apache-2.0, `LICENSE.txt`) was read on 2026-12-01, the repository-root licence was not.
- The advice to "delete your skills and hooks and see what the model does" and a model guide line that "never" is taken literally come from a video summary of a talk and were not re-read in a primary source; the off-switch test is this skill's own synthesis of the blog post above.
- The earlier draft's "unique lowercase filenames because MCP archives collide on `Guide.md` vs `guide.md`" has no support in the sources (only OpenAI's `SKILL.md` match is case-insensitive); removed.
- "Description must end with Use when ..." and "body at most 13 KB" are pack conventions or old pack budgets, not in the specification; the first is kept as a pack convention, the second is dropped.

## ECC merge deltas (2026-12-01, ticket 79)

Origin: the ECC observation fichas (ECC repo v2.2.3, MIT; ideas only, no source text copied, source not read by this builder). The `origin: auto-extracted` field the learn commands write is a template field, not a source licence (per the ficha).

| Origin id | Ficha pointer | Delta taken | Where it lives |
|---|---|---|---|
| `skill-stocktake` (skill) | ECC-skills-S05.md, "MERGE / REJECT (max 2 linhas)" | Quick vs full mode with resumable cache; batch subagent verdicts; junk folders excluded | `references/stocktake-and-learned-skills.md` section 1; `SKILL.md` step 11 |
| `learn-eval` (command) | ECC-commands.md, "Duplicados do fluxo mattpocock (resumo)" | Self-evaluation gate, scope (project when in doubt), slug and traversal check, absorb into existing, redact secrets | same file, section 2 |
| `skill-host-compat` (command) | ECC-commands.md, same section | Portability lint and substitution notes | same file, section 3; `SKILL.md` step 9 |
| `skill-create` (command) | ECC-commands.md, same section | Candidate skills from recurring patterns in local git history | same file, section 4; `SKILL.md` step 1 |

Already covered, not added: admission questions and baseline-first (step 2), overlap review and the cut decisions (step 11, `references/redundancy-review.md`), portable frontmatter and host paths (`references/validation-packaging-and-host-paths.md`). Spec rules keep their single owner, `references/skill-spec-and-authoring-rules.md`; the new file links to it and states no spec number. The evolve and skill-health commands have no stated delta.

Claims not adopted: that git-history repetition shows a skill is worthwhile (only the admission check and a baseline show that).

## Origin: mattpocock/skills `productivity/writing-for-agents` (merged 2026-12-02)

- Source: [mattpocock/skills](https://github.com/mattpocock/skills), path `skills/productivity/writing-for-agents/` (`SKILL.md`, `SKILL-MECHANICS.md`); MIT License, Copyright (c) 2026 Matt Pocock; retrieved 2026-12-02 from an extracted copy of the repository.
- Taken: context pointers, the two loads, information hierarchy and progressive disclosure, co-location, sprawl, completion criteria, when to split, leading words, negation, pruning (single source of truth, environment as cache, relevance, no-ops) and the skill mechanics (invocation choice, split by invocation, router skills), in `writing-for-agents-pointers-and-pruning.md`, near-verbatim and trimmed.
- Not adopted: upstream's `disable-model-invocation` key as a recommendation for this pack's skills (named as a host-specific switch only); the instruction-file rules are not restated, they point to poteto-help (placement, routing, layering). Upstream's `agents/openai.yaml` not taken.
- Claims not adopted as fact: the variance and attention claims (premature completion, negation, leading words) are the upstream author's design reasoning, not measured here.

## Wave 2: frontmatter, library upkeep, distribution, activation (added 2026-12-02)

All files below were read in full from extracted archives of the repositories (retrieved 2026-12-02). The text of every new reference is an original restatement; no source text is copied. The Python script `scripts/check_frontmatter_strict.py` is original code that reproduces the behaviour of the upstream Node check (parse with a strict YAML parser, unique keys, `name` and `description` non-empty strings); it was cross-checked against PyYAML.

| Source | Licence and holder | Taken | Not taken |
|---|---|---|---|
| mattpocock/skills: `scripts/check-frontmatter.mjs`, `CHANGELOG.md` (1.3.0, #911 and #905), `CLAUDE.md`, `SCOPE.md`, `CONTRIBUTING.md`, `.agents/invocation.md`, `.agents/adr/0001-*.md`, `.out-of-scope/*.md` (9 files) | MIT, Copyright (c) 2026 Matt Pocock | The incident and the strict-parse rule (`strict-frontmatter-check.md`); the change bar, hard versus soft dependency, invocation and dependency rules, fresh-context line, router re-check and the rejected-decision log (`library-maintenance-invariants.md`) | The maintainer's em-dash ban as a recommendation (kept only as an example of a sweep that broke frontmatter); issue and discussion hosting; PR and contributor-access policy; the individual issue numbers of prior requests |
| mattpocock/skills: `.agents/writing-docs.md` | MIT, as above | The section template, bars, conventions and done-when list (`docs-page-per-skill-template.md`) | Site-specific wiring beyond three marked **(site)** rules; local paths to the maintainer's notes; the dictionary link rules in detail |
| mattpocock/skills: `.agents/adr/0002-ship-as-a-claude-code-plugin.md`, `.agents/install-block.md`, `scripts/sync-plugin-version.mjs`, `.claude-plugin/*.json` | MIT, as above | Plugin and marketplace facts with their dates (`multi-host-distribution.md`, part 2) | Install commands per agent, newsletter links, the roster of promoted skills |
| ponytail (DietrichGebert/ponytail): `scripts/check-rule-copies.js`, `check-versions.js`, `build-openclaw-skills.js`, `cursor-hooks.js`, `uninstall.js`; `tests/openclaw-skills.test.js`, `commands.test.js`, `package-scripts.test.js`, `uninstall.test.js`, `gemini-extension.test.js`; `.github/CONTRIBUTING.md`, `.github/workflows/*.yml`; `docs/agent-portability.md` (first 60 lines) | MIT, Copyright (c) 2026 DietrichGebert | The drift mechanisms, version check, generated copies with a stale-copy test, command parity, pinned CI, idempotent install and uninstall (`multi-host-distribution.md`, part 1) | The ruleset itself, the 30-row host table (owned by the agent-config references), band and statusline code, vendor benchmark numbers |
| impeccable (pbakaus/impeccable): `tests/skill-behavior/README.md` (all 856 lines), `tests/token-budget.test.mjs`, `scripts/lib/token-budget.js`, `scripts/token-budget.json` (head) | Apache-2.0; repo pbakaus/impeccable, Copyright 2025 Paul Bakaus | The activation-eval design, its measured findings, the Claude Code listing-budget measurement, the token-budget test design and the behaviour-test hygiene (`activation-eval-and-listing-budget.md`) | Impeccable-specific scenarios, per-scenario baselines, API-key and engine setup, model lineups; the numeric caps in the JSON (specific to that skill) |

Retrieved status: all from local archives of the public repositories, no URL fetched. Dates of host facts (Claude Code 2.1.281 listing budget, 2026-11-05; Codex manifest change, 2026-10-07; Claude Code official marketplace, 2026-08-05) are the sources' own and are **not re-verified** here.

Reading limits: the 856-line behaviour README was read in full but the long per-model baseline tables (lines 700-856, earlier cheap-tier runs) only skimmed for method; `agent-portability.md` was read only to its first 60 lines; ponytail `hooks/` and `benchmarks/` were out of scope for this section.

Claims not adopted as fact: every vendor benchmark number (recall percentages, token savings, "x of y" counts) is that vendor's measurement on one roster and few samples; the 1% listing budget and the 220-character survival point are measured on one Claude Code build and not confirmed against Claude Code documentation; the vendor's "Shorter is not free" conclusion is a finding for its own description. Observed defect cited in `multi-host-distribution.md` (stale command copies) was verified by reading the two files, not taken from a summary.

Contradictions with the ledger: the ledger listed "multi-host distribution" as item 4 of the ponytail ports and the activation eval as item 4 of the impeccable ports; in the ponytail file the multi-host item is number 3 (item 4 is the benchmark harness, not taken here). The ledger said only the OpenCode command copy was stale; the source shows the toml command copy too.

## Later sources (2026-12-02)

Folded user-level skills (harness-skill-creator, skill-review): [sources-userlevel-fold.md](sources-userlevel-fold.md).

## Reference repositories re-read, 2026-12-10

| Source | Retrieved | Contributed | Not adopted |
|---|---|---|---|
| `cursor/plugins` `pstack/skills` (58 skills) | cloned 2026-12-10 | sync-marker maintenance pass, typed outcomes, generator and maintainer pairing, lesson filter, enforcement ladder, ablation pruning | Cursor paths, model slugs, hand-kept router tables |
| `mattpocock/skills` (43 skills, v1.3.2) | cloned 2026-12-10 | lifecycle states, removal with replacement and archived page, observed-failure bar | em-dash ban, brand-specific setup |
| `dietrichgebert/ponytail` (v5.3.3) | cloned 2026-12-10 | sticky versus one-shot kinds, output contract, evidence gate, `shortcut:` marker, self-testing graders, size budgets | per-host hook sprawl, hard-coded benchmark figures |

Reading limits: subagent reads, not every file of every repo (ponytail `hooks/band/*`, i18n bodies and most test bodies were not read). Licences were not re-checked for reuse; only ideas were taken and rewritten.

## cloudflare/security-audit-skill, read 2026-12-10

| Source | Retrieved | Contributed | Not adopted |
|---|---|---|---|
| `https://github.com/cloudflare/security-audit-skill` (MIT, Copyright 2025-2026 Cloudflare, Inc.), commit `b76cf16` (2026-12-09); `bench/` harness, tests, CI and validators read by a subagent | 2026-12-10 | `references/skill-effect-measurement-harness.md` (control and pinned arms, run identity by hash, anchored variant builds, paired sign test, judge caching, free pre-run checks, schema plus validator, cost gate, copy-not-link install) | The Node tooling, the 451 benchmark cases, the security-specific scoring, and every published number (vendor-reported, not reproduced) |
| `https://github.com/davepoon/buildwithclaude` (MIT, Copyright (c) 2025 davepoon), commit `492a1ef` (HEAD 2026-12-18; the file last changed in `5c7462e`), `plugins/all-skills/skills/youtube-transcript/SKILL.md` read in full, fetched text treated as data | 2026-12-18 | `references/example-untrusted-transcript-provider.md` (own words; the skill itself is not adopted, only its pattern: untrusted transcript, consent before sending an e-mail, key from the environment and never persisted without a yes; the cache-by-source-URL rule is this pack's addition). Its bundled `scripts/` were not read |

Reading limits: the 8.8k-line benchmark and the 18k-line skill scripts were read by headers and key functions only; nothing was run.

## Frameworks of skills (2026-12-28)

| Source | Read | Contributed | Licence |
|---|---|---|---|
| `obra/superpowers` at 522986d (mirror `upstream/superpowers/`) | All 15 skills; hooks, host manifests, porting and testing docs; release notes in full; a sample of the tests | Activation, handoffs, ledger, status contract, loop limit, rulings, discipline devices, form-to-failure table, pressure tests | MIT, Jesse Vincent; restated, no text copied |
| `cursor/plugins` pstack at 3f7f415 (mirror `upstream/pstack/`) | All 60 skills; scripts skimmed or skipped | Layers and principle leaves, playbook routing, brief and fan-out contracts, blinded evals, models by role | MIT; restated, no text copied |

Reading limits: the cards were produced by six read-only subagents; the measured claims kept here were re-checked in
the release notes and the specification file (8/10 to 5/10, 4.4 against 3.6, the 25-minute review loop, 18 rounds).
superpowers' external eval repository and the pstack guide pages were not available. Not adopted: a "1% chance"
invocation rule and all-capital wording (over-triggering), mandatory test-before-any-edit (not proportional),
"delete the reason, keep the order" (conflicts with explaining flexible steps), host-only frontmatter keys.

## ECC full read (2026-12-28)

MIT, Copyright (c) 2026 Affaan Mustafa. Restated in own words.

- `upstream/ecc/skills/skill-scout/SKILL.md`: search published skills first.
- `upstream/ecc/skills/security-review/SKILL.md`: argument substitution in examples; checked at code.claude.com/docs/en/skills.

## Full read of upstream and archive (2026-12-28)

Mechanisms restated in own words.

- `upstream/ponytail/benchmarks/agentic/run.py` (MIT)
- `upstream/superpowers/docs/porting-to-a-new-harness.md` (MIT)
- `upstream/superpowers/skills/writing-skills/SKILL.md` (MIT)
- `upstream/superpowers/tests/sdd-helper-paths/test-sdd-helper-paths.sh` (MIT)
- `upstream/superpowers/docs/superpowers/specs/2026-07-06-sdd-plan-scoped-workspace-eval-results.md` (MIT)

## Parity with pstack and superpowers (2026-12-28)

MIT. Restated in own words; `scripts/render-graphs.mjs` is vendored (see `scripts/UPSTREAM.md`).

- `upstream/superpowers/skills/writing-skills/` (SKILL.md, every reference, render-graphs.js) (MIT)
- `upstream/pstack/skills/automate-me/SKILL.md`, `reflect/SKILL.md`, `no-prose/SKILL.md`, `setup-pstack/SKILL.md` (MIT)
- `upstream/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md`, `eval.md`, `scripts/bootstrap.ts` (MIT)
- `upstream/pstack/skills/correct/SKILL.md`, `principle-subtract-before-you-add/SKILL.md` (MIT)
