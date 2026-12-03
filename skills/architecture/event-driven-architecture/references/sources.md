# Sources for the event-driven-architecture skill

Last verified 2026-11-27. All pages re-fetched with WebFetch on that date; summaries are in our own words.

| # | Source | Status | What the skill takes from it |
|---|---|---|---|
| 1 | Martin Fowler, "What do you mean by 'Event-Driven'?" (2017-02-07), https://martinfowler.com/articles/201701-event-driven.html | Read, 200 OK | Four distinct patterns (Event Notification, Event-Carried State Transfer, Event Sourcing, CQRS); passive-aggressive command; ECST trade-offs (resilience and latency against receiver-managed state); event sourcing misconceptions (not necessarily async, snapshots and change lists are two views, git as analogy); CQRS not strictly about events and often misused. |
| 2 | Microsoft Azure Architecture Center, "Event-driven architecture style", https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven | Read, 200 OK; page date 2026-03-06, live copy updated 2026-11-17 | Producer, channel, consumer; pub/sub vs event streaming vs competing consumers; consumer variations; payload styles; broker vs mediator topology; challenge catalog; when to use or avoid. |
| 3 | Marco Tulio Valente, *Engenharia de Software Moderna*, ch. 7, sections 7.5 and 7.6, https://engsoftmoderna.info/cap7.html | Read, 200 OK (Portuguese) | Queue (1:1, pull) vs pub/sub (1:N, notified); space and time decoupling; telecom and airline examples. |

## Reading limits

- The PT-PT copy of source 2 was not re-read. Pseudo-code blocks in references are ours, not from the sources.

## Claims not adopted

- Product names for pub/sub (SNS/SQS, RabbitMQ) and the Kafka-as-streaming mapping: not in sources 1 to 3 (the Azure page only names Event Grid, Event Hubs and the Kafka endpoint of Event Hubs). Removed from the skill body.
- "Snapshots are a replay-cost optimization": not stated by Fowler; replaced by his wording.
- Envelope field list (aggregate version, causation id, schema version): our convention, marked as such in the skill; only correlation ID and a versioning strategy are in the Azure page.
- "Choreography becomes an un-debuggable pinball machine" and "callback storm of 20 subscribers": our illustrations, no source; kept only as qualitative warnings.

## Nuances

- Thin vs fat events (Fowler) and keys-only vs full payload (Azure) are the same tension: neither is universally right; choose per consumer and boundary.

---

## Merged from `event-sourcing-pattern` (2026-12-03)

# Sources — Event Sourcing Pattern

Every URL below was re-fetched on 2026-11-27 (rebuild pass; first authoring pass was 2026-11-22).

| Source | Retrieved status | What it contributed |
|---|---|---|
| Martin Fowler, "Event Sourcing", https://martinfowler.com/eaaDev/EventSourcing.html | 200, dated 2005-12-12, draft material | Definition, complete rebuild, temporal query, event replay and reversal, external updates and queries, code changes, snapshots |
| Microsoft Azure Architecture Center, "Event Sourcing pattern", https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing | 200, page date 2026-03-27 | Complexity warning, rehydration, optimistic concurrency, intent-focused events, versioning strategies, idempotency, snapshots, GDPR options, use/avoid lists, a broker is not an event store |
| Chris Richardson, "Pattern: Event sourcing", https://microservices.io/patterns/data/event-sourcing.html | 200 | Event sourcing as atomic state-plus-event persistence, event store as broker, benefits and drawbacks, snapshot as load optimization. The current page does NOT cover idempotent consumers, GDPR or schema evolution (confirmed with curl) |
| Oskar Dudycz, EventSourcing.NetCore, https://github.com/oskardudycz/EventSourcing.NetCore | 200, CC-BY-SA-4.0, about 100k of 111k characters read | Index of practitioner material: short streams, `Evolve`, versioning topics, GDPR videos, anti-patterns. Ideas restated in own words; no text copied |

## Reading limits
- The Dudycz README is an index of links; linked articles and videos were not opened.
- No scripts or data files in this skill.

## Claims not adopted as fact
- A numeric snapshot threshold ("hundreds or thousands of events"): no source gives one; Azure says "every N events".
- "Version every event from day one": own advice; Azure lists strategies only.
- A `UNIQUE (stream_id, version)` constraint as the only way to enforce append concurrency: an implementation choice; Azure requires only that the store rejects a stale append.
- `decide`/`evolve` as official terms: Dudycz uses `Evolve`; "decide" is a common convention, not in the sources.
- Richardson as the source for idempotent consumers or GDPR: Azure is the source.

---

## Merged from `cqrs-pattern` (2026-12-03)

# Sources — CQRS Pattern

Every URL below was re-fetched with WebFetch on 2026-11-27 (rebuild pass; the first authoring pass was 2026-11-22).

| Source | Retrieved status | What it contributed |
|---|---|---|
| Martin Fowler, "Command Query Separation", https://martinfowler.com/bliki/CommandQuerySeparation.html | 200, dated 2005-12-05 | Meyer's query/command split, preference for the word "modifier", `pop` and iterator `next` as exceptions, C++ `const` as the only marking he knows |
| Martin Fowler, "CQRS", https://martinfowler.com/bliki/CQRS.html | 200, dated 2011-07-14 | Greg Young origin, "very cautious" warning, Bounded Context scope, ReportingDatabase alternative, the shapes of separation, companions; no statistics |
| Microsoft Azure Architecture Center, "CQRS pattern", https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs | 200, page date 2025-02-20 | Problems of one CRUD model, task-based commands, single store versus separate stores, outbox and idempotent consumer pointer, benefits, problems, use/avoid lists, Event Sourcing combination, C# example |

## Reading limits
- The PT-PT Azure page is the same article and was not re-read.
- Fowler's pages are short and were read in full; the Azure page was read in full.
- No scripts or data files in this skill.

## Claims not adopted as fact
- "Most CQRS projects had serious difficulties" as a numeric or proven rate: Fowler gives only a qualitative impression.
- "Zero projection lag" for single-store CQRS: no source states it; kept only as an inference (same committed data).
- Returning only an acknowledgment or ID from a command: common practice, not stated by any source here.
- A fixed read-to-write ratio (such as 100:1) as a threshold: no source gives one.
- The four-rung ladder and "start with one store" are this skill's synthesis, not source rules.

---

## Merged from `saga-transactional-outbox-pattern` (2026-12-03)

# Sources — Saga and Transactional Outbox Patterns

Every URL below was re-fetched on 2026-11-27 (rebuild pass; first authoring pass was 2026-11-22).

| Source | Retrieved status | What it contributed |
|---|---|---|
| Chris Richardson, "Pattern: Saga", https://microservices.io/patterns/data/saga.html | 200 | Problem (2PC not an option), choreography versus orchestration, compensating transactions, lack of isolation, outbox or event sourcing for atomic update plus messaging, client outcome. It does NOT name anomalies, countermeasures or compensable/pivot/retriable (confirmed with curl) |
| Microsoft Azure Architecture Center, "Saga distributed transactions pattern", https://learn.microsoft.com/en-us/azure/architecture/patterns/saga | 200, page date 2025-02-25 | Compensable, pivot and retryable steps, choreography and orchestration trade-offs, anomalies (lost update, dirty read, fuzzy read), six countermeasures, idempotence, compensations may fail, use/avoid lists |
| Chris Richardson, "Pattern: Transactional outbox", https://microservices.io/patterns/data/transactional-outbox.html | 200 | Dual-write problem, outbox table or NoSQL attribute, message relay, ordered sending, polling publisher and log tailing named, at-least-once and idempotent consumers |
| Microsoft Azure Architecture Center, "Implement the Transactional Outbox pattern by using Azure Cosmos DB", https://learn.microsoft.com/en-us/azure/architecture/databases/guide/transactional-out-box-cosmos | 200, page date 2026-02-23 | Transactional batch in one logical partition, change feed relay, Service Bus dedup and sessions, restart on error, TTL cleanup (about 10 days), sample not production-ready, NServiceBus and MassTransit outbox |

## Reading limits
- The relay pros/cons table, the orchestrator skeleton and the SQL sketch are this skill's own illustration, not source text.
- The Richardson pages were read through a summarizer plus a keyword check with curl; step counts of his Create Order example were not verified.
- No scripts or data files in this skill.

## Claims not adopted as fact
- Richardson as the source of the anomaly list, countermeasures and compensable/pivot/retriable classes: they are Azure (and his book, not read).
- "ACD" as a term: not on either page; replaced by "ACID minus Isolation".
- "Choreography for 2-3 steps, orchestration for 4+": number cut-offs are a rule of thumb; sources say few versus complex.
- Debezium and WAL tailing as examples of log tailing: not on the pages read.
- The out-of-order compensate tombstone: own design, not in the sources.
