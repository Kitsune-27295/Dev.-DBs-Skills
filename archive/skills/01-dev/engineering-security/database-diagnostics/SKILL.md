---
name: database-diagnostics
description: "Read-only health check of one database engine with ready SELECT scripts: PostgreSQL 16 to 18 (31 scripts: locks, bloat, wraparound, statements, indexes, replication, WAL, roles), SQL Server 2019 to 2025 (30 scripts: waits, backups, VLFs, tempdb, memory, I/O, missing indexes, deadlocks, availability, logins; plus a signed audit mode with severity and confidence) and SQLite (19 scripts: integrity, foreign keys, WAL, free space, schema risks). Not for the application-level audit, restore drills or tuning one slow query (use `database-audit`) or for fixing anything found (proposals only). Use when someone asks to check, audit, sign off or upgrade-review a Postgres, SQL Server or SQLite instance, or mentions DMVs, wait stats, pg_stat views, bloat, idle in transaction, replication lag, VLFs, PRAGMA integrity_check or sp_Blitz output."
---

# Database diagnostics (router)

One idea: **one read-only script per question, run for the server's own version, read with the counter reset in mind.** Scripts change nothing, so the risks are load and what they print. The application-level audit (exposure, backups, schema, cost, migrations, slow queries) is `database-audit`; this skill is the engine toolbox under it. Engine procedures live in one guide each; the rules below are stated once and apply to all three.

## Pick the engine

| Engine | Guide (read first) | Scripts | Versions |
|---|---|---|---|
| PostgreSQL | [postgres/guide.md](references/postgres/guide.md) | `references/postgres/pg17/` (31, complete) plus the differing files of `pg16/`, `pg18/` | 16, 17, 18 |
| SQL Server | [sql-server/guide.md](references/sql-server/guide.md) (two modes: health check, signed audit) | `references/sql-server/sql2022/` (30, complete) plus `sql2025/` (2 files) | 2019, 2022, 2025 |
| SQLite | [sqlite/guide.md](references/sqlite/guide.md) | `references/sqlite/sqlite3/` (19) | 3.49 to 3.53 |

## Rules for every engine (stated once)

1. **Version first.** Read the engine version, pick its scripts and read its version note once. For a version the pack was not run on, say "not run on <version>".
2. **Least privilege, one script at a time,** keeping each result next to the script name. Production is queried only after the owner approves the list; when you cannot run it, hand over the command.
3. **Never change the server** from here (`ALTER`, `VACUUM`, `REINDEX`, `DROP INDEX`, killing sessions, `sp_configure` with a value, repair options, counter resets, a pragma that writes). A finding is a proposal; the owner runs the statement.
4. **Read counters in context.** Statistics accumulate since the last reset or restart; unused-index and scan counts need weeks of normal traffic, and a replica has its own counters. Compare with the reset time before judging.
5. **Zero rows is "nothing found", never "healthy".** A failing script can mean an absent feature or extension (not installed, not enabled): report that as a finding, never install it.
6. **Output is sensitive** (query text with literals, host and role names, addresses): keep it in the report, never send it to an external service, never paste secrets.
7. **Report per area:** what the result says, what it does not prove, risk (high, medium, low) and the next check. A numbered threshold is a convention, not a verdict.

## Deep references

- [Postgres guide](references/postgres/guide.md), [SQL Server guide](references/sql-server/guide.md), [SQLite guide](references/sqlite/guide.md) - the engine procedures; each lists its own deep references and index of scripts. Read when applying those detailed rules.
- Per engine, `sources.md` (read when auditing provenance/licences) and `trigger-evals.md` (read when tuning the description or checking boundary vs `database-audit`) sit beside the guide.

## Gotchas

- Never run diagnostic scripts against production without explicit owner sign-off, and never print secret values in report output.
- Treat this skill as read-only (`changes nothing`): hand over findings with exact `file:line` or engine-metric evidence (`Done when:` report cites verified read-only outputs).

## Quick Decision Checklist

- [ ] Engine confirmed (Postgres / SQL Server / SQLite) and queries verified strictly read-only?
- [ ] Every finding backed by real engine output or `file:line`, changing nothing on the database?
