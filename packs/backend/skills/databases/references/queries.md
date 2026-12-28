# Queries, indexes and concurrency

## Triage
One slow statement (plan, index, rewrite) or thousands of fast ones (N+1: count calls per request; join or `= ANY($1)`)? Then payload size, cache, and only then the browser. Caches keyed without tenant leak.

## Plans
`EXPLAIN (ANALYZE, BUFFERS)` executes the statement: use a copy, wrap writes in `BEGIN ... ROLLBACK`. Times and rows are per loop. A large estimate-versus-actual gap points to statistics; many "rows removed by filter" to a missing index; a sequential scan is fine when most rows are needed.

## Indexes
- Equality columns first, then the range or sort column. PostgreSQL 18 adds skip scan; do not rely on it earlier.
- The operator picks the type: `jsonb`/array containment and full text need GIN (`jsonb_path_ops` for `@>` only); `LIKE '%x%'` needs trigram; huge append-only time columns may suit BRIN (check `pg_stats.correlation`); ranges and overlap use GiST.
- Partial index predicates must appear literally in the query. Expression indexes need the identical expression; run `ANALYZE` after.
- A function on a column (`date(ts) = x`) defeats a plain index: use a range.
- `EXISTS` over `count(*) > 0`; `NOT EXISTS` over `NOT IN` (one NULL empties `NOT IN`).
- Each index costs writes: tie it to a measured query.

## Pagination
Keyset on the sort columns plus a unique tie-breaker, columns `NOT NULL`, matching index; offset re-reads skipped rows.

## Transactions and locks
- No network calls or user waits inside a transaction. Prefer one guarded write:
  `UPDATE orders SET status='paid' WHERE id=$1 AND status='pending' RETURNING id;`
- Lock rows in one order everywhere; retry the whole transaction on deadlock or serialization failure, with a bound.
- Time limits per role or transaction: `statement_timeout`, `lock_timeout`, `idle_in_transaction_session_timeout` (all off by default in Postgres; avoid one global `statement_timeout`).
- Queue claim in one statement; add a lease and reaper for dead workers, and an attempts limit:

```sql
UPDATE jobs SET status='running', started_at=now()
WHERE id = (SELECT id FROM jobs WHERE status='pending' ORDER BY id
            LIMIT 1 FOR UPDATE SKIP LOCKED)
RETURNING id;
```
- Upsert with `ON CONFLICT`, not select-then-insert; de-duplicate a batch first. Bulk load with `COPY`, then `ANALYZE`.
- Before adding connections, sum every instance's pool. Transaction-mode pooling breaks session state: `SET`, session advisory locks, `LISTEN`.

## Row-level security cost
- Wrap per-request values so they evaluate once: `USING (tenant_id = (SELECT current_setting('app.tenant_id')::uuid))`.
- Index the policy column first. Avoid per-row correlated subqueries.
- A `SECURITY DEFINER` helper needs a pinned `search_path`, `EXECUTE` revoked from `PUBLIC`, a non-exposed schema and its own caller check.
- Test as the application role: owners and superusers skip policies (unless forced), and views skip them unless `security_invoker` (15+).
