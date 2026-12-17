# Write-Integrity Fix & Ops Safety (Consolidated from `a13b0d2`)

## 1. Write-Integrity Fix Ladder (`principle-make-operations-idempotent`)

Make the **database**, not application memory, enforce that writes happen completely, once, and only if allowed:

1. **Inventory** candidate paths (`file:line`), **state the invariant** in one sentence, and **write a failing-first test** against a real non-production DB before editing.
2. **Block A — Atomicity (one request failing midway):** Wrap multi-table writes and deciding reads in a single short DB transaction (`BEGIN ... COMMIT`, roll back on any error; keep row locks off network/slow I/O).
3. **Block B — Concurrency / Races (simultaneous requests competing for a limited resource):** Escalate in order: (a) `UNIQUE` constraint, (b) atomic conditional `UPDATE ... WHERE stock >= qty`, (c) explicit row lock (`SELECT ... FOR UPDATE`). Reject in-memory or expiring cache locks.
4. **Block C — Idempotency (retries, double-clicks, duplicate webhooks):** Verify webhook signatures on the raw request body; record `event_id` in a `processed_events` table with a `UNIQUE` key inside the same transaction as the state write; pass idempotency keys to external payment/API calls.

## 2. Operations Safety (`principle-make-operations-idempotent`)

Before destructive or irreversible operations (production migrations, drops, force pushes, key rotation, bulk deletes):
- Present a concise go/no-go consent card naming exact target, blast radius, rollback path, and verification command.
- Default all scripts to development/read-only unless production is explicitly confirmed via a distinct environment flag.
