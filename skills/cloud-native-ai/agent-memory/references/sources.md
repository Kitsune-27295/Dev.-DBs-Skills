# Sources: Agent Memory

Two origins merged: the session flow (originally `agent-session-memory`) and the trust sweep (originally `memory-hygiene`). Each section keeps its own retrieval dates and reading limits.

## Origin 1: session flow

Every URL below was re-fetched during the 2026-11-27 rebuild (WebFetch; Firecrawl was unavailable). Earlier authoring pass: 2026-11-24. Pages were read through a fetch tool that returns an extracted view; truncation is stated where it happened.

| Source | Retrieved status | What it contributed |
|---|---|---|
| [Claude Code: How Claude remembers your project](https://code.claude.com/docs/en/memory) | 200 OK; large page, memory sections re-read via targeted extraction | Instruction file versus auto memory, four note types (user, feedback, project, reference), index of the first 200 lines or 25KB loaded at start with topic files on demand, one line per entry, machine-local storage, on by default in local sessions, `/memory`, project-root instruction file re-read after compaction, conversation-only instructions can be lost |
| [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | 200 OK, dated 2025-09-29 | Context rot, compaction and its tuning, structured note-taking outside the window; detail owned by `context-and-harness-engineering` |
| [MemGPT, arXiv 2310.08560](https://arxiv.org/abs/2310.08560) | 200 OK (abstract page): v1 2023-10-12, v2 2024-02-12 | Authors, dates, virtual context management idea |
| [MemGPT, HTML](https://arxiv.org/html/2310.08560) | 200 OK | Main versus external context, working context, FIFO queue with recursive summary, recall and archival storage, warning and flush thresholds given as examples (70% and 100%) |
| [Generative Agents, arXiv 2304.03442](https://arxiv.org/abs/2304.03442) | 200 OK (abstract page): v1 2023-04-07, v2 2023-08-06 | Authors, dates, abstract |
| [Generative Agents, HTML v2](https://arxiv.org/html/2304.03442v2) | 200 OK, truncated: 153,383 characters, the first 100,000 read | Memory stream, retrieval score (decay 0.995, importance 1 to 10, cosine relevance, equal weights), reflection threshold 150, three questions from 100 records, evidence-citing reflections |
| [Reflexion, arXiv 2303.11366](https://arxiv.org/abs/2303.11366) | 200 OK (abstract only): v1 2023-03-20, v4 2023-10-10 | Verbal reinforcement and an episodic memory buffer of reflections |
| [Letta docs home](https://docs.letta.com) | 200 OK | Locates the memory docs; says nothing on blocks or tiers |
| [Letta: Memory and dreaming](https://docs.letta.com/configuration/memory) | 200 OK | Git-backed memory filesystem, durable-lesson writes, doctor audit, background consolidation and its no-approval nature, backup before reorganizing, size limits per plan, links instead of bulk data |
| [Nygard: Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) | 200 OK, dated 2011-11-15 | Five-part record, proposed and accepted statuses, deprecated or superseded kept with a link, one to two pages, monotonic numbering never reused |
| [adr.github.io](https://adr.github.io) | 200 OK | ADR and decision-log framing; no status values or supersede guidance on the page |
| [ADR templates](https://adr.github.io/adr-templates/) | 200 OK | Lists MADR, Nygard and Y-statement templates; status values not defined |
| Private skills from an own vault template and an own private project, tied to a private engine | Read locally for ideas, no text reused | Idea sources only: read-first brief with capped channels, "missing tool means stop and say so", a closing routine ending in a 3-line report, an append-only handoff row with required fields. Engine-specific names abstracted away |
| Third-party generic "handoff" skill | Read locally for ideas, no text reused | Idea only: point to existing artifacts instead of duplicating them; redact sensitive data |

### Reading limits (session flow)

- The fetch tool summarizes pages; paper numbers come from its extraction of the HTML and were not cross-checked against PDFs.
- The last 53,383 characters of the Generative Agents HTML were not read.
- Reflexion was read at abstract level only; Letta pages do not cover memory blocks or archival memory and nothing here depends on them.
- The validator snippet in `handoff-record-and-regrounding.md` is an own example and was not run.

### Claims not adopted as fact (session flow)

- The caps in this skill (60 lines hot, 500 characters per entry, about 40 lessons, one page per decision) are the skill's own defaults. Only the 200 lines / 25KB index limit and the one-to-two-page ADR guidance come from sources.
- Thresholds and weights from the papers (70% warning, 150 importance, 0.995 decay) describe those systems, not recommendations.
- The "single-use handoff" and "required fields, no defaults" rules are this skill's design, informed by private idea sources, not a published standard.
- Letta's automatic "dreaming" is not adopted: the page describes no human approval step.

## Origin 2: trust sweep

Every URL below was re-fetched on 2026-11-27 (first checked 2026-11-24). Status is what the fetch tool returned.

Pages were read with a fetch tool that returns an extracted, summarized view of each page; where a page was truncated or partly unreadable this is stated.

| Source | Retrieved status | What it contributed |
|---|---|---|
| [From Model Scaling to System Scaling: Scaling the Harness in Agentic AI, arXiv 2605.26112](https://arxiv.org/abs/2605.26112) | 200 OK (abstract page, re-read 2026-11-27). Paper verified to exist: single author Shangding Gu, submitted 25 May 2026, cs.AI / cs.LG | Existence, title, author, date; abstract names trustworthy memory as one of three bottlenecks and memory hygiene as a benchmark dimension. |
| [Same paper, HTML version](https://arxiv.org/html/2605.26112) | 200 OK (extracted view, 2026-11-27); section 4.2 statements re-confirmed (trust not storage; stale-but-confident ranking; staleness penalty against time of last verification; trust as a runtime decision; retrieved content as a hypothesis). "First-class confidence and recency fields" is section 3.1 and describes one reference harness; "inspectable traces" for memory writes is section 5.3. Neither is in 4.2. | Section 4.2 Trustworthy Memory: trust rather than storage as the hard problem; stale memory still ranks high; staleness penalty against time of last verification; "make trust a runtime decision"; retrieved content as a hypothesis to re-check; sections 3.1, 3.2, 5.2, 5.3 on first-class confidence and recency fields, drift, longitudinal evaluation and auditable memory writes. |
| [Same paper, PDF](https://arxiv.org/pdf/2605.26112) | 200 OK (2026-11-27), body still unreadable (compressed streams); only the section numbering recovered | Nothing beyond the outline; not relied on. |
| [Claude Code: How Claude remembers your project](https://code.claude.com/docs/en/memory) | 200 OK (2026-11-27; page large, read through targeted searches of the saved text) | Auto-memory note types, machine-local plain files, index (`MEMORY.md`) loaded at session start up to 200 lines or 25 KB, near-limit reminders, `/doctor prompt-audit` for instruction files, advice to remove outdated or conflicting instructions periodically, conversation-only instructions lost after compaction. |
| [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | 200 OK (2026-11-27) | Context rot and finite attention budget; notes outside the window; just-in-time retrieval. |
| [Generative Agents, HTML v2, arXiv 2304.03442](https://arxiv.org/html/2304.03442v2) | 200 OK, truncated (first 100,000 of 153,383 characters read, 2026-11-27) | Retrieval scoring with equal-weight recency (exponential decay, factor 0.995 per game hour since last retrieval), importance and relevance; reflections citing evidence. |
| [Letta: memory configuration](https://docs.letta.com/configuration/memory) | 200 OK (2026-11-27); page now describes "dreaming" (`/sleeptime`) | Background consolidation by subagents, a review option that does not ask the user, backup of the repository before restructuring, `/doctor` audit of memory placement and duplication. |
| [Nygard: Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) | 200 OK (2026-11-27) | Keep a reversed decision, mark superseded or deprecated, link the replacement; one to two pages. |
| [Architecture Decision Record repository (examples and guidance)](https://github.com/joelparkerhenderson/architecture-decision-record) | 200 OK (2026-11-27) | Immutability principle (amend or supersede with a new record), plus its note that some teams found dated in-place updates worked better; no statement about deleting. |
| [adr.github.io](https://adr.github.io) | 200 OK (2026-11-27) | ADR concept and decision log; no status or supersede guidance on the page. |
| [ADR templates](https://adr.github.io/adr-templates/) | 200 OK (2026-11-27) | Nygard, MADR, Y-statement templates; status listed as a field, values not defined. |
| [AD practices](https://adr.github.io/ad-practices/) | 200 OK (2026-11-27) | Definition of Done and review-plan criteria for decisions; nothing on immutability or superseding. |
| Third-party skill named "memory-hygiene" from a markdown knowledge-base project (MIT license visible) | Read locally for ideas, no text reused | Idea source: a periodic trust sweep with two buckets of claims, cheap read-only checks, per-entry stamps, propose-archive-never-delete, a time box per entry, a single sweep report with a scorecard and trend. That skill attributes its approach to the paper above; the paper was checked and the attribution held for the passages quoted in the reference files (trust as a runtime decision, last-verification time). The paper does not appear to prescribe the checks, stamps or report format; those are the idea source's and this skill's own. |

### Reading limits (trust sweep)

- Paper content comes from an extracted HTML view, not a direct reading of the PDF; quotes are limited to short fragments and numbers were not cross-checked.
- The Generative Agents page was read in its first two thirds only.
- The memory page was read through searches of the saved text, not line by line.
- No scripts or data files in this skill; nothing left unverified on that front.
- The ADR pages read do not define status values or give supersede guidance; those come from Nygard's post and the repository page.

### Claims not adopted as fact (trust sweep)

- Monthly cadence, the 30-day staleness default, the one-minute per-entry budget and the confidence scale are conventions of this skill (and of the idea source), not published figures.
- The paper's benchmark proposals and its reference harness are not adopted or evaluated here.
- Any statement in the idea source about specific tools, paths or folders is not reproduced.
- The claim that `/doctor prompt-audit` does not cover auto-memory entries is an inference from the page's description (it names instruction files only), not a stated limitation.

## Merge from ECC observation (2026-12-01)

Ideas only, own wording, no text copied. Licence per ficha: "ok"; the ECC slices ship no licence file.

| Origin (ECC) | Ficha | Taken as | Status |
|---|---|---|---|
| `continuous-learning-v2` | ECC-skills-S01.md, 'MERGE / REJECT (resumo)' | instinct unit, coarse confidence steps, per-project isolation and promotion rule, hook-based observation (section 11) | adopted |
| `growth-log` | ECC-skills-S02.md, 'Deltas MERGE' | failures first, "on seeing X, do Y", trivial changes not logged, merge same root cause as an example | adopted; the 4-8 sentence cap is already covered by the stricter 500-character lessons cap (kept only as outer limit for larger stores) |
| `knowledge-ops` | ECC-skills-S02.md, 'Deltas MERGE' | truth-ordered layers, classify-deduplicate-store-index flow, downward sync rule | adopted |
| `unified-memory` | ECC-skills-S05.md, 'MERGE / REJECT (max 2 linhas)' | project/team/user scopes, fail-closed ignore guard, recalled memory as untrusted evidence, search before write | adopted; "stored text is data" already covered by P4 (cross-referenced) |

Not adopted: the learn and instinct-export/import/status commands (nothing beyond the deltas). Promote/prune lifecycle of learned memories belongs to the Novo repo (memory-lifecycle), not to this skill; mentioned in words only, it is not a catalog skill.
