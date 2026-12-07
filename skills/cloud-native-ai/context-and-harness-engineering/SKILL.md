---
name: context-and-harness-engineering
description: "Owns context engineering, harness engineering, and agent operations: minimal high-signal context per turn, JIT retrieval, compaction, sub-agent isolation, cache-safe trimming/logging, prompt caching strategy (prefix layout, tenant key scoping, hit-rate measurement), lean tool definitions, feedforward guides and feedback sensors, always-loaded context audits, transcript cost reports, read-only codebase automation recommendations, and reversible agent-config migrations. Not for authoring/packaging skills or SKILL.md spec limits (use skill-creation-workflow), instruction-file routing (use skill-orchestrator), model/effort choice (use model-effort-routing), or RAG/agent topologies (use agentic-rag-architecture). Use when tasks outgrow context, prompt caches miss or invalidate, tools burn tokens, agents repeat mistakes, or you need a context audit, transcript cost report, automation recommendation, session hook, or config migration."
---

# Context & Harness Engineering

One idea: **model attention is a finite resource and recall degrades as the window fills ("context rot")**, so deliver the **smallest high-signal token set** each turn (**context engineering**) and govern the agent with an outer loop of **feedforward guides and feedback sensors** (**harness engineering**). Skill format, authoring, admission and hosting are not here: they live in `skill-creation-workflow`. Sources, retrieved statuses and claims not adopted: [references/sources.md](references/sources.md).

> **Scope boundary:** runtime LLM application topologies (workflows vs agents, hybrid RAG, tool ergonomics at application level): `agentic-rag-architecture`. Writing, testing, packaging, admitting or hosting a skill and every SKILL.md spec number: `skill-creation-workflow`. Instruction-file routing: `skill-orchestrator`. Model, effort and spend levers: `model-effort-routing`.

## Modes and use cases

| Task or symptom | Go to / read when |
|---|---|
| "Context fills up on long tasks" / "agent forgets earlier decisions" | Section 2 + [references/long-horizon-context-strategies.md](references/long-horizon-context-strategies.md) (read when a task outgrows one window) |
| "Our prompt cache keeps invalidating" / code trims or logs context | Section 2 cache-safe block + [references/cache-safe-context-handling.md](references/cache-safe-context-handling.md) (read when code mutates or logs context) |
| "Design prompt caching, cut repeated prompt spend, estimate cache hit rate" | Section 5 + [references/mode-prompt-caching-strategy.md](references/mode-prompt-caching-strategy.md) (read when laying out prefixes, scoping cache keys, or measuring cache hits) |
| "Tool definitions eat the first turn" / "trim this tool schema" | [references/tool-definition-context-economy.md](references/tool-definition-context-economy.md) (read when writing or trimming tool definitions) |
| "Does removing this tool, rule or hook hurt?" / "new model: re-test our harness" / "compare harness variants on cost" | Section 3, rule 7 + [references/harness-change-measurement.md](references/harness-change-measurement.md) (read when adding, pruning or merging tools, rules or hooks, or after a model upgrade) |
| "The agent keeps repeating the same mistake" / "what checks after edits" | Section 3 + [references/harness-guides-sensors-and-steering.md](references/harness-guides-sensors-and-steering.md) (read when designing guides and sensors) |
| "What do we load on every turn, and what should go?" | Section 4 + [references/context-stack-audit-report.md](references/context-stack-audit-report.md) (read when auditing always-loaded context) |
| "How much did our agent sessions cost from transcripts?" | Section 5 + [references/mode-agent-cost-report.md](references/mode-agent-cost-report.md) (read when computing token/dollar reports from session logs) |
| "What hooks, skills, subagents or MCPs should this repo add?" | Section 5 + [references/mode-codebase-automation-recommender.md](references/mode-codebase-automation-recommender.md) (read when scanning a repo to recommend automations without installing) |
| "Migrate Claude/Cursor/Codex/Gemini agent configs to another tool" | Section 5 + [references/mode-agent-config-migration.md](references/mode-agent-config-migration.md) (read when discovering, planning, and exporting a reversible config bundle) |
| "How do skills fit the context budget?" | Section 1 (pointer only) |

## 1. Skills as a context mechanism (pointer only)

A skill is a progressive-disclosure module: only its name and description are resident, the body loads on activation, references and scripts load on demand. The stages, token figures and size recommendations are specification facts owned by `skill-creation-workflow` (`references/skill-spec-and-authoring-rules.md`); do not restate them here. What this skill adds is the budget view: every always-on token is paid every turn, so detail that matters to one workflow belongs on the on-demand side.

## 2. Context engineering principles

Prompt engineering optimizes static wording; **context engineering** curates the whole token state (system prompt, tool definitions, retrieved data, message history, tool outputs) on every turn. Source: Anthropic's context-engineering article.

- **Altitude:** avoid both brittle hardcoded if-else logic and vague guidance. Use clear sections, start from a minimal prompt on the strongest model, and add instructions only for observed failure modes.
- **Examples over edge-case lists:** a few diverse canonical examples anchor behavior better than long rule lists.
- **Tools:** self-contained, clearly scoped, token-efficient; overlapping tools make selection ambiguous. Trimming definitions: [references/tool-definition-context-economy.md](references/tool-definition-context-economy.md) (read when writing or trimming tool definitions: minimal context, rules on the parameter, bounded outputs, first-turn token measurement).
- **Action space and observations:** expose few tools of the right granularity (one tool per user-visible step, not per API endpoint); make each result carry the state and the suggested next step; return a tool error as recovery guidance (what failed, what to try), not a bare code.
- **Hybrid just-in-time retrieval:** pre-load a small stable core (for example `CLAUDE.md`), keep lightweight handles (paths, queries, links) for the rest, and let the agent load on demand; folder names and timestamps act as relevance signals.
- **Long-horizon tasks** (selection rule and failure modes: [references/long-horizon-context-strategies.md](references/long-horizon-context-strategies.md), read when a task outgrows one window): (1) **compaction** (keep decisions and open bugs, drop redundant tool output; tune for recall first, then precision; clearing old tool results is the lightest form), (2) **structured note-taking** outside the window, (3) **sub-agent isolation**, where a clean-window specialist explores and returns a condensed summary (the article says often 1,000 to 2,000 tokens).

### Cache-safe handling (block)

Where prompt caching is in use: never mutate the stable prefix (append only; volatile data goes last); detect UUIDs and timestamps without rewriting them; make compaction reversible with a retrieval handle; log types, ids and counts, never payloads. Invariants, detection, handle design, logging rules and tests: [references/cache-safe-context-handling.md](references/cache-safe-context-handling.md) (read when code trims, rewrites or logs context for a model).

## 3. Outer harness engineering (`Agent = Model + Harness`)

Source: Birgitta Böckeler on martinfowler.com (2026-04-02). "Harness" means the user-built controls around a coding agent, so a human can supervise less.

| | **Feedforward: Guides** (before the agent acts) | **Feedback: Sensors** (after it acts) |
|---|---|---|
| **Computational** (deterministic, fast, CPU) | LSP and code intelligence, codemod recipes, scaffolds | Tests, type checkers, linters, structural tests (ArchUnit-style), mutation tests |
| **Inferential** (semantic, slower, non-deterministic) | `AGENTS.md`, skills, conventions in prose | AI code review, LLM-as-judge |

Operating rules (full text: [references/harness-guides-sensors-and-steering.md](references/harness-guides-sensors-and-steering.md), read when designing feedforward and feedback controls):
1. **Pair them.** Guides alone never learn whether the rules worked; sensors alone let the agent repeat predictable mistakes.
2. **Keep quality left.** Cheap computational sensors before integration; expensive inferential ones and mutation testing later, plus continuous drift sensors (dead code, dependency rot, SLO signals).
3. **Three regulation categories:** maintainability (easiest today, mature tooling), architecture fitness (fitness functions: performance, import direction, observability), behavior (the "elephant in the room": a green AI-written test suite is weak evidence; anchor with a spec, approved fixtures, contract tests and human review).
4. **Harnessability:** strong typing, explicit module boundaries and opinionated frameworks make sensors easier to build. The human job is steering: turn a recurring failure into a tighter guide or a new sensor.
5. **Task-local harness with an eval gate:** for one-off work, assemble the smallest set of guides and sensors for that task, with a pass/fail gate before the result is accepted; extract a reusable skill only when the same work repeats (`skill-creation-workflow` owns how); keep the user's input boundaries (what was given, what is off limits) intact through every step.
6. **Deterministic harness scorecard:** a harness audit runs fixed checks grouped in fixed categories, each normalised to 0-10, with no ad hoc points; the same checks on the same commit must give the same score. Judge a harness change by repeated attempts (pass@k), designed in the capability-ecosystem repo (packages/eval-bench), not restated here.
7. **Measure a harness change on accuracy and cost per task.** Before adding, merging or pruning a tool, rule or hook, and again after every model upgrade, run a fixed task set on the same model and record tokens, turns, tool calls, cache-hit share and cost per task next to the pass rate; keep the cheaper variant only if accuracy holds, and repeat runs for noise. The talk behind this (Schmid, Google DeepMind) reported about half the cost per task at equal score for a bash-only harness, from single runs on a vendor model, not independently verified; "delete 90%" is its title, not a rule, and the gain depends on the model (a weaker one chains fewer commands). Pushes, migrations and secrets stay behind permissions and hooks whatever the ablation shows. Protocol: [references/harness-change-measurement.md](references/harness-change-measurement.md) (read before changing the tool set); skills and instruction files use the off-switch test in `skill-creation-workflow`.

## 4. Context-stack audit (report-only)

To audit what an agent loads on every turn (instruction files, auto-loaded memory, hook-injected rules, skill metadata, tool definitions): rank by token cost, classify risk, report the delta against the previous report and change nothing. Procedure and report shape: [references/context-stack-audit-report.md](references/context-stack-audit-report.md) (read when asked to audit always-loaded context). Governance of the instruction files themselves: `skill-orchestrator`. A question of the kind "how much context is left?" is answered only with the harness's own native command, without reading files or running tools; a static estimated audit is run only on explicit request.

## 5. Operational modes (prompt caching, cost reports, automation advice, config migration)

- **Prompt caching strategy:** put stable bytes first (`tools -> system -> messages`) and volatile data last; scope custom cache keys per tenant with authorization checked before reuse; never pad to reach minimum length; report measured hit rates. Full playbook: [references/mode-prompt-caching-strategy.md](references/mode-prompt-caching-strategy.md).
- **Agent cost report:** parse session JSONL transcripts, deduplicate by `(message.id, requestId)`, price cache reads/writes separately against a dated price table, and tag every figure (`Measured`, `ESTIMATED`, `Billed`, `Extrapolated`, `Unavailable` — never `$0`). Method: [references/mode-agent-cost-report.md](references/mode-agent-cost-report.md).
- **Codebase automation recommender:** read-only bounded scan of the repo and existing machine surface; recommend at most two items per type (preferring hooks -> instruction rules -> skills -> subagents -> MCP servers) with file evidence and rejected items, installing nothing. Procedure: [references/mode-codebase-automation-recommender.md](references/mode-codebase-automation-recommender.md).
- **Agent config migration:** read-only discovery across tools, reviewed plan before writing, and a removable new bundle in the target directory — never editing sources, never printing secrets, and reporting every unmigrated item. Workflow: [references/mode-agent-config-migration.md](references/mode-agent-config-migration.md).

## Mistakes to Catch

- **Bloated always-on context:** a vague description or an oversized always-loaded file puts detail nobody needs into every turn and dilutes the task.
- **Feedforward only:** strict `AGENTS.md` or skill rules with no fast sensor to catch violations.
- **Unbounded history:** tens of thousands of tokens of raw tool logs kept in a long task instead of clearing, notes, compaction or delegation.
- **Trimming the prefix in place:** editing or reordering early context to save tokens invalidates the cache for the whole conversation.
- **Pruning on accuracy alone, or on one run:** a leaner harness that passes the same tasks can still cost more turns, or lose a guard; record cost per task, repeat runs, and test on the model you route to.
- **A quiet sensor taken as proof:** a sensor that never fires may mean good quality or weak detection; seed a known defect to find out.

## Quick Decision Checklist

- [ ] Does every always-loaded piece earn its per-turn cost, with the rest behind on-demand loading?
- [ ] Is every feedforward guide paired with a fast computational sensor?
- [ ] For a long task, are old tool results cleared, notes kept, or work delegated to a clean sub-agent?
- [ ] Does code that trims or logs context keep the prefix byte-stable and avoid logging payloads?
- [ ] Are AI-generated green tests anchored by specs, fixtures, contract tests or human review?

## Deep references

- [Prompt Caching Strategy](references/mode-prompt-caching-strategy.md): read when laying out cacheable prefixes, scoping tenant cache keys, estimating savings, or diagnosing cache misses.
- [Agent Cost Report](references/mode-agent-cost-report.md): read when calculating token usage and dated-price cost estimates from agent session transcripts.
- [Codebase Automation Recommender](references/mode-codebase-automation-recommender.md): read when scanning a repo read-only to recommend hooks, instruction rules, skills, subagents, or MCP servers without installing anything.
- [Agent Config Migration](references/mode-agent-config-migration.md): read when migrating instructions, skills, MCP servers, commands, rules, or subagents between coding agents as a reversible bundle.
- [Long-Horizon Context Strategies](references/long-horizon-context-strategies.md): read when a task outgrows one window: compaction, notes, sub-agents, just-in-time retrieval.
- [Cache-Safe Context Handling](references/cache-safe-context-handling.md): read when code trims, rewrites or logs context for a model: prefix stability, volatile-content detection, reversible compaction, logging rules.
- [Tool Definition Context Economy](references/tool-definition-context-economy.md): read when writing or trimming tool definitions: minimal context, rules on the parameter, bounded outputs, first-turn token measurement.
- [Harness Change Measurement](references/harness-change-measurement.md): read when adding, pruning or merging tools, rules or hooks, or re-testing a harness after a model upgrade: accuracy plus cost per task, ablation, guarded-path limits.
- [Harness Guides, Sensors and the Steering Loop](references/harness-guides-sensors-and-steering.md): read when designing feedforward and feedback controls for coding agents.
- [Context Stack Audit (Report-Only)](references/context-stack-audit-report.md): read when asked to audit always-loaded context: token ranking, risk classes, delta against the previous report.
- [Always-On Rule Injection Hooks](references/always-on-rule-injection-hooks.md): read when designing or debugging session, prompt and subagent hooks that keep a ruleset active: level switching, compaction survival, subagent reach, fail-open stdin, per-project state, injection-safe paths.
- [Trigger Evals](references/trigger-evals.md): should-trigger and near-miss prompts for this skill's description.
- [Sources](references/sources.md): every URL with retrieved status, reading limits and claims not adopted.
- [references/breakdowns-and-honest-limits.md](references/breakdowns-and-honest-limits.md) — read when you need Breakdowns and Honest Limits.
- [references/config-surfaces-by-agent.md](references/config-surfaces-by-agent.md) — read when you need Configuration Surfaces by Agent.
- [references/harness-install-matrix.md](references/harness-install-matrix.md) — read when you need Harness Install Matrix (skills folders, frontmatter, hooks, subagents).
- [references/mapping-and-lossy-conversions.md](references/mapping-and-lossy-conversions.md) — read when you need Mapping and Lossy Conversions.
- [references/per-host-hook-contracts.md](references/per-host-hook-contracts.md) — read when you need Per-host hook contracts and the always-on tier table.
- [references/prefix-diagnosis-and-estimate.md](references/prefix-diagnosis-and-estimate.md) — read when you need Prefix Diagnosis and Offline Estimate.
- [references/pricing-and-estimate-labeling.md](references/pricing-and-estimate-labeling.md) — read when you need Pricing and Estimate Labeling.
- [references/safe-migration-procedure.md](references/safe-migration-procedure.md) — read when you need Safe Migration Procedure.
- [references/signals-to-recommendations.md](references/signals-to-recommendations.md) — read when you need Signals to Recommendations.
- [references/transcript-usage-accounting.md](references/transcript-usage-accounting.md) — read when you need Transcript Usage Accounting.
