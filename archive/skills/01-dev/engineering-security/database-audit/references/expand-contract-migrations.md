# Expand-contract migrations (zero downtime)

Read this when a migration must ship while the application keeps serving traffic: renaming or removing a column, adding `NOT NULL`, changing a type, or backfilling a large table. The audit rules in `area-migrations.md` (never run against production yourself, never edit an applied migration, benchmark on representative volume) still apply; this file adds the order of the steps and the lock facts they depend on.

Provenance: the pack's own wording of ideas from the ECC `database-migrations` skill (MIT mirror, see `sources.md`), checked against a later upstream revision that corrected its lock and rewrite claims; ORM command listings were left out on purpose (they belong to each tool's docs). No upstream text was copied. Engine facts below are PostgreSQL; confirm them against the docs of the version in use before the owner runs anything (`ALTER TABLE` reference).

## Contents
1. Lock facts that decide the plan
2. The three phases
3. Per change type
4. Backfill in batches
5. Checks before the owner runs it
6. Tool pitfalls worth knowing

## 1. Lock facts that decide the plan

- "No table rewrite" is not "no lock". `ADD COLUMN` takes an `ACCESS EXCLUSIVE` lock held to the end of its transaction, and it first waits behind any running transaction on the table; while it waits, later queries queue behind it. Keep the transaction short and set `lock_timeout` so the statement fails fast instead of stalling traffic.
- A nullable column, or a column with a non-volatile default (PostgreSQL 11 and later), is added without rewriting the table. A volatile default (for example a clock function) still rewrites it.
- `NOT NULL` without a default on a populated table does not lock-and-rewrite: it fails, because existing rows would hold NULL. On an empty table it succeeds.
- Turning an existing column `NOT NULL` scans the table under a strong lock; the scan can be avoided in recent versions when a validated check constraint already proves the column has no nulls. Confirm for the version in use.

## 2. The three phases

Run each phase as its own deploy, with its own migration file.

1. **Expand.** Add the new column or table (nullable or with a safe default). Deploy the application so it writes both old and new in the same transaction, on every write path (jobs, imports and admin tools included). Nothing reads the new one yet.
2. **Migrate.** Wait until old-only writers and their open transactions are gone, then backfill (section 4). Deploy the application to read the new shape while it still writes both. Compare old and new until they agree.
3. **Contract.** Deploy the application that uses only the new shape. Drop the old column or table in a later, separate migration, after the code that used it has been gone for at least one release.

Never drop first and remove the code second: running instances fail on the missing column.

## 3. Per change type

| Change | Safe sequence |
|---|---|
| Add a column | Nullable or with a non-volatile default; short transaction plus `lock_timeout`; backfill; only then add a constraint |
| `NOT NULL` on an existing column | Backfill, add a check constraint as not yet validated, validate it in a separate step, then set `NOT NULL` |
| Rename a column | Add the new name, dual-write, backfill, switch reads, drop the old name later; a direct rename breaks every running instance |
| Remove a column | Stop reading it, stop writing it, deploy, then drop in the next release |
| Add an index to a live table | Build it concurrently where the engine supports it; it cannot run inside a transaction block, so give it its own migration |
| Change a type | Treat as add-new-column plus the rename sequence; an in-place rewrite holds a strong lock |

## 4. Backfill in batches

- One statement over every row holds locks and one long transaction. Update in key-limited batches, each its own short transaction, with a progress count and a stop condition (zero rows updated).
- Pick rows with a predicate that excludes finished ones (for example "new column is null"), so the job is restartable and idempotent.
- Where workers may run in parallel, let each batch skip rows another batch holds instead of waiting on them.
- Keep schema changes and data changes in separate migrations: a failed backfill must not roll back the schema step, and a rollback must not need the data step.

## 5. Checks before the owner runs it

- Does every running application version work with the schema before and after this step? Name the versions.
- Is there a measured runtime on representative volume, and a `lock_timeout` set?
- Is the rollback described? For expand it is usually "stop writing the new column"; for contract it is a restore, so back up first (`area-backups.md`).
- Is the migration file new, never an edit of one already applied?

## 6. Tool pitfalls worth knowing

- An ORM's "push schema directly" mode is for local development only: it leaves no migration file, so there is no audit trail.
- A tool's "reset" command drops data: never run it against a shared database.
- A migration tool that stops half-way can mark a version "dirty"; forcing that flag clear without checking the real schema hides the half-applied change.
- An ORM's generated migration for a rename may be drop-and-add: read the generated SQL before accepting it.
