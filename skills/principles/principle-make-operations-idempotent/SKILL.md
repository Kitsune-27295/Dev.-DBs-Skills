---
name: principle-make-operations-idempotent
description: "Apply when designing idempotent commands, database transactions, race-condition ladders (unique constraint, atomic conditional UPDATE, row lock), webhook idempotency, or safe destructive-ops consent cards. Not for read-only 7-area DB audits (`principle-model-the-domain`). Use when multi-write actions leave partial data, concurrent requests race, or retries repeat effects."
---

# Make Operations Idempotent

Design every state-changing operation to converge to the correct state however many times it runs and wherever the previous run stopped.

Derive each step from the state that exists, not from what the previous run meant to do. Read the current state, compare it to the goal, and apply only the difference.

Anything a run leaves behind (a lock, a temporary file, a half-written record, a claimed job) must be recognizable as stale by the next run, by evidence that holds wherever the previous run could have stopped. Write to a temporary path and rename it into place.

The test: what happens if this runs twice? What if the previous run crashed at every possible point? If the answer depends on what was left behind, add a reconciliation step.

For multi-write DB atomicity, concurrency race ladders, webhook idempotency, and destructive ops safety gates, read [references/write-integrity-and-ops-safety.md](references/write-integrity-and-ops-safety.md).
