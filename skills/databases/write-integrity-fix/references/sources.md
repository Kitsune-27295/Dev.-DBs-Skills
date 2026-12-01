# Sources — Write-integrity fix

Merged from three skills; one section per origin, each keeping its table, reading limits and claims not adopted. Every URL was re-fetched during the rebuild (2026-11-27).

## Origin: block A (former transaction skill)
| Source | Retrieved status | What it contributed |
|---|---|---|
| PostgreSQL docs, Transactions tutorial, https://www.postgresql.org/docs/current/tutorial-transactions.html | 200 OK, read (page header: PostgreSQL 19) | All-or-nothing wording, implicit per-statement transactions, aborted state after an error, savepoints |
| PostgreSQL docs, Explicit locking, https://www.postgresql.org/docs/current/explicit-locking.html | 200 OK, read | Row locks last until transaction end and block other writers; long-open transactions discouraged |
| microservices.io, Transactional Outbox, https://microservices.io/patterns/data/transactional-outbox.html | 200 OK, read | Outbox row in the same local transaction; relay publishes at least once |
| Author's handout, https://manodeyvin.com.br/p/banco-de-dados-fundamentos-para-vibe, section "2. Transação" | 200 OK, read | The four-step prompt (find multi-write operations, one-sentence inconsistency, one transaction, forced-error test) and rules (no business-rule changes, plan first, external calls outside) |
| Video "Banco de Dados / Fundamentos para Vibe Coders #EP2", https://www.youtube.com/watch?v=TL4T9ZESamI | 200 OK but text truncated: only the title was readable; channel, date and chapters not confirmed | Nothing newly verified; its scenarios (transfer, ERP sale, backend-as-a-service calls) rest on the 2026-11-24 read of a saved transcript |

### Reading limits

- No scripts or SQL files in this skill; none were run.
- Engine behavior (aborted state, implicit transactions) is verified for PostgreSQL only; MySQL, SQL Server and SQLite were not read.
- Rebuild additions from the PostgreSQL docs: the aborted-state trap and short transactions (2 additions, 0 reversals).

### Claims not adopted as fact

- "ACID's A is atomicity" and the transfer story: general knowledge, not tied to a page beyond the PostgreSQL atomicity wording.
- Backend-as-a-service claim (each API call is its own operation, bundle in a function or endpoint): the video's claim; no provider page read, so the mechanism is left to the provider's documentation.
- "Commit first, then call", "record intent inside the transaction" and "keep decision reads inside": this skill's own practice, not from a source (the outbox shape is described in the microservices.io page).
- The video's chapter times and the saved-transcript details: not re-verified.

## Origin: block B (former race-condition skill)
| Source | Retrieved status | What it contributed |
|---|---|---|
| Martin Kleppmann, "How to do distributed locking", https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html | 200 OK, read | Efficiency vs correctness locks, lease expiry with pauses, fencing tokens, Redlock critique, the 90-second packet delay, recommendations |
| PostgreSQL docs, Transaction isolation, https://www.postgresql.org/docs/current/transaction-iso.html | 200 OK, read | Read Committed: second updater waits and re-evaluates `WHERE`; Repeatable Read and Serializable raise errors (`40001`) needing retry |
| PostgreSQL docs, Explicit locking, https://www.postgresql.org/docs/current/explicit-locking.html | 200 OK, read | `FOR UPDATE` semantics: blocks other writers and lockers until transaction end, plain reads unblocked, deadlock caveat |
| PostgreSQL docs, INSERT, https://www.postgresql.org/docs/current/sql-insert.html | 200 OK, read | `ON CONFLICT` needs a unique index or constraint; `DO UPDATE` atomic outcome statement; the command tag counts rows inserted |
| Author's handout, https://manodeyvin.com.br/p/fundamentos-de-engenharia-de-software, section "1. Race condition" | 200 OK, read | Guard order (unique index, atomic UPDATE with affected-row check, `SELECT ... FOR UPDATE`), signs, UX-only button, no new infrastructure, duplicate-data and migration rules, the simultaneous-request test |
| Video https://www.youtube.com/watch?v=G8SeOH0qerk | 200 OK but text truncated: only the title was readable | Nothing newly verified; the bread-basket story and chapter times rest on the 2026-11-24 read of a saved transcript |

### Reading limits

- No scripts in this skill; none run. SQL examples are illustrative and were not executed.
- Engine behavior is verified for PostgreSQL only; MySQL, SQL Server, SQLite and MongoDB were not read, so the skill tells the agent to confirm them.
- Rebuild changes: Read Committed re-evaluation, `ON CONFLICT` and retry-on-`40001` added from PostgreSQL docs; the "one company" packet-delay wording corrected to the GitHub incident named in the article (4 additions or corrections).

### Claims not adopted as fact

- Video claims: that a negative stock row is a reliable sign of a missing guard, and that caches or queues "will not work" here. Speaker opinion from experience; not measured. The signs list is kept as heuristics.
- The handout says Kleppmann proposes a control number checked by the database. The article only requires the storage service to check tokens; it names ZooKeeper as a token source and a database with reasonable transactional guarantees for correctness locks. The database guards in this skill are the handout's mapping, not the article's.
- The article is about distributed locks; it does not discuss unique constraints or `UPDATE ... WHERE qty > 0`.
- The video transcript does not mention Kleppmann (as of the 2026-11-24 read; not re-checked).

## Origin: block C (former idempotency skill)
| Source | Retrieved status | What it contributed |
|---|---|---|
| Stripe, Receive events in your webhook endpoint, https://docs.stripe.com/webhooks | 200 OK, read | Raw-body signature verification, 5-minute default tolerance (0 disables), retries up to three days in live mode, duplicates and event-id logging, ordering not guaranteed, quick 2xx, async queue advice |
| Stripe, Idempotent requests, https://docs.stripe.com/api/idempotent_requests | 200 OK, read | Key semantics: V4 UUID suggestion, up to 255 characters, saved first response including 500s, parameter mismatch error, 24-hour pruning (API v1), POST only |
| Stripe, Advanced error handling, https://docs.stripe.com/error-low-level | 200 OK, read | Retry only within 24 hours with same key and parameters, reconcile after, 409 for a concurrent same-key request, cart-id-derived keys, persist keys across restarts |
| IETF draft, https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ | 200 OK, read: draft `-09`, active, updated 2026-11-21, expires 2027-05-25, not an RFC | `Idempotency-Key` header as a structured-field string; 422, 409 and 400 behaviors |
| Author's handout, https://manodeyvin.com.br/p/fundamentos-de-engenharia-de-software, section "2. Idempotência" | 200 OK, read | Check order (signature, insert id first, no arrival-order reliance, fast 2xx), outbound keys, `Idempotency-Key` on own endpoints, tests, no personal data as key |
| Video https://www.youtube.com/watch?v=G8SeOH0qerk | 200 OK but text truncated: only the title was readable | Nothing newly verified; the retry story rests on the 2026-11-24 read of a saved transcript, which had a gap near the end of the chapter |

### Reading limits

- No scripts in this skill; none run. The SQL sketch is illustrative and was not executed.
- Gateway facts come from Stripe only; other gateways were not read, so the skill says to check the one in use.
- Rebuild changes: Stripe retry duration, timestamp tolerance, key limits and retention, the in-flight 409 rule, the two-events-for-one-fact dedupe, "do not dedupe on created time" and the IETF draft status added; "id plus timestamp" reworded so the id alone is the key (about 8 corrections or additions).

### Claims not adopted as fact

- "Retried 10 times" from the video: the speaker's illustration, not a gateway default (Stripe documents up to three days of retries, not a count).
- The thousands-of-customers loss story: rhetorical, not measured.
- Anything in the lost part of the video transcript: not available; the SKILL wording rests on the visible part and the handout.
- The IETF draft: still a draft, so its status codes are suggestions, not a standard.
- That every gateway keeps keys for 24 hours or replays 500s: Stripe v1 behavior only.
