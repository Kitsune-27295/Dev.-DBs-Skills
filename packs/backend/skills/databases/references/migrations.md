# Migrations

## Rules
- Every change is a numbered file; an applied one is never edited, add another.
- Scripts default to the development database; production is a separate, explicit, authorized step.
- The app role gets data grants only; an owner role runs migrations. New tables may need grants re-applied.
- No history yet: create a baseline from the live schema and mark it applied. Drifted: write a catch-up; drop nothing that exists only live without approval.
- Keep objects the ORM cannot express in SQL and check the catalog after any table rebuild.
- Never test a migration or a database test suite against a shared database unless asked.
- CI: a fresh install and the step-by-step path must yield the same schema.

## Online change (PostgreSQL)
- "No rewrite" is not "no lock": most `ALTER TABLE` takes `ACCESS EXCLUSIVE`, waits behind open transactions and makes later queries queue. Set a short `lock_timeout` and retry.
- A column with a non-volatile default is added without rewrite (11+); a volatile default rewrites.
- Foreign keys and checks: add `NOT VALID`, then `VALIDATE CONSTRAINT` separately (lighter lock). `NOT NULL`: validated check first, then `SET NOT NULL` (verify on your version).
- Unique without long lock: `CREATE UNIQUE INDEX CONCURRENTLY`, then `ADD CONSTRAINT ... USING INDEX`.
- `CONCURRENTLY` cannot run in a transaction; give it its own non-transactional migration. A failure leaves an `INVALID` index: drop and retry. On a partitioned table build per partition and attach.

## Expand, migrate, contract
1. Expand: add the new shape; write old and new on every write path (jobs, imports, admin).
2. Drain old-only writers, backfill in key-ranged batches, restartable by predicate, one short transaction each. Compare. Switch reads.
3. Contract: after a release with no old readers (check query statistics and consumers), drop. Back up first: its rollback is a restore.

Never rename in place under running instances. Read generated SQL: an ORM rename may be drop and add. A tool's reset or "push" command is for disposable databases only. A "dirty" migration state is not cleared without comparing the real schema.

Benchmark any change to a large table on representative volume first.
