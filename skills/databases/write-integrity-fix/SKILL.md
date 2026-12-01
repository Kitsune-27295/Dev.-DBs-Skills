---
name: write-integrity-fix
description: "Fix code whose writes break when something goes wrong or happens twice: half-written rows after a crash midway, negative stock, a coupon used twice or overbooked seats from simultaneous requests, a double charge, duplicate emails or a repeated webhook from a retry or double click. Routes the symptom to a database transaction, a race ladder (unique constraint, atomic conditional UPDATE, row lock) or idempotency (processed-events table, signature on the raw body, idempotency keys), and proves each fix with a failing-first test. Not for consistency across services (use saga-transactional-outbox-pattern) or slow queries and schema review (use database-audit). Use when a multi-write action leaves partial data, concurrent requests break a limit, or a retry repeats an effect."
---

# Write-integrity fix

One idea: **make the database, not the application's hope, enforce that a write happens completely, once, and only if allowed.** Three symptoms, three mechanisms, one fix ladder. Run the shared safety rules of `fundamentals-audit` first; database rules and safety steps are in `database-audit`. Verified facts and claims not adopted: [references/sources.md](references/sources.md).

## Triage: symptom to mechanism

| Symptom | Block | Mechanism |
|---|---|---|
| Half-written rows: order with no items, payment with no access, one table updated and not the other after an error | A | One database transaction around the writes |
| Negative stock, coupon used twice, overbooked seats, balance wrong, two simultaneous requests both win | B | Race ladder: unique constraint, then atomic conditional UPDATE, then row lock |
| Same webhook twice, retry, double click, double charge, duplicate emails, credit added twice | C | Idempotency: processed-events table, signature on raw body, idempotency keys |
| Webhook that writes several rows and may be retried or run concurrently | A + C (+ B) | Stamp the event id and the writes in one transaction; unique key arbitrates the concurrent duplicate |
| Consistency across services or databases | none here | `saga-transactional-outbox-pattern` |

Different identity: A is one request failing midway; B is different requests competing for one limited resource; C is the same request or event repeating. Pick by that question.

## Shared fix ladder (all blocks)

1. **Inventory** every candidate path with `file:line` (multi-write operations; read-decide-write on a limited resource; webhooks and charging endpoints). Done when each hit is listed or the search method is stated. Show list and plan before editing.
2. **State the rule** per hit in one sentence ("the order exists if and only if its items and the stock change exist"; "exactly one of two simultaneous requests wins").
3. **Write the proof test first** (red). It must fail on current code; a red test that stays red is a real bug, never weaken it. Tests run against a real non-production database; shape and rules in `integration-tests`.
4. **Fix in the database**, simplest mechanism that expresses the rule. No Redis, queue, in-memory lock or cache when the database solves it; if it truly cannot, explain why first.
5. **Re-run** the proof and neighbors; show the output. One operation per change; do not change business rules, amounts or prices.
6. New tables, indexes or constraints are migrations a human reviews before they run. Existing duplicates that block a unique constraint: report and propose cleanup, delete nothing yourself.

## Block A: transaction (all or nothing)

- Without an explicit `BEGIN`, PostgreSQL commits each statement alone: separate statements or API calls are separate commits. Check what your client library does.
- Put the writes and the reads that decide the outcome in one transaction (or one function or endpoint), roll back on any error, let the error reach the caller. In PostgreSQL an error leaves the block aborted: only `ROLLBACK` or `COMMIT` work, so catch-and-continue fails; use a savepoint on purpose.
- Keep it short: row locks last until the transaction ends. Never hold one across user input or a slow call.
- Email, payments and webhooks stay outside: commit then call (retry if it fails), or write an outbox row inside and send after (pattern owned by `saga-transactional-outbox-pattern`). A step the database cannot undo is named with its compensation (a refund).
- Proof test: force an error after the first write; assert nothing was written and the caller got the error.

Full procedure: [references/transaction-wrapping-steps.md](references/transaction-wrapping-steps.md).

## Block B: race ladder (read-decide-write)

Try in this order; each rung is cheaper and safer than the next.

1. **Unique constraint**: makes the duplicate impossible. `INSERT ... ON CONFLICT DO NOTHING` returns zero rows for the loser; it needs a unique index or constraint to conflict on.
2. **Atomic conditional UPDATE**, then check affected rows: `UPDATE stock SET qty = qty - 1 WHERE id = ? AND qty > 0`; zero rows means gone. Safe under PostgreSQL Read Committed because the second updater waits and re-evaluates `WHERE`; confirm other engines and isolation levels first.
3. **Row lock** (`SELECT ... FOR UPDATE`) in a short transaction when one statement cannot express the rule. Under Repeatable Read or Serializable a conflict raises a serialization failure and the transaction must be retried.

Signs: duplicate orders, negative quantities, a limit exceeded. A disabled submit button is UX only. Proof test: fire 2 requests at once (`Promise.all`); exactly one has effect and the loser gets a clean "unavailable".

Full procedure: [references/race-fix-ladder-steps.md](references/race-fix-ladder-steps.md).

## Block C: idempotency (same event, many deliveries)

Delivery is at-least-once: persist "handled" where every request and restart can see it (a table, not an in-process flag). The unique key is the guard, as in block B.

- Webhook, in order: verify the signature on the **raw body** (reject timestamps outside tolerance; Stripe default 5 minutes; never 0); insert the provider event id into a **processed-events** table (unique key, received-at for audit); a repeat gets 2xx and stops; do not rely on arrival order, fetch current state from the gateway; answer 2xx fast and queue heavy work only if a queue exists. Two events for one fact: also dedupe on object id plus event type.
- Crash between stamp and work loses the event: do both in one transaction (block A) or keep a status column and retry unfinished rows; queue email after commit.
- Outbound gateway calls: one **idempotency key** per business operation (random UUID), persisted and reused on every retry, across restarts. Stripe rejects a reused key with different parameters, keeps keys at least 24 hours, max 255 characters; after the window, reconcile by reading the object. Other gateways differ: check theirs.
- Own endpoints accept `Idempotency-Key` and return the same response on repeat. The IETF draft (not an RFC) suggests 422 for a reused key with another payload, 409 while the first is running, 400 if a required key is missing.
- Never use personal data (email, tax id) as a key. Proof test: same event twice, and twice concurrently, one effect.

Full procedure: [references/idempotency-inbound-outbound-steps.md](references/idempotency-inbound-outbound-steps.md).

## Merged checklist

- [ ] Symptom triaged to block A, B, C or a combination, and not a cross-service problem?
- [ ] Every candidate path listed with file:line, plus the one-sentence rule per hit, before any edit?
- [ ] Failing test written first (forced error, two simultaneous requests, or duplicate event twice and concurrent) and shown red?
- [ ] A: all writes and deciding reads in one short transaction, error still reaching the caller, external calls outside, irreversible steps named with compensation?
- [ ] B: rungs tried in order, affected-row count checked, no Redis, queue, lock or cache added?
- [ ] C: raw-body signature with tolerance, unique event id stored first, repeat answered 2xx, stamp and effects crash-safe, outbound keys reused on retry, own endpoints accept Idempotency-Key?
- [ ] Migrations reviewed by a human, existing duplicates reported not deleted, no business values or personal-data keys touched?
- [ ] Tests re-run after the fix with output shown?

## Deep references

- [references/transaction-wrapping-steps.md](references/transaction-wrapping-steps.md): read when running block A end to end.
- [references/atomicity-scenarios-and-external-calls.md](references/atomicity-scenarios-and-external-calls.md): read when hunting multi-write operations or deciding where an email or payment call goes.
- [references/race-fix-ladder-steps.md](references/race-fix-ladder-steps.md): read when running block B end to end.
- [references/race-scenarios-and-database-guards.md](references/race-scenarios-and-database-guards.md): read when choosing between unique index, atomic update and row lock.
- [references/locks-vs-database-guards-kleppmann.md](references/locks-vs-database-guards-kleppmann.md): read when someone proposes Redis or another external lock.
- [references/idempotency-inbound-outbound-steps.md](references/idempotency-inbound-outbound-steps.md): read when running block C end to end.
- [references/webhook-retries-and-dedupe-storage.md](references/webhook-retries-and-dedupe-storage.md): read when designing the processed-events table and key rules.
- [references/trigger-evals.md](references/trigger-evals.md): read when tuning the description or checking boundaries with neighbors.
- [references/sources.md](references/sources.md): read for what was verified on 2026-11-27, reading limits and claims not adopted.
