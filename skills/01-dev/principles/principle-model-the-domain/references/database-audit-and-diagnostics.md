# Database audit pointer and engine diagnostic packs

## 1. Read-only 7-area database audit

Owned by the `database-audit` skill (run order, area procedures, `DB-AUDIT.md` shape, default engine choice). Transactions and races (area 4) are fixed with `principle-make-operations-idempotent`. Staged renames and retypes: add the new column, backfill, switch callers, then drop the old one.

## 2. Engine diagnostic packs

PostgreSQL, SQL Server and SQLite read-only scripts: `database-diagnostics`.
