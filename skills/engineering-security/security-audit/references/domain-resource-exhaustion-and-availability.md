# Domain: resource exhaustion and availability

Last verified 2026-12-02. Condensed from the MIT-licensed Cloudflare security-audit skill (RESOURCE-EXHAUSTION-AND-AVAILABILITY.md); attribution in [sources.md](sources.md). Companion to [attack-classes-catalog.md](attack-classes-catalog.md); the candidate gate and verdict states are in [full-audit-protocol.md](full-audit-protocol.md).

#### When to read this file

Untrusted requests, messages, files, tenant state or agent work can consume CPU, memory, disk, connections, worker slots, paid APIs or queue capacity, or can deadlock or crash a shared service. This domain separates a source-reviewable availability vulnerability from a general performance issue. Never validate by stressing a shared or live service. Use [domain-memory-safety-and-binary.md](domain-memory-safety-and-binary.md) for memory-integrity defects and [domain-protocols-rpc-and-messaging.md](domain-protocols-rpc-and-messaging.md) for broker delivery logic; a reachable fatal error belongs here for its shared impact even when the parser is covered elsewhere.

## Core discipline (put in every agent prompt for this domain)

- Require an input-to-cost path, a missing effective bound and impact on another user, a shared service, a safety function or operator-owned spend. Self-limiting work in the requester's own process is not a service vulnerability.
- A missing rate limit is not enough. Check body, message and file caps, concurrency, queues, deadlines, database constraints, upstream gateways and per-tenant quotas before calling a path unbounded.
- No stress, saturation or production tests. Use asymptotic analysis, small boundary fixtures, mocked paid calls, strict local resource limits and deterministic cancellation tests.
- State attacker cost, service work, persistence, scope and recovery: one bounded input with superlinear or persistent shared effect differs materially from sustained volume.
- `confirmed` for source-visible bounds failures demonstrated safely; `needs_validation` when upstream caps, deployed topology, autoscaling, paid quota or recovery behavior is outside the repository.

## Computational amplification classes

**Superlinear parsing, matching, or evaluation**
Small accepted input drives catastrophic regex backtracking, nested parsing, recursive validation, symbolic evaluation, graph traversal, template expansion or adversarial sort or hash behavior. Derive the accepted depth or cardinality and the complexity, then demonstrate a bounded growth curve locally.

**Decompression and representation amplification**
Compressed, sparse, nested, aliased or encoded input expands far beyond the checked transfer or file size. Verify limits after every expansion and across parser stages: archives, images, fonts, structured documents, protocol compression tables.

**Database and downstream query amplification**
A small request causes broad scans, pathological joins, fan-out, unbounded sort or aggregation, or many downstream calls because query depth, filter cardinality, pagination or expansion fields are unbounded. Confirm authorization does not intentionally permit the same resource scope.

## Resource accumulation classes

**Unbounded buffering and cardinality**
Bodies, out-of-order streams, uploads, sessions, unique cache keys, metric labels, log fields, subscriptions or pending jobs accumulate without per-item and aggregate limits. Find cleanup and expiry on disconnect, timeout, cancel and partial parse.

**File descriptor, handle, and temporary-resource leaks**
Malformed or canceled work misses cleanup and retains sockets, files, cursors, timers, subprocesses, temp files or object references. Confirm the leak repeats across bounded local iterations and hits a shared pool.

**Detached work after cancellation**
A client timeout, disconnect, canceled job or failed authorization returns control but leaves database, model, network or worker work running. Trace cancellation and deadline propagation through every layer.

## Quota and scheduling classes

**Pre-authentication work imbalance**
Expensive parsing, key lookup, cryptography, decompression or external requests run before authentication and before the earliest size or rate gate. Compare the requester's minimal effort with the shared service cost and check upstream limits.

**Quota-accounting scope and reset gaps**
Accounting keyed on an attacker-influenceable IP, route, tenant, key prefix, task id or other dimension lets one principal's work escape its budget or consume another's allocation. Review integer overflow, distributed races, retries, reconnects and account switching.

**Worker, pool, and priority starvation**
Low-priority or attacker-controlled jobs hold shared locks, workers, database pools, event-loop turns or scheduler priority that unrelated users need. Require a path that bypasses queue or concurrency fairness or retains a slot beyond its deadline.

## Failure and recovery classes

**Reachable fatal error or deadlock**
Untrusted input reaches `panic`, abort, a fatal assertion, an unhandled exception, process exit, a lock cycle or an infinite loop in a shared process. Confirm supervisor scope and whether one worker or the whole service goes down; a restarted isolated worker reduces impact but does not erase the defect.

**Retry storm and fail-open amplification**
Timeouts, dependency errors, partially processed messages or health-check failures trigger synchronized or unbounded retries with no jitter, ceiling, circuit breaking or deduplication. Verify one bounded failure source can create persistent aggregate work.

**Poison-record and head-of-line blocking**
One malformed record or message repeatedly fails at the front of a shared queue, partition, startup scan, migration or recovery loop. Review skip or quarantine policy and offsets, and whether other tenants share the blocked unit.

**Unsafe recovery and capacity rollback**
A restart, restore, fallback or cleanup path rebuilds unbounded state, ignores current quotas or restores the input that immediately repeats the failure. Recovery correctness is part of availability.

## Universal moves

- Build an input-to-resource table: earliest accepted size or cardinality, work before auth, downstream fan-out, persistence, shared pool, limit and cleanup owner, recovery.
- Compare aggregate limits with per-object limits: ten thousand valid one-byte items may evade a per-message cap while exhausting tenant-wide or process-wide state.
- Validate only in an isolated fixture with strict CPU, memory and time limits and small growth points; mock external and paid calls and stop once the missing bound or cancellation is observable.

## Validation rules (before reporting any finding here)

1. Name the untrusted input, requester work, service amplification or retained resource, shared blast radius and recovery. Missing limits with no concrete shared impact are hardening.
2. Confirm no source-visible upstream, parser, queue, tenant or framework bound prevents the path; unknown deployed controls mean `needs_validation`.
3. Superlinear behavior: establish the accepted complexity and bounded local growth. Leaks: show repeatable retention after cleanup should have run. Fatal paths: identify process and supervisor isolation.
4. Prioritize by low requester work, unauthenticated reachability, cross-tenant scope, persistence and poor recovery; never validate with real availability impact.
5. `confirmed` only with safe local proof and a meaningful shared effect; `needs_validation` with the exact upstream limit, topology, quota or recovery observation an owner must check.
