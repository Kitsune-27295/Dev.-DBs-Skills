# Data access patterns: short transactions, batching and queue claims

Sources: https://www.postgresql.org/docs/current/runtime-config-client.html · https://www.postgresql.org/docs/current/sql-select.html (locking clause) · https://www.postgresql.org/docs/current/sql-update.html · https://www.postgresql.org/docs/current/sql-copy.html · https://www.postgresql.org/docs/current/monitoring-stats.html · Ideas re-expressed from the MIT-licensed `supabase-postgres-best-practices` skill (github.com/supabase/agent-skills, commit c9be0e9); SQL is this pack's own · Last verified 2026-12-18

Most data-access topics already have an owner; read it, do not restate it here:

| Topic | Owner |
|---|---|
| N+1 detection, bulk loading, `ON CONFLICT` upsert | [rls-bulk-writes-and-upserts.md](rls-bulk-writes-and-upserts.md) |
| Keyset (cursor) pagination | [pagination-and-index-design.md](pagination-and-index-design.md) |
| Lock modes, `SKIP LOCKED` mechanics, advisory locks, deadlocks, pooling | `database-diagnostics` (Postgres lock reference) |
| Idempotent writes and race proofs | `principle-make-operations-idempotent` |

This page adds what those leave open: transaction scope, time limits, batch size and a complete queue-claim statement.

## 1. Keep the transaction to the database work

A transaction holds its row locks until it ends. If it also waits for something slow (an HTTP call, a file upload, user input), every other writer of those rows waits too, and a slow caller can hold a pooled connection for the duration.

```sql
-- avoid: lock, then call the payment provider, then write
BEGIN;
SELECT * FROM orders WHERE id = $1 FOR UPDATE;
-- ... application calls an external API for seconds ...
UPDATE orders SET status = 'paid' WHERE id = $1;
COMMIT;

-- prefer: call outside, then a short guarded write
-- (application: charge first, keep the provider's reference)
UPDATE orders SET status = 'paid', payment_ref = $2
WHERE id = $1 AND status = 'pending'
RETURNING id;      -- zero rows means someone else already changed it
```

The `status = 'pending'` guard makes the single statement both the check and the write, so no `SELECT ... FOR UPDATE` is needed. If the external call can succeed and the write fail, design the retry with an idempotency key (`principle-make-operations-idempotent`).

## 2. Put time limits on sessions

- `statement_timeout`: aborts a statement that runs too long. Set per role or per transaction (`SET LOCAL statement_timeout = '5s'`), not blindly server-wide; migrations and reports need other values.
- `lock_timeout`: how long a statement waits for a lock before failing; use a short one for DDL so it does not queue behind traffic.
- `idle_in_transaction_session_timeout`: ends a session that opened a transaction and went quiet, which otherwise keeps locks and blocks vacuum from removing dead rows. A typical cause is application code that begins a transaction early and reaches the network before committing.
- Limits are a safety net, not a design: a timeout that fires regularly is a finding about section 1.

## 3. Batch writes by size, not by habit

- One multi-row `INSERT ... VALUES (...), (...)` replaces many round trips; commit once per batch rather than per row. Keep batches to a few hundred or thousand rows: the statement has a parameter limit (65,535 bind parameters in the wire protocol) and a huge batch holds locks and memory longer.
- Beyond that, `COPY` is the bulk path (details in the bulk-loading section of [rls-bulk-writes-and-upserts.md](rls-bulk-writes-and-upserts.md)).
- Batch reads the same way: one `WHERE id = ANY($1)` with a bounded array instead of a loop of single-row selects.
- On a large delete or backfill, work in id-ranged chunks with a commit per chunk, so locks stay short and replicas keep up.

## 4. Claim queue rows atomically

Several workers taking "the next pending job" must not block each other or take the same row. One statement does the claim and the update, so no second round trip leaves a gap:

```sql
UPDATE jobs
SET status = 'running', worker = $1, started_at = now()
WHERE id = (
  SELECT id FROM jobs
  WHERE status = 'pending'
  ORDER BY id
  LIMIT 1
  FOR UPDATE SKIP LOCKED
)
RETURNING id, payload;
```

- A partial index on the pending rows keeps the sub-select cheap: `CREATE INDEX jobs_pending_idx ON jobs (id) WHERE status = 'pending';` ([pagination-and-index-design.md](pagination-and-index-design.md) for the partial-index condition rule).
- `SKIP LOCKED` gives a deliberately inconsistent view; it is for queue claims only, never for reports.
- A worker that dies leaves `running` rows: add a `started_at` age check and a reaper, or keep the claim inside the processing transaction and accept its length (a trade-off to state).
- Order and retries matter more than speed: define what a failed job does (`attempts` column, a dead-letter status) before tuning throughput.

## 5. How to verify (read-only)

1. Long or idle transactions now: `SELECT pid, state, now() - xact_start AS xact_age, now() - state_change AS idle_for, left(query, 80) FROM pg_stat_activity WHERE xact_start IS NOT NULL ORDER BY xact_start;` Rows with `state = 'idle in transaction'` and a large age point at section 1.
2. Who blocks whom: `SELECT pid, pg_blocking_pids(pid) AS blocked_by, wait_event_type, wait_event FROM pg_stat_activity WHERE cardinality(pg_blocking_pids(pid)) > 0;` and the details in `pg_locks` (`granted = false`); interpretation lives in `database-diagnostics`.
3. Loop queries and batch size: `pg_stat_statements` ordered by `calls`, with `rows / calls`; a high-call, one-row statement is the N+1 or per-row insert to batch.
4. Queue health: `EXPLAIN` the claim sub-select and expect an index scan on the partial index; `SELECT status, count(*), min(started_at) FROM jobs GROUP BY status;` shows stuck `running` rows.
5. Timeouts in force: `SELECT name, setting FROM pg_settings WHERE name IN ('statement_timeout','lock_timeout','idle_in_transaction_session_timeout');` and role overrides in `pg_db_role_setting`.

## How an agent should apply this

- Report transactions that wrap an external call, missing timeouts, per-row writes in a loop, and a queue claim done as select-then-update, each with `file:line`.
- Propose the guarded single statement and the timeout values as separate changes; the owner sets role-level settings.
- Counters are cumulative since a reset: say the window before calling something frequent.
