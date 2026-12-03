# Sources: Multi-Agent Coordination

Every URL below was re-fetched during the 2026-11-27 rebuild (WebFetch; Firecrawl was unavailable). Earlier authoring pass: 2026-11-24.

| Source | Retrieved status | What it contributed |
|---|---|---|
| [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) | 200 OK (summarizing fetch tool) | Orchestrator-worker design, effort-scaling rules, failure modes (50 workers for simple queries, endless searching, continuing after enough results), reported 90.2% / 4x / 15x / 80% / up-to-90% figures, plan saved outside context, resume from checkpoints, end-state evaluation, judge rubric, references instead of copies, where multi-agent does not fit |
| [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents) | 200 OK, dated 2024-12-19 (summarizing fetch tool) | Start-simple advice, stopping conditions, human checkpoints; pattern menu is owned by `model-effort-routing` |
| [Claude Code, Subagents](https://code.claude.com/docs/en/sub-agents) | 200 OK; page is 114,792 characters, the first 100,000 were read, the last 14,792 were not | Own context and delegation message, helper versus main conversation, default nesting of three layers, 20 concurrent subagents, background default, worktree isolation, resume by message, only the summary returns |
| [Claude Code, Agent teams](https://code.claude.com/docs/en/agent-teams) | 200 OK (full text). Page says teams are experimental and disabled by default | Lead, teammates, task list and mailbox, three task states, file-locked claiming, no inherited history, no consent by message, 3 to 5 teammates, 5 to 6 tasks each, file-ownership advice, competing hypotheses, limitations, five-minute cache default |
| [Cognition, Don't build multi-agents](https://cognition.com/blog/dont-build-multi-agents) | 200 OK, dated 2025-06-12 (the earlier cognition.ai address redirected; not re-tested) | Two principles (share full traces; actions carry implicit decisions), failed split example, single-threaded default, compression step |
| [LangChain docs, Multi-agent](https://docs.langchain.com/oss/python/langchain/multi-agent) | 200 OK (summarizing fetch tool) | Patterns (subagents, handoffs, skills, router, custom workflow), when multi-agent helps, one call-count comparison |
| [LangGraph, multi-agent concepts](https://langchain-ai.github.io/langgraph/concepts/multi_agent/) | Returned only a "Redirecting..." stub again; not read | Nothing adopted |
| Third-party skill family for running a group of agents with a board, monitor, narrator and pane summary | Read locally for ideas, no text reused; license not visible | Ideas only: coordinator does not do the work, numbered board with addressing, one nudge to one member, public briefs, ownership before launch |
| Third-party MIT plugin skills for subagent-driven development and parallel dispatch | Read locally for ideas, no text reused; MIT license file visible | Ideas only: fresh member per task, independent review, fix-round caps, ledger of rulings |

## Reading limits

- Anthropic and LangChain pages were summarized by the fetch tool; re-open the original before using a number in a decision record.
- The last 14,792 characters of the subagents page were not read.
- The board format, role table, monitor procedure, ruling format and shutdown protocol are this skill's own design, not published standards.
- No scripts or data files in this skill; none were run.

## Claims not adopted as fact

- "About 15x tokens", "90.2% better" and the 80% variance figure are vendor figures for a research workload and one benchmark; reported as claims, never as general laws.
- Thresholds (3 to 5 members, one verifier per 2 to 4 workers, a monitor tick of a few minutes, about three alerts) are heuristics from product docs or idea sources.
- Cognition's statement about subagent tooling describes mid-2025 and is contradicted by current Claude Code docs.
- Agent-team behavior is a snapshot of an experimental feature and may change.
- Anthropic's remark that most coding tasks have fewer parallelizable parts is a qualitative claim, not measured here.

## ECC merge deltas (2026-12-01, ticket 75)

Origin: the ECC observation fichas (ECC repo v2.2.3, MIT; ideas only, no source text copied, source not read by this builder). The gan-style-harness idea carries a restricted (community) origin: written from the ficha in own words only, nothing taken from the source or from the similar MIT gan-* agents and commands.

| Origin id | Ficha pointer | Delta taken | Where it lives |
|---|---|---|---|
| `parallel-execution-optimizer` (skill) | ECC-skills-S04.md, "MERGE (deltas)" | Lane matrix, isolated writes, bounded homogeneous work, verification table | `references/lanes-pipelines-and-loops.md` section 1 |
| `ralphinho-rfc-pipeline` (skill) | ECC-skills-S04.md, "MERGE (deltas)" | RFC units with acceptance tests, merge queue, whole-system check | same file, section 2 |
| `team-agent-orchestration` (skill) | ECC-skills-S05.md, "MERGE / REJECT (max 2 linhas)" | Work card, single integrator | same file, section 3; `SKILL.md` section 5 |
| `common/agents` (rule) | ECC-rules.md, "Common - detalhe" | Completion contract, no re-delegation of a sized task | `SKILL.md` section 2; reference section 6 |
| `loop-operator / loop-start / loop-status` (agent + commands) | ECC-agents.md, "MERGE (deltas)" | Mandatory stop condition, safe vs fast mode and runbook, intervene on stall | reference section 4; `SKILL.md` section 10 |
| `multi-execute` (command) | ECC-commands.md, "Duplicados do fluxo mattpocock (resumo)" | Single filesystem writer, others propose | `SKILL.md` section 5 |
| `epic-claim / epic-unblock` (commands) | ECC-commands.md, same section | Claim stamp with audit comment; blocked-unit sweep | reference section 3 |
| `gan-style-harness` (skill, origin community) | ECC-skills-S02.md, "Deltas MERGE" | Strict evaluator with rubric, sprint contract, 5-15 iterations, large tasks only | reference section 5 |

Already covered, not added: multi-perspective review roles (existing verifier and reviewer role, competing hypotheses in section 8, lenses in section 1); the stall monitor and caps (sections 7 and 10).

Not adopted: the common/agents roster and proactive auto-invocation (conflicts with the local cost policy, see `model-effort-routing`); multi-voice decision support (`council`). The 5-15 iteration range is the ficha's figure, a starting heuristic, not a measured result.

## Origin: mattpocock/skills `in-progress/chief-of-staff` (merged 2026-12-02)

- Source: [mattpocock/skills](https://github.com/mattpocock/skills), path `skills/in-progress/chief-of-staff/SKILL.md`; MIT License, Copyright (c) 2026 Matt Pocock; retrieved 2026-12-02 from an extracted copy of the repository. Upstream marks the skill in progress.
- Taken: the delegate stance (fresh-context background subagents, context-pointer briefs, relay outcome first, offer recurring jobs), the procedures to delegate, the dated-history wiki (index, ingest, query, lint, write history not the present) and the after-friction offers, in `references/chief-of-staff-delegate-and-remember.md`, near-verbatim and trimmed.
- Adapted: upstream's relative skill paths (`../retro/SKILL.md` and similar) became pack skill names; a pointer to `agent-memory` for session memory and to `SKILL.md` for the multi-member team case was added.
- Not adopted: upstream `disable-model-invocation` key (this pack keeps `name` and `description` only), `agents/openai.yaml`. The wiki is upstream's design; no cost or effectiveness claim is made for it.

---

## Merged from `council` (2026-12-03)

# Sources - council

## Origin
Idea taken from an internal ficha of a third-party skill collection (MIT-licensed source; ficha ECC-skills-S01, entry "council"), summarised in the maintainer's own words. No third-party text, lists or examples were copied. A second collection skill (a multi-model variant) was rejected because it sends drafts to an outside provider; only its idea of labelling same-vendor review honestly is kept, as section 5. A persona-simulation skill of community origin is not a source.

## Licence
Source collection MIT, no restriction on ideas. This skill's text is original.

## Baseline gaps (what an agent without the skill does)
Analytical baseline from the three admission requests; no scored with/without run has been executed yet.
1. "Monorepo or polyrepo?": the agent answers in one voice with a confident pros/cons list and a pick; no independent opposition, no dissent recorded.
2. "Launch now or wait?": the agent asks several clarifying questions or hedges with "it depends"; no committed position first.
3. "I want second opinions": if it delegates at all, it passes the whole conversation and its own view to the helpers, so they mirror it, and it merges the answers into one consensus.
Gaps: no commit-first step, no context isolation, no dissent-preserving synthesis, no same-vendor label.

## Claims not adopted
- Four "personas" with invented backgrounds (no evidence they raise quality; roles here are functions, not characters).
- Cross-vendor council through a third-party API (privacy and consent risk).
- Fixed vote counting or majority rule: the user decides.

## Reading limits
Neighbor skills read in this pack for boundaries only. No external URL fetched.
