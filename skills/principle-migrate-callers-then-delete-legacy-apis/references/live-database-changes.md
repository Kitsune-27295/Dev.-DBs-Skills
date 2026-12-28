# Live database changes

Read when the replaced contract is a column, table, index, constraint or stored format in a database that is in use.
Lock facts below are PostgreSQL; for another engine or version, check its docs before promising anything about locks.

## Every migration states its way back

Write it next to the migration, before anyone runs it. A plan without it is unfinished.

- **Way back:** the down script or the new forward migration that reverses it, and the data it would lose (rows written
  only to the new column are gone once that column is dropped).
- **Or "cannot be undone, because ..."** (dropped or overwritten data, a lossy type or format conversion), with what
  recovery remains, such as a restore from a backup confirmed beforehand, and what a restore loses.

Where the project rolls forward only, the way back is the forward migration to write, not a down file. Run it on a
throwaway database when you can. Failure prevented: finding out during an incident that nothing reverses the change.

## Files and order

- Never edit a migration that has been applied to a shared or production database; add a new one. Otherwise
  environments silently hold different schemas under the same version.
- Keep schema changes and data backfills in separate migrations, so a failed backfill does not take the schema step
  with it.
- Expand: add the new form and write both, on every write path (jobs, imports, admin tools). Backfill only after
  instances that write only the old form are gone, or they leave rows behind. Then switch reads. Drop the old form in a
  later release, after the code that used it is gone. A direct rename breaks every running old instance.
- Read the SQL an ORM generates for a rename: it may be a drop plus an add, which loses the data.

## Locks (PostgreSQL)

- "No table rewrite" is not "no lock". `ADD COLUMN` takes `ACCESS EXCLUSIVE` until its transaction ends, and while it
  waits behind a running transaction later queries queue behind it. Keep the transaction short and set `lock_timeout`
  so it fails instead of stalling traffic.
- A plain nullable column, or one with a non-volatile default (11 and later), needs no rewrite. A volatile default, a
  stored generated column, an identity column or a domain type with constraints rewrites the table and its indexes.
- `NOT NULL` with no default on a populated table fails. To tighten an existing column, backfill, then: on 18 and
  later, add the `NOT NULL` constraint `NOT VALID` and `VALIDATE CONSTRAINT` it; on 12 to 17, add
  `CHECK (col IS NOT NULL) NOT VALID`, validate it, `SET NOT NULL` (the valid check skips the scan), drop the check.
- A plain `CREATE INDEX` blocks writes. Use `CREATE INDEX CONCURRENTLY` in its own migration: it cannot run inside a
  transaction block, and many migration tools open one by default. Check the docs for what a failed build leaves behind
  before retrying.

## Table rebuilds

A migration that an ORM generates by rebuilding a table from its model drops what the model does not know (hand-written constraints, partial indexes, triggers). Add them again and confirm in the database catalog.

## Backfill

- Key-limited batches, each its own transaction, never one `UPDATE` over the whole table.
- Select only unfinished rows, so a stopped job resumes and a rerun is harmless. Log progress.
- With parallel workers, `FOR UPDATE SKIP LOCKED` avoids waiting on each other. A batch of zero rows can then mean the
  rest are locked, so count remaining rows before calling the backfill complete.

## Tools

- Direct "schema push" and database "reset" commands are for disposable databases: one leaves no migration file, the
  other drops data.
- Do not force-clear a "dirty" migration version before checking which statements actually applied.
