# Database Audit, Diagnostics & 12-Factor Migrations (Consolidated from `a13b0d2`)

## 1. Read-Only 7-Area Database Audit (`database-audit`)

Principle: **irreversible harm first, speed last.** Detect engine/host/ORM/migrations, inspect read-only, rate findings (`high`/`medium`/`low` with `file:line`), and write `DB-AUDIT.md`. Never query production destructively or edit applied migrations.

### Strict Run Order (7 Areas)
1. **Exposure:** Port binding (`listen_addresses`, `pg_hba.conf`, `0.0.0.0/0`), leaked service keys in client/git history, public API tables (`using (true)`, `allow read, write: if true`, unauthenticated writes).
2. **Backups & Restore Drill:** Off-server daily dumps (`pg_dump -Fc`), row counts stored alongside, automated restore drill into a separate DB (watch `pg_restore --create/--clean`), alerts on failure, no passwords in scripts.
3. **Usage Cost:** Fixed vs per-read/write pricing; calculate reads/user/day and 10x cost; bound listeners/loops/offsets; enforce hard quotas/caps where supported.
4. **Atomicity & Races:** Multi-write operations and concurrent updates belong to `principle-make-operations-idempotent` (`write-integrity-fix` ladder).
5. **Schema & Constraints:** Never `float`/`double`/`money` for currency (use `numeric` or integer cents + currency); always `timestamptz` over naive `timestamp`; enforce FK, `NOT NULL`, `UNIQUE`, `CHECK` in DB; count existing damage first and use `NOT VALID` -> `VALIDATE CONSTRAINT` to avoid long locks.
6. **Migrations & Environments (`twelve-factor-cloud-native`):** Every schema change is a numbered file; never share dev/prod DBs or credentials; app user has least privilege (no DDL ownership); expand-contract (`add new -> backfill -> switch callers -> drop old`) for zero-downtime breaking changes.
7. **Query Performance (last):** Measure top queries with `EXPLAIN ANALYZE` on anonymized prod-sized copies (`BEGIN ... ROLLBACK` for writes); index every FK, filter/sort/join column; replace N+1 with joins/`= ANY($1)`, `OFFSET` with keyset pagination, `count(*) > 0` with `EXISTS`; build indexes with `CREATE INDEX CONCURRENTLY`.

**Default Engine Choice:** PostgreSQL for money, users, orders, and relational invariants; document stores only for simple, loosely structured access patterns after checking per-read billing.

## 2. Read-Only Engine Diagnostic Packs

- **PostgreSQL (`postgres-diagnostics`):** `pg_stat_statements`, bloat, lock waits (`pg_locks`), autovacuum lag, replication/WAL health, missing FK indexes, connection saturation.
- **SQL Server (`sql-server-diagnostics`):** Wait stats (`sys.dm_os_wait_stats`), blocking chains, missing index DMVs, plan cache regressions, tempdb contention, backup history.
- **SQLite (`sqlite-diagnostics`):** `PRAGMA journal_mode=WAL`, `busy_timeout`, `foreign_keys=ON`, `synchronous=NORMAL`, `quick_check`/`integrity_check`, write-lock contention.
