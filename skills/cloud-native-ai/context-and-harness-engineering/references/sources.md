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
