# Area 7: Query performance

One idea: **measure first, change one thing, measure again.** An index that no query uses still costs time on every write. Sources and unverified claims: [sources.md](sources.md). Per-call cost on usage-priced databases belongs to the cost area ([area-cost.md](area-cost.md)); constraints and keys to the schema area ([area-schema.md](area-schema.md)).

> **Scope boundary:** this area owns query-level tuning on a copy of the data. Server-wide health (locks, pooling, vacuum, settings) is `database-diagnostics`. A slow screen with no known slow query starts at [end-to-end triage](end-to-end-triage-order.md).

## 1. Find the queries

List the five most used queries (code, logs, or the statements view `pg_stat_statements`) plus any the owner calls slow. Done when each has `file:line` and its SQL. The statements view needs the module in `shared_preload_libraries` (a restart) and query ids enabled; its figures cover the window since the last reset, so say which window you read.

## 2. Measure on a realistic copy

Run `EXPLAIN ANALYZE` on each query against a **development database** with production-sized, anonymized data, never production. Record time and plan. Mind three facts from the PostgreSQL documentation: the statement really runs, so wrap `INSERT`, `UPDATE`, `DELETE` and `MERGE` in `BEGIN` ... `ROLLBACK`; reported times are per loop, so multiply by `loops`; and a large gap between estimated and actual rows is the first thing to check. A sequential scan is correct when most rows are needed or the table is tiny. How to read the output: [query-rewrites-and-explain-reading.md](query-rewrites-and-explain-reading.md).

## 3. Write the finding, then the smallest fix

For each query: what the plan shows and one fix.

- **Missing index** on the filter, sort or join column, and on every **foreign key** column used in joins or parent deletes: PostgreSQL indexes primary and unique keys, not the referencing side of a foreign key ([missing-foreign-key-index.md](missing-foreign-key-index.md)).
- **Query in a loop (N+1):** one `JOIN` or `= ANY($1)`.
- **Large `OFFSET`:** skipped rows are still computed, so use keyset paging with a unique tie-breaker; composite, partial, covering and expression index rules are in [pagination-and-index-design.md](pagination-and-index-design.md).
- **Function around an indexed column** (`lower(email)`, `date(created_at)`): rewrite as a range, or add an expression index that uses the same expression.
- **Existence test with `count(*) > 0`:** `EXISTS`; `NOT IN (subquery)`: `NOT EXISTS` (NULL-safe, and it can become an anti-join).
- **Policy-protected table, bulk import or insert-or-update:** [rls-bulk-writes-and-upserts.md](rls-bulk-writes-and-upserts.md).

## 4. Apply one fix at a time, as a migration

Create indexes on a live table with `CREATE INDEX CONCURRENTLY`, in a migration of its own marked non-transactional for your tool: it cannot run inside a transaction block. It does not block writes, but it scans the table twice, only one concurrent build runs per table, and it is not supported on a partitioned parent (build each partition, then the parent non-concurrently). A failed run leaves an `INVALID` index that still costs writes: drop it and retry. Run `ANALYZE` after a new expression index.

## 5. Measure again

Re-run the same `EXPLAIN ANALYZE` and report before and after for each query, with the command that produced both. Keep the tests green: a faster wrong answer is not a fix.

## Rules

- Justify every index by a named, measured query; each one slows writes and uses disk.
- Production is never queried or altered here; hand over the statements.
- Do not rewrite business logic for speed without asking.
- This skill creates no data: use a copy or generated rows and say which.
- The millisecond figures in the source lesson (58 ms to 0.37 ms and similar) are the author's claims, not reproduced here: never quote them as findings.

## Postgres topic owners (replaces the old coverage gap table)

One owner per topic; link instead of repeating. Index design, keyset paging, partial, covering and expression indexes: [pagination-and-index-design.md](pagination-and-index-design.md). N+1 detection, RLS cost, bulk loading, upserts: [rls-bulk-writes-and-upserts.md](rls-bulk-writes-and-upserts.md). Primary keys, identity vs serial, UUID, identifier case, partitioning: [keys-identifiers-and-partitioning.md](keys-identifiers-and-partitioning.md). Row locks, `NOWAIT`, `SKIP LOCKED`, advisory locks, deadlocks, connection limits and pooling, lock timeouts, vacuum: `database-diagnostics`. Privileges and grants: [supabase-grants-and-rls.md](supabase-grants-and-rls.md). GIN, BRIN, GiST, JSONB and full-text indexes: [index-types-jsonb-and-text-search.md](index-types-jsonb-and-text-search.md). Cheap policies: [rls-policy-performance.md](rls-policy-performance.md). Transaction scope, timeouts, batching, queue claims: [data-access-patterns.md](data-access-patterns.md). Gap-table origin: a topic list from a third-party Postgres/Supabase skill collection (read locally, no text reused); every gap was filled from the official PostgreSQL documentation.
