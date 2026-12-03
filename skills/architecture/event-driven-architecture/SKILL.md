---
name: event-driven-architecture
description: "Design and review event-driven systems by naming the exact pattern and pairing it with reliable delivery: Event Notification, Event-Carried State Transfer (ECST), pub/sub vs event streaming vs queues, broker vs mediator topology, schema evolution, Event Sourcing (append-only event store, decide/apply, snapshots, upcasters), CQRS (separate write and read models, single-store before dual-store), and Saga plus Transactional Outbox (compensating transactions, pivot step, idempotent inbox). Not for single-queue job workers and schedulers (use background-worker-job-scheduler) or single-database write locks (use write-integrity-fix). Use when designing, reviewing, or debugging event brokers, event sourcing, CQRS read/write splits, distributed sagas, or transactional outbox messaging."
---

# Event-Driven Architecture (EDA, Event Sourcing, CQRS & Sagas)

One idea: producers announce facts through event channels without knowing who listens, but "event-driven" covers distinct patterns (Fowler) — **name which one you are building before designing anything**, and adopt Event Sourcing, CQRS, or Sagas only where each independently earns its keep. Sources and what was not adopted: [references/sources.md](references/sources.md).

## Modes / Use cases

| Mode / Situation | Go to | Read when |
|---|---|---|
| **Core EDA (default)** — Event Notification, ECST, pub/sub vs streaming vs queues, broker vs mediator, schema evolution | Core procedure below | Designing event channels, payloads, topologies, or untangling passive-aggressive commands |
| **Event Sourcing** — append-only event log as system of record, `decide`/`apply`, optimistic concurrency, snapshots, upcasters | [references/mode-event-sourcing-pattern.md](references/mode-event-sourcing-pattern.md) | Storing immutable state transitions for audit/replay, designing streams, or handling schema evolution and PII |
| **CQRS** — separate Command (Write) and Query (Read) models per Bounded Context, Single-Store vs Dual-Store | [references/mode-cqrs-pattern.md](references/mode-cqrs-pattern.md) | Splitting read/write models for read/write skew, bypassing aggregates on queries, or managing eventual consistency |
| **Saga & Transactional Outbox** — distributed local transactions, pivot step, compensations, Outbox + Idempotent Inbox | [references/mode-saga-transactional-outbox-pattern.md](references/mode-saga-transactional-outbox-pattern.md) | Coordinating multi-service writes without 2PC, eliminating DB+broker dual-write bugs, or mitigating lack of isolation |

## Mode synthesis (specialized patterns)

- **Event Sourcing:** Makes an immutable, append-only event stream the system of record with pure `apply` reconstitution and optimistic concurrency; pair with CQRS projections for queries and confine to contexts needing audit or replay — see [references/mode-event-sourcing-pattern.md](references/mode-event-sourcing-pattern.md).
- **CQRS:** Separates task-based Write Aggregates from direct Read Projections inside a single Bounded Context; start with Single-Store CQRS over one DB before paying for Dual-Store eventual consistency, and never require Event Sourcing by default — see [references/mode-cqrs-pattern.md](references/mode-cqrs-pattern.md).
- **Saga & Transactional Outbox:** Replaces 2PC with local ACID steps ordered around a Pivot Transaction (compensable -> pivot -> retryable) and pairs an atomic Outbox table with an Idempotent Inbox to kill dual-write bugs — see [references/mode-saga-transactional-outbox-pattern.md](references/mode-saga-transactional-outbox-pattern.md).

## 1. Vocabulary

| Term | Meaning | Owner of details |
|---|---|---|
| Producer / channel / consumer | producer does not know consumers; consumers are decoupled from each other | core procedure below |
| Event Notification | thin event, sender expects no meaningful reply; flow becomes hard to see | core procedure below |
| Event-Carried State Transfer (ECST) | event carries data so receivers keep their own copy and stop calling the source | core procedure below |
| Event Sourcing | the append-only event log is the primary system of record | [mode-event-sourcing-pattern.md](references/mode-event-sourcing-pattern.md) |
| CQRS | separate read and write models per Bounded Context; independent of events | [mode-cqrs-pattern.md](references/mode-cqrs-pattern.md) |
| Saga & Transactional Outbox | local ACID steps with compensations plus atomic DB+event outbox handoff | [mode-saga-transactional-outbox-pattern.md](references/mode-saga-transactional-outbox-pattern.md) |
| Passive-aggressive command | sender needs a specific receiver to act, but disguises it as an "event" | core procedure below |

## 2. Core rules

1. **Name the pattern first.** If the request says "event-driven", state which pattern(s) apply; choose each independently, since adopting one does not imply the others.
2. **An event is a past-tense fact; a command is a request to an owner.** If removing one subscriber silently breaks the sender's outcome, it is a command: send a command message, call directly, or orchestrate via a Saga ([mode-saga-transactional-outbox-pattern.md](references/mode-saga-transactional-outbox-pattern.md)).
3. **Pick the channel by who must receive.** Work handled once by one worker is a queue (Competing Consumers; see `background-worker-job-scheduler`). Every interested party gets a copy is pub/sub (no history for late joiners). Ordered, durable history and replay is event streaming (consumers track offsets; order holds per partition). See [queues vs pub/sub](references/queues-vs-publish-subscribe.md).
4. **Pick the payload per consumer.** Full attributes (ECST) spare callbacks but grow messages, create copies of state, and complicate versioning. Keys only keep one source of truth and small contracts but cause source lookups. Mixing per consumer is valid when you control them.
5. **Pick the topology by flow.** Broker (broadcast) fits simple flows, but nobody owns a multistep transaction. Mediator holds state, errors, and restarts and dispatches commands, at the cost of coupling and a potential bottleneck.
6. **Plan the failure path with the happy path.** Persist in-transit events and acknowledge after handoff; tolerate duplicates, reordering, and stale reads; attach a correlation ID from day one; version schemas early so consumers tolerate unknown fields; park unrecoverable events visibly. Use Transactional Outbox + Idempotent Inbox ([mode-saga-transactional-outbox-pattern.md](references/mode-saga-transactional-outbox-pattern.md)), `write-integrity-fix`, and `background-worker-job-scheduler` (poison messages).
7. **Keep sensitive data out of events.** Events are visible to many components (assume breach).

## 3. Building order

1. List each fact, its producer, and whether consumers need a notification, carried state, or an explicit command.
2. Choose channel type, payload style, and topology (rules 3 to 5).
3. Define the envelope: `id`, `type`, `schemaVersion`, `occurredAt`, `entityId` plus version/sequence if order matters, `correlationId`, and `causationId`.
4. Wire reliable publishing (Outbox) and idempotent consuming (Inbox); specify retry, error handler, and dead-letter path.
5. Document multi-hop flows in a sequence diagram; the code will not show them.

## 4. Testing strategy

| Target | Test |
|---|---|
| Producer emits the right event | integration test on the emitted event / outbox row |
| Schema compatibility | contract test per consumer |
| Consumer | duplicate delivery, out-of-order, and malformed payloads against a real test store |
| Choreographed flow | scenario test following one correlation ID end to end |

## 5. When it earns its keep

- **Worth it:** Several subsystems react to the same event, near-real-time reaction, time-window patterns, high-volume ingestion (IoT), or independent scaling of producers and consumers.
- **Not worth it:** Plain request-response where synchronous calls meet latency needs, strong consistency across services, or a team without experience operating asynchronous distributed systems.
- A producer that must wait for an answer can use request/reply queues, but ask first whether a direct synchronous call is simpler.

## 6. Mistakes to catch

- **Passive-aggressive command** (Fowler): imperative event names (`SendInvoice`) or flows that only work if a named subscriber acts.
- **Callback storm:** A thin notification makes every subscriber query the source at once; consider ECST or fewer subscribers.
- **Hidden flow:** A notification chain with no diagram or correlation ID.
- **Dual-writing DB and broker directly:** Publishing outside a Transactional Outbox, causing lost or phantom events.
- **Breaking schemas in place** without a versioning/upcasting strategy.
- **Bundling Event Sourcing and CQRS** into "event-driven" without separate justification for each.

## Quick Decision Checklist

- [ ] Did I name the exact pattern (Notification, ECST, Event Sourcing, CQRS, Saga) and justify each separately?
- [ ] Is each message a past-tense fact, or an explicit command routed to its owner?
- [ ] Are queue, pub/sub, or streaming chosen by who must receive and whether replay is needed?
- [ ] Are payload style (thin vs fat) and topology (broker vs mediator) chosen deliberately?
- [ ] Are Outbox publishing, idempotent Inbox consuming, retry, DLQ, and compensation specified?
- [ ] Are correlation ID and schema version in the contract from day one?
- [ ] Is EDA justified over a synchronous call?

## Deep references

- [Mode: Event Sourcing Pattern](references/mode-event-sourcing-pattern.md) — read when using an append-only event store as the system of record, designing `decide`/`apply`, optimistic concurrency, snapshots, upcasters, or crypto-shredding.
- [Mode: CQRS Pattern](references/mode-cqrs-pattern.md) — read when splitting Command and Query models per Bounded Context, choosing Single-Store vs Dual-Store CQRS, or handling eventual consistency in read views.
- [Mode: Saga & Transactional Outbox](references/mode-saga-transactional-outbox-pattern.md) — read when coordinating distributed transactions with compensations and pivot steps, or eliminating DB+broker dual-write bugs.
- [Fowler four event patterns](references/fowler-four-event-patterns.md) — read before naming or choosing an event-driven pattern.
- [Azure EDA topologies and challenges](references/azure-eda-topologies-and-challenges.md) — read when choosing channel, payload, topology, and error handling.
- [Queues vs publish/subscribe](references/queues-vs-publish-subscribe.md) — read when choosing between a queue and a topic.
- [Trigger evals](references/trigger-evals.md) — read when tuning the description.
- [Sources](references/sources.md) — read for verification status and claims not adopted.
- [references/azure-considerations-versioning-gdpr-and-fit.md](references/azure-considerations-versioning-gdpr-and-fit.md) — read when you need Operational Considerations: Versioning, Concurrency, GDPR and Fit.
- [references/azure-cqrs-stores-and-event-sourcing.md](references/azure-cqrs-stores-and-event-sourcing.md) — read when you need Azure CQRS Pattern: Models, Stores and Event Sourcing.
- [references/choreography-vs-orchestration-decision.md](references/choreography-vs-orchestration-decision.md) — read when you need Choreography vs Orchestration: Decision Guide.
- [references/cqs-to-cqrs-fowler-cautions.md](references/cqs-to-cqrs-fowler-cautions.md) — read when you need From CQS to CQRS: Fowler's Cautions.
- [references/outbox-relay-and-cosmos-implementation.md](references/outbox-relay-and-cosmos-implementation.md) — read when you need Transactional Outbox: Relay Mechanics and the Cosmos DB Implementation.
- [references/replay-external-effects-and-code-changes.md](references/replay-external-effects-and-code-changes.md) — read when you need Replay Semantics: External Effects, Reversal and Code Changes.
- [references/saga-anomalies-and-countermeasures.md](references/saga-anomalies-and-countermeasures.md) — read when you need Saga Transaction Classes, Isolation Anomalies and Countermeasures.
- [references/streams-aggregation-and-practitioner-guide.md](references/streams-aggregation-and-practitioner-guide.md) — read when you need Streams, State Aggregation and Practitioner Guide (Dudycz).
