# Trigger evals for event-driven-architecture

Last verified 2026-11-27. Starting set, not a scored eval.

Should trigger (expected: this skill)
1. "Our team wants to go event-driven. Should OrderPlaced carry the whole order or just the id?"
2. "Kafka or a plain queue for fanning out a sale to billing, marketing and miles?"
3. "Removing the email subscriber broke checkout. Why does an event listener control our flow?"

Near-miss (expected: neighbor)
1. "Rebuild an aggregate by replaying its stored events, with snapshots" -> `event-sourcing-pattern`
2. "Make payment and stock reservation consistent across services, with compensation" -> `saga-transactional-outbox-pattern`
3. "Worker pool draining a job queue with retries and a poison-message park" -> `background-worker-job-scheduler`

---

## Merged from `event-sourcing-pattern` (2026-12-03)

# Trigger Evals

Last verified 2026-11-27. Descriptions are checked by reading, not by a scripted run.

## Should trigger (`event-sourcing-pattern`)
1. "We need a full audit trail and the ability to see an account's state on any past date; is an event store worth it?"
2. "Our aggregate's apply method calls the tax API and replays are crashing. What went wrong?"
3. "We renamed a field in OrderPlaced; how do old events still load?"

## Near-miss (belongs elsewhere)
1. "Split our read and write models but keep plain tables" -> `cqrs-pattern`.
2. "Make sure the event reaches Kafka exactly when the DB commit succeeds" -> `saga-transactional-outbox-pattern`.
3. "Design the pub/sub topology and consumer groups" -> `event-driven-architecture`.

---

## Merged from `cqrs-pattern` (2026-12-03)

# Trigger Evals

Last verified 2026-11-27. Descriptions are checked by reading, not by a scripted run.

## Should trigger (`cqrs-pattern`)
1. "Our orders module has one huge entity for edits and the list screens; should we split read and write models?"
2. "Review this PR: query handlers load the aggregate and map to a DTO. Is that real CQRS?"
3. "After saving, the user lands on a list page that still shows old data; we use a separate read store. How do we handle it?"

## Near-miss (belongs elsewhere)
1. "Store every order change as an append-only event stream and rebuild state by replay" -> `event-sourcing-pattern`.
2. "Publish an OrderCreated event reliably after the DB commit, without losing it on crash" -> `saga-transactional-outbox-pattern`.
3. "Where do repositories and the unit of work go for this aggregate?" -> `repository-unit-of-work`.

---

## Merged from `saga-transactional-outbox-pattern` (2026-12-03)

# Trigger Evals

Last verified 2026-11-27. Descriptions are checked by reading, not by a scripted run.

## Should trigger (`saga-transactional-outbox-pattern`)
1. "Order service saves to Postgres then publishes to RabbitMQ; sometimes the event is lost after a crash. Fix it."
2. "Payment succeeded but inventory reservation failed across two services; how do we roll back?"
3. "Consumers are processing the same message twice after the relay restarted."

## Near-miss (belongs elsewhere)
1. "Wrap these three table updates in one database transaction safely" -> `write-integrity-fix`.
2. "Choose between pub/sub and event streaming for our notifications" -> `event-driven-architecture`.
3. "Store the order's history as events and replay it" -> `event-sourcing-pattern`.
