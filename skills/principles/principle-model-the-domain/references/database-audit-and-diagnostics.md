# Database audit pointer and engine diagnostic packs

## 1. Read-only 7-area database audit

Owned by the `database-audit` skill (run order, area procedures, `DB-AUDIT.md` shape, default engine choice). Transactions and races (area 4) are fixed with `principle-make-operations-idempotent`. Staged renames and retypes: add the new column, backfill, switch callers, then drop the old one.

## 2. Read-Only Engine Diagnostic Packs

- **PostgreSQL (`postgres-diagnostics`):** `pg_stat_statements`, bloat, lock waits (`pg_locks`), autovacuum lag, replication/WAL health, missing FK indexes, connection saturation.
- **SQL Server (`sql-server-diagnostics`):** Wait stats (`sys.dm_os_wait_stats`), blocking chains, missing index DMVs, plan cache regressions, tempdb contention, backup history.
- **SQLite (`sqlite-diagnostics`):** `PRAGMA journal_mode=WAL`, `busy_timeout`, `foreign_keys=ON`, `synchronous=NORMAL`, `quick_check`/`integrity_check`, write-lock contention.
