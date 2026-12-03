---
name: background-worker-job-scheduler
description: "Design and review background workers, job schedulers, and local state-machine or workflow lifecycles: async off-request execution, queue and schedule triggers, competing consumers, idempotent jobs, poison messages and DLQs, graceful shutdown and checkpointing, single-instance scheduling, leader election with leases and fencing, plus explicit state machines and statecharts (transition tables, State pattern, guards, actions, delayed transitions). Not for rate-limit quotas (use `api-design`), cache reuse (use `caching-strategies`), retry/backoff policy (use `twelve-factor-cloud-native`), cross-service sagas or outbox (use `event-driven-architecture`) or type-level sum types (use `defensive-domain-modeling`). Use when adding async, batch or cron jobs, scaling queue consumers, preventing duplicate runs, choosing leader election, or replacing scattered status flags with a state machine or workflow."
---

# Background Worker, Job Scheduler & State Machine / Workflow Engine

One idea: **background work is at-least-once, possibly overlapping, restartable execution of detached tasks — design for duplicates, restarts, overlap, and explicit state transitions first; throughput comes second.** Sources and claims: [references/sources.md](references/sources.md).

## Modes / Use cases

| Mode | Focus | Where to go |
|---|---|---|
| **Background worker & job scheduler** (core) | Off-request jobs, queue/schedule triggers, competing consumers, idempotency, DLQs, checkpointing, hosting, single-instance guards, leader election | Follow sections 1–8 below |
| **State machine & workflow engine** | Explicit states, events, guarded transitions, entry/exit actions, transition tables vs State pattern vs statecharts/workflow engines, delayed transitions | Read [State machine & workflow engine](references/mode-state-machine-workflow-engine.md) when replacing scattered status flags/booleans or modeling multi-step entity lifecycles and durable workflows |

Boundaries: data reuse and staleness belong to `caching-strategies`; admission control, quotas and load shedding belong to `api-design` (use it to keep workers from overwhelming throttled downstreams). Retries, backoff, circuit breakers, and process disposability: `twelve-factor-cloud-native`. Duplicate-effect prevention and concurrent row writers in depth: `write-integrity-fix`. Cross-service sagas, outbox, compensations, and broker/event design: `event-driven-architecture`. Type-level sum types: `defensive-domain-modeling`. Multi-stage filter pipelines: `architecture-decision-trees-tradeoffs`.

## 1. Should It Be a Background Job?

Yes when the task can finish without the user waiting and without UI interaction: thumbnails, emails, order workflows, report generation, imports, cleanup, syncs, sensitive processing moved to an isolated location. No when the caller must have the result to continue; then keep it synchronous, or use async request-reply (return an operation URL, poll) so the *user-facing contract* stays honest.

## 2. Choose the Trigger

| Trigger | Use for | Hazard | Guard |
|---|---|---|---|
| Queue message (event-driven) | Work created by user action or another job | Duplicates, reordering, poison | Idempotent handler, DLQ, max deliveries |
| Storage change / HTTP call | Integration points | Missed events | Reconciliation job |
| Timer / cron (schedule-driven) | Batch, cleanup, reports, consistency checks | Scaled-out host runs N copies; overlap if run longer than period; skipped run raises no error | Single-run guard (section 6), idempotency, missed-schedule alert |
| One-shot delayed timer | Reminders, expiry | Lost on restart if in-memory | Persist the due time |

Bursty producers: put a queue in front (load leveling) and let workers drain at a controlled rate. Mixed importance: separate queues per priority tier.

## 3. Idempotent by Construction

Queues are at-least-once, schedulers overlap, restarts replay half-done work. Same input, same outcome, however many times.

- Give every job a stable **idempotency key** (message id or business key) and record it **in the same transaction** as the effect.
- Prefer upserts, conditional updates, set-style operations over increments and blind inserts.
- External side effects (emails, charges): pass the key downstream or log intent first, then act.
- Never rely on "exactly once" from the broker.

## 4. Competing Consumers & Worker Lifecycle

Run N identical consumers on one queue; each message goes to one consumer:

1. Peek-lock/visibility timeout longer than p99 processing, or renew the lock.
2. Complete only after the effect is durable; abandon on transient failure.
3. **Max delivery count then dead-letter queue**; classify permanent failures (bad payload) and dead-letter immediately; alert on DLQ depth and age.
4. Do not assume order. If order matters, carry a sequence number or use broker sessions/partition keys; prefer order-independent design.
5. Scale on **queue depth** (and age), with a hard maximum sized to downstream capacity; scale to zero if idle is common.
6. Return results by correlation id: status endpoint, reply queue, event, or webhook.

Lifecycle rules for any worker:
- **Graceful shutdown:** on SIGTERM stop taking work, finish or checkpoint the current item, exit; set grace period above a typical item.
- **Checkpoint** long or multi-step jobs (or model them with an explicit state machine: [mode-state-machine-workflow-engine.md](references/mode-state-machine-workflow-engine.md)) so restarts resume cleanly.
- **Separate transient vs permanent failures**; retry only the former (`twelve-factor-cloud-native`).
- **Least privilege** identity per job type; keep secrets and PII out of payloads, pass reference ids.
- **Observe completion, not start:** job type, correlation id, duration, enqueue-to-completion latency, DLQ depth, missed-schedule alert.

Details: [references/competing-consumers-and-poison-messages.md](references/competing-consumers-and-poison-messages.md).

## 5. Hosting Decision

| Need | Lean toward |
|---|---|
| Event/timer, spiky, scale to zero | Serverless functions (durable orchestration for long, stateful flows) |
| Run-to-completion batch or cron in containers | Container jobs / Kubernetes CronJob+Job |
| Continuous queue consumer | Long-running service/deployment with queue-depth autoscaling |
| Heavy parallel compute | Managed batch/HPC pool |
| OS-level control or special runtime | VM (you own monitoring and restart) |
| Tiny add-on to an existing web app | Colocated web-app job only if lifecycle is truly shared; not for new workloads |

Separate worker deployables from the web tier when availability, security boundary, release cadence or scaling signal differ. Details: [references/background-job-design-and-hosting.md](references/background-job-design-and-hosting.md).

## 6. Single-Instance Work: Escalation Ladder

When something must not run concurrently, take the first rung that works:

1. **Make it idempotent and safe to run on every instance.** Cheapest, most robust.
2. **Platform single-run guard:** timer-trigger distributed lock, Kubernetes `concurrencyPolicy: Forbid`, job concurrency settings, single-instance flag.
3. **Lock around the critical section** (database advisory lock, optimistic/pessimistic lock) with expiry.
4. **Leader election** only when one *active coordinator* must direct others and a standby must be able to take over — use established leases (ZooKeeper/etcd, Kubernetes Lease), cancel work on lease loss, and add resource-side fencing.

Details: [references/leader-election-and-singleton-scheduling.md](references/leader-election-and-singleton-scheduling.md).

## 7. Scheduling & Local State Machines

- Store schedules and last-run state durably; record start, end and outcome; alert on missed runs; handle overlap explicitly (skip, queue, or kill) and backfill deliberately; use UTC internally and jitter periodic fleet jobs.
- When an entity or long-running job accumulates scattered `status` checks or conflicting boolean flags, replace them with an explicit **state machine** (transition table, State pattern, or statechart/workflow engine) with guarded transitions and entry/exit actions ([mode-state-machine-workflow-engine.md](references/mode-state-machine-workflow-engine.md)).

## 8. Gotchas & Review Smells

| Smell | Fix |
|---|---|
| Handler not idempotent behind a queue | Idempotency key plus transactional marker |
| `cron` in every web instance | Platform guard or dedicated scheduler |
| Infinite redelivery of one message | Max delivery, DLQ, classify errors |
| Worker autoscale ignores DB/API limits | Cap concurrency, gate with `api-design` |
| Only start is logged | Log completion and failure; alert on silence |
| Leader keeps working after lease loss | Cancel on loss; fencing tokens |
| Secrets or PII in message body, or in-memory queue | Reference id + protected store; durable broker |
| Long job with no checkpoints or tangled status booleans | Persist progress/checkpoints or model with a state machine |

## Quick Decision Checklist

- [ ] Can the work complete without the caller waiting, or is there an async status/event contract?
- [ ] Trigger chosen (queue, event, timer) and overlap/duplicate policy stated?
- [ ] Handler idempotent, with key stored transactionally with the effect?
- [ ] Max deliveries, dead-letter queue and DLQ alert configured; transient vs permanent failures separated?
- [ ] Lock/visibility timeout exceeds p99 duration or is renewed; graceful shutdown and checkpointing implemented?
- [ ] Scaling on queue depth with a downstream-safe maximum?
- [ ] Single-run need solved at the lowest ladder rung; leader election fenced if used?
- [ ] Multi-step lifecycles modeled with an explicit state machine rather than tangled status flags?
- [ ] Completion/latency/missed-schedule observability, least-privilege identity, and no secrets in payloads?

## Deep references

- [State machine & workflow engine](references/mode-state-machine-workflow-engine.md) — read when replacing scattered status flags/booleans or modeling guarded lifecycles, statecharts, or durable workflows.
- [Background job design, triggers and hosting](references/background-job-design-and-hosting.md) — read when choosing triggers, hosts, partitioning, or reliability/observability rules.
- [Competing consumers and poison messages](references/competing-consumers-and-poison-messages.md) — read when scaling queue consumers or handling failures and ordering.
- [Leader election and single-instance scheduling](references/leader-election-and-singleton-scheduling.md) — read when work must run exactly once at a time or one coordinator is required.
- [Sources](references/sources.md) — read for retrieval status and what each source contributed.
- [references/fsm-and-statechart-concepts.md](references/fsm-and-statechart-concepts.md) — read when you need FSM and Statechart Concepts.
- [references/state-pattern-implementation.md](references/state-pattern-implementation.md) — read when you need State Pattern Implementation.
- [references/stately-xstate-modeling.md](references/stately-xstate-modeling.md) — read when you need Stately and XState Modeling.
