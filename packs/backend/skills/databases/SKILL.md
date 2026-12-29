---
name: databases
description: "Use when a database is slow, locking, exposed, costly or about to change, or to design schemas, indexes, migrations, backups or caches in Postgres, MySQL, SQL Server, SQLite, ClickHouse, Redis, Prisma or Supabase. Covers read-only audit and diagnostics, constraints, restore tests, safe migrations, query tuning and ORM traps. Not for HTTP API design (`services`)."
---

# Databases

One idea: fix irreversible harm first and speed last, and let measurements from the real engine decide.

> **Kind:** procedure, model-invoked. **Role:** database reviewer; it reads and proposes, the owner runs anything that writes to shared data.

## 1. Frame and set the gate

Record engine and exact version, host, ORM and migration tool, which environments exist, and the counter window (uptime or last statistics reset). Never print secrets or connection strings.

Gate: by default run only read statements, on a copy or with the owner's approval on production. Schema changes, index builds or drops, `VACUUM`, repair, session kills, setting changes, counter resets, backup restores over existing data and deletes need the user's authorization; hand over the statement, its effect and the way back. Query text and results can contain personal data: keep them local.

Done when: version and target are stated and each command is marked read or write.

## 2. Order the work by harm

1. Exposure (open port, leaked key, table anyone can read or write)
2. Backups that have actually been restored
3. Runaway cost
4. Lost updates and half-written operations
5. Schema that accepts bad data
6. Migrations and environment separation
7. Query speed

For "is my database OK" cover all seven, marking what does not apply. Read [references/exposure-backups-cost.md](references/exposure-backups-cost.md) for 1 to 3.

Done when: each area has a finding, "nothing found" with what was checked, or "not applicable".

## 3. Design or repair the data

- Read [references/schema.md](references/schema.md) when choosing types, keys, constraints or a database family.
- Read [references/migrations.md](references/migrations.md) before changing a schema that has data or running traffic, or adding a migration tool.

Done when: invalid states are rejected by the database, violators were counted first, and each change has a way back.

## 4. Tune from evidence

Read [references/queries.md](references/queries.md) for slow queries, pagination, index choice, locks, queues and row-level security. One change, then measure again; say whether it is one slow query or too many fast ones.

Done when: before and after plans or timings are shown with the command and data volume.

## 5. Use the engine's own reference

| When the work involves | Read |
|---|---|
| PostgreSQL health, locks, bloat, replication | [references/postgres.md](references/postgres.md) |
| SQL Server health check or signed audit | [references/sql-server.md](references/sql-server.md) |
| SQLite files, integrity, WAL | [references/sqlite.md](references/sqlite.md) |
| MySQL or MariaDB | [references/mysql.md](references/mysql.md) |
| Prisma schema, queries or migrate | [references/prisma.md](references/prisma.md) |
| Redis cache, locks, streams | [references/redis.md](references/redis.md) |
| ClickHouse tables and ingestion | [references/clickhouse.md](references/clickhouse.md) |

Done when: version-specific claims were checked against the server version and current docs.

## 6. Report

Per finding: evidence (row, plan, setting or `file:line`) with its time window, impact, severity (critical, high, medium, low), confidence (verified, likely, rule of thumb, needs a fact from the owner), proposed change, risk, rollback and verification query. List healthy areas and what was not checked.

Done when: a reader can act on the first finding without asking how it was measured.

## Gotchas

- No rows returned means "nothing found with this permission", not "healthy".
- Zero index scans right after a restart or crash proves nothing; replicas keep their own counters.
- A budget alert is not a spending cap, and a replica is not a backup.
- A missing extension or feature is a finding to report, never something to install on your own.
- A tool's thresholds (cache hit ratio, fragmentation bands) are conventions, not verdicts.

## Quick Decision Checklist

- [ ] Version, environment and counter window recorded
- [ ] Nothing that writes ran without authorization
- [ ] Worked in harm order
- [ ] Violators counted before constraints; rollback stated
- [ ] Speed claims backed by before and after
- [ ] Gaps listed

Read [references/sources.md](references/sources.md) when auditing where these rules came from.
