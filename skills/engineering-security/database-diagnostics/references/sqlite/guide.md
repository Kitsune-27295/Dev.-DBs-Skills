# SQLite diagnostics

Shared rules (read-only, counters in context, zero rows is not healthy, output stays local) are in `SKILL.md`. This page holds only what is SQLite-specific. The 19 scripts in `sqlite3/` read `sqlite_schema` and table-valued `PRAGMA` functions, which SQLite documents as free of side effects.

## Steps

1. **Work on a copy.** Schema scripts are safe on a live file, but the integrity and size scripts read every page and compete with the application for the lock. Make the copy from a read-only connection (`sqlite3 -readonly live.db ".backup copy.db"`, or `VACUUM INTO` on a connection opened as `file:live.db?mode=ro`; how either behaves read-only is an unverified author note: test it). Never a plain file copy of a WAL database in use. Diagnose the copy and say that you did.
2. **Engine first:** `sqlite3/identity/engine_identity.sql`. Below 3.16 nothing runs; below 3.37 the five `table_list` scripts need rewriting (minimum versions in [README.md](README.md)).
3. **Run in this order:** identity and config, then `integrity/quick_check.sql` (a failure makes the rest unreliable: stop and report), then schema, then storage. Run `integrity/integrity_check.sql` only when the quick check passes and corruption is still suspected, or before a migration.
4. **Name what the connection is.** `config/database_settings.sql` shows this connection's defaults, not the application's (`foreign_keys` is OFF unless the application turns it on): ask for the open-time settings and compare.
5. **Report** per the shared rule. SQLite has no usage or wait statistics, so there is no unused-index or slow-query script: use `EXPLAIN QUERY PLAN` on the application's statements. "No such table: sqlite_stat1", `sqlite_sequence` or `dbstat` means the feature is absent, not that the database is broken.

Never run a pragma that writes (`wal_checkpoint`, `optimize`, `vacuum`, `incremental_vacuum`, `journal_mode=`, `foreign_keys=` as a setter) and never open the live file in write mode. To change a script, test it on a seeded and an empty database and update the README row.

## Deep references

- [README.md](README.md) - index, minimum versions, how this was proven. Read to pick a script.
- [integrity-and-foreign-key-pragmas.md](integrity-and-foreign-key-pragmas.md) - read when interpreting quick_check, integrity_check or foreign_key_check output.
- [dbstat-and-space-analysis.md](dbstat-and-space-analysis.md) - read when dbstat is missing or file size and free pages need explaining.
- [wal-journal-and-connection-health.md](wal-journal-and-connection-health.md) - read for locked databases, WAL copies, sqlite_stat1 or AUTOINCREMENT.
- [version-differences-3-49-to-3-53.md](version-differences-3-49-to-3-53.md) - read before claiming a version-specific behavior.
- [sources.md](sources.md) and [trigger-evals.md](trigger-evals.md) - provenance; description tuning.
