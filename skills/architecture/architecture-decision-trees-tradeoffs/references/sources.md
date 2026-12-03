# Sources for the architecture-decision-trees-tradeoffs skill

Every URL below was re-fetched on 2026-11-27 with a page-reading tool (summaries, not raw text). Statements are in this pack's own words.

| # | Source | Retrieved status | What the skill takes from it |
|---|---|---|---|
| 1 | https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/ | 200, read (page updated 2026-11) | Styles as constraints, the six-style table, microservice constraint example, selection advice, four cross-cutting challenges. |
| 2 | https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/technology-choices-overview | 200, read | Decision categories (compute, containers, hybrid, identity, storage, data stores, analytics, AI/ML, networking, integration, messaging, IoT) and AWS/GCP-to-Azure maps. |
| 3 | https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/compute-decision-tree | 200, read (page updated 2026-11) | Migrate versus build-new flowchart, lift and shift versus cloud optimized, hosting-model spectrum, tables for nodes, networking, team skills, scale limits, single-region platforms. |
| 4 | https://developertoarchitect.com/resources.html | 200, read | Characteristics worksheet, styles worksheet (star chart), patterns cross-reference, ADL; 20-minute rule is linked, not defined. |
| 5 | https://nealford.com/katas/ | 404 on 2026-11-27 (and its about page) | Nothing adopted from it now. |
| 6 | https://www.architecturalkatas.com/ (added 2026-11-27) | 200, read | Kata origin with Ted Neward, rationale, moderator and lead pages. |
| 7 | https://github.com/pkardas/notes/blob/master/books/fundamentals-of-architecture.md | 200, read twice with targeted questions | First law, characteristic criteria, quantum, fitness function, entity trap, stamp coupling, fallacies, decision anti-patterns, ADR sections, risk storming, sinkhole, service-based 4-12, SOA verdict. Third-party study notes, secondary. |

## Reading limits
- Fetch tool summaries are paraphrases of long pages; the Azure tables were read in full for the compute page only.
- Source 7 is a reader's notes, not the book. Its quotes are the notes' wording.
- Azure numbers are true on the read date; quotas change.
- No scripts or data files in this skill; nothing to run.

## Claims not adopted as fact
- "Second Law: why is more important than how": the notes as fetched attach a different sentence to the second law, so the skill keeps only "why over how" as a lesson.
- The Richards and Ford star ratings and the list of styles on the styles worksheet: the chart itself was not read.
- Kata group size (3-5), several groups per session, moderator draws a kata, peer voting: came from the dead katas page or the earlier notes read; not re-confirmed.
- Connascence kind ranking, quantum-and-shared-database rule, plug-in quantum, granularity advice, stamp-coupling mitigations, the 1 GB/s arithmetic, the notes' characteristic item lists and driver mapping, cache-type trade-offs, data-loss mitigations, correlation-ID advice and the risk-matrix scoring: not re-found in the 2026-11-27 pass; removed or marked as not re-read.
- The "10k+ users" figure for space-based architecture: unclear in the notes; removed.
- The 8 fallacies and "synchronous by default, asynchronous when necessary" are practitioner heuristics from a secondary source.

---

## Merged from `microkernel-plugin-architecture` (2026-12-03)

# Sources: Microkernel / Plug-in Architecture

Every URL below was re-fetched on 2026-11-27 with WebFetch (Firecrawl had no credits).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://quality.arc42.org/approaches/plugin-architecture | 200 OK | Intent, mechanism, isolation dial, four failure modes, verification recipe (compliance suite, chaos plugin, 100 load/unload cycles, p99 alert at 10 percent), use and skip rules, neighbors, battery-driver example |
| https://csse6400.uqcloud.net/handouts/microkernel.pdf | 200 OK, PDF (dated 9 March 2026, last updated 2023-03-04); the fetch summarizer could not read it, so the text was extracted locally and read | Four elements, Independent Plug-in, Standard Interface and Domain Standard Interface principles, payroll example and `adjustPay` interface, technical vs domain partitioning, distributed microkernel, REST/RMI contracts, plug-in databases, adapter plug-ins |
| https://github.com/ahmedhammad97/Software-Architecture-Patterns-Notes | 200 OK; personal notes repository (secondary) | Registry requirement, plug-in communication options, dependency concern; ratings are an image and not read |
| https://software-architecture-guild.com/guide/architecture/fundamentals/architecture-styles/ | 200 OK | Microkernel grouped under monolithic styles, ideal for customizable product platforms, warning on plug-in dependency management |

## Reading limits

- The Hammad ratings comparison is an image; no rating is adopted.
- Whether the Hammad notes derive from Richards's booklet was not confirmed from the page text.
- The code sketches are my own and were not executed.

## Claims not adopted as fact

- Microkernel as the "limiting case where even built-in features are plugins" attributed to Richards and POSA (earlier draft): not on the pages read.
- Extension hooks and marketplaces as arc42 neighbor approaches (earlier draft): not listed on the page.
- ServiceLoader and Python entry points as arc42 mechanisms (earlier draft): the page names none; they stay as general practice.
- High evolutionary-design ratings and lower scalability for single-process hosts (earlier draft): the ratings were not readable.
- Sandbox examples (child process, WASM, container), memory caps and per-call timeouts: the skill's own advice, not sourced.

---

## Merged from `pipes-and-filters-pattern` (2026-12-03)

# Sources for the pipes-and-filters-pattern skill

Last verified 2026-11-27. All pages re-fetched with WebFetch on that date; summaries are in our own words.

| # | Source | Status | What the skill takes from it |
|---|---|---|---|
| 1 | Microsoft Azure Architecture Center, "Pipes and Filters pattern", https://learn.microsoft.com/en-us/azure/architecture/patterns/pipes-and-filters | Read, 200 OK; page date 2026-11-16 | Filters, pipes, composition, contract; reordering limits; throughput and latency; streaming; compensating transactions; the issues list (boundaries, complexity, backpressure, ordering, payload size, access control, reliability, idempotency, context, message tolerance, error handling); when to use or avoid; the queue-based image example and its retry-safety warning; Bash pipe example. |
| 2 | Microsoft Azure Well-Architected Framework, "Architecture design patterns that support reliability", https://learn.microsoft.com/en-us/azure/well-architected/reliability/design-patterns | Read, 200 OK; ms.date 2024-10-10, live copy updated 2026-08-17 | One-line reliability roles of Pipes and Filters, Claim Check, Competing Consumers, Queue-Based Load Leveling, Idempotent Consumer, Retry, Circuit Breaker, Compensating Transaction, Saga, Sequential Convoy, Rate Limiting, Throttling. |
| 3 | Software Architecture Guild, "Architecture Styles", pipeline section, https://software-architecture-guild.com/guide/architecture/fundamentals/architecture-styles/#pipeline-architecture | Read, 200 OK | Short overview only: ordered stages, suits media streaming and batch processing, scaling named as the challenge. |

## Reading limits

- The Azure GitHub demo and the Spring Integration and Apache Camel samples linked from source 1 were not opened. The C# snippet is not reproduced.

## Claims not adopted

- Pump, filter, pipe, sink as a four-component taxonomy, and fit for compilers, Unix shells and ETL attributed to source 3: the section does not say this. The Azure page does show a Bash pipe. The terms pump and sink survive in the skill only as our labels.
- `maxDeliveryCount` and "DLQ" wording: Service Bus and dead-letter details are not on the pattern page, which says to set aside failed messages visibly. Dead-letter mechanics belong to `background-worker-job-scheduler`.
- Illustrative numbers from the old text (1 ms vs 150 ms, a stage 100 times slower, 10 GB buffers): invented, removed.
- "Pairing with Competing Consumers" as stated on the pattern page: it appears in the reliability list only; the old text over-attributed it.

## Nuances

- Source 3 presents the pipeline as a monolithic style, while source 1 spreads the same idea across queues; the skill's answer is to start in-process and separate on a named reason.

## ECC synthesis merge (2026-12-01)

Idea only, own words, no source text copied. Licence: the ficha marks it as MIT/Apache with attribution.

| Origin id | Ficha | Adopted | Not adopted |
|---|---|---|---|
| `recsys-pipeline-architect` (skill) | idea-level observation notes (not published), "MERGE (deltas)" | Six-filter variant for top-K per (user, context); fit for RAG rerankers and task prioritisation (section 5) | Recommender-specific detail |

Credit kept: the source attributes its pattern to a third-party (xAI) pipeline design released under Apache-2.0; this skill restates only the generic stage ordering.
