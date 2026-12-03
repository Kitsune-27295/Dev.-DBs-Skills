---
name: sqlite-diagnostics
description: "Read-only health check for a SQLite file using 19 ready SELECT scripts (version, journal mode, size and free space, integrity, foreign keys, schema risks, statistics), tested on SQLite 3.49 and 3.53. Not for slow-query tuning (database-audit), fixing constraints (database-audit), backups (database-audit) or other engines. Use when a SQLite file must be checked, audited, shrunk or debugged without changing it - corrupted, locked, bloated, orphan rows, PRAGMA integrity_check, or an app using SQLite in production."
---

# SQLite diagnostics

Nineteen `SELECT`-only scripts in `references/sqlite3/`. They read `sqlite_schema` and table-valued `PRAGMA` functions, which SQLite
documents as free of side effects, so a diagnosis never changes the file. Cross-database fundamentals live in `database-audit`;
`database-audit` is the generic method behind the schema scripts, `database-audit` the backup one.

## Steps

1. **Work on a copy.** Running against a live file is safe for the schema scripts, but the integrity and size scripts read every
   page and compete with the application for the lock. Make the copy from a read-only connection (`sqlite3 -readonly live.db
   ".backup copy.db"`, or `VACUUM INTO 'copy.db'` on a connection opened as `file:live.db?mode=ro`, which writes only the new file (author note, unverified: the docs do not say how either behaves on a read-only connection; test it);
   never a plain file copy of a WAL database in use), diagnose the copy, and say that you did.
2. **Check the engine first:** `identity/engine_identity.sql`. Below 3.16 nothing here runs; below 3.37 the five `table_list`
   scripts need rewriting; the minimum versions are in `references/README.md`.
3. **Run in this order:** identity and config, then `integrity/quick_check.sql` (a failure there makes the rest unreliable:
   stop and report), then the schema scripts, then storage. `integrity/integrity_check.sql` only when the quick check passes
   and corruption is still suspected, or before a migration.
4. **Name what the connection is.** `config/database_settings.sql` shows this connection's defaults, not the application's
   (`foreign_keys` is OFF unless the application turns it on). Ask for the open-time settings and compare.
5. **Report:** per area, what the result says, what it does not prove, risk (high, medium, low) and the next check. A script
   that returns no rows is "nothing found", never "healthy"; SQLite has no usage or wait statistics, so there is no unused-index
   or slow-query script: use `EXPLAIN QUERY PLAN` on the application's statements.

## Rules

- Never run a pragma that writes (`wal_checkpoint`, `optimize`, `vacuum`, `incremental_vacuum`, `journal_mode=`, `foreign_keys=` as
  a setter) from here; propose it and the owner runs it.
- A failing script that says "no such table: sqlite_stat1", "sqlite_sequence" or "dbstat" means the feature is absent, not that the
  database is broken: report it as such (the README says which).
- Never open the owner's live database file in write mode, and never copy it by hand while the application runs.
- Output holds table and column names and trigger text: keep it in the report.
- To change a script, test it on a seeded and on an empty database and update the README row in the same change.

References: `references/README.md` (index, minimum versions, how this was proven).

## Quick Decision Checklist

- [ ] Am I working on a copy made from a read-only connection, not a plain file copy of a live WAL database?
- [ ] Did I check the engine version first, since minimum versions gate the scripts?
- [ ] Did I run in order: identity and config, quick_check, schema, then storage?
- [ ] If quick_check fails, did I stop and report, since the rest is unreliable?
- [ ] Did I run integrity_check only when quick_check passes and corruption is still suspected, or before a migration?
- [ ] Am I avoiding every pragma that writes, proposing it for the owner instead?
- [ ] Do I treat zero rows as nothing found, not healthy, and a missing sqlite_stat1 or dbstat as an absent feature?
- [ ] Did I compare this connection's settings (foreign_keys is OFF by default) with the application's open-time settings?

## Deep references

- [Query pack index](references/README.md) — read to pick the script that answers a question.
- [Sources](references/sources.md) — read for URL status and claims not adopted.
- [Integrity and foreign key pragmas](references/integrity-and-foreign-key-pragmas.md) — read when interpreting quick_check, integrity_check or foreign_key_check output.
- [dbstat and space analysis](references/dbstat-and-space-analysis.md) — read when dbstat is missing or file size and free pages need explaining.
- [WAL, journal mode, statistics and counters](references/wal-journal-and-connection-health.md) — read for locked databases, WAL copies, sqlite_stat1 or AUTOINCREMENT.
- [Version differences, 3.49 to 3.53](references/version-differences-3-49-to-3-53.md) — read before claiming a version-specific behavior.
- [Trigger evals](references/trigger-evals.md) — read when changing the description.
