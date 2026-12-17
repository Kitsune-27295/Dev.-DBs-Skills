# PostgreSQL diagnostics (16, 17, 18)

Shared rules (version first, read-only, counters in context, zero rows is not healthy, output stays local) are in `SKILL.md`. This page holds only what is Postgres-specific.

## Steps

1. **Version.** `SHOW server_version_num` (16xxxx, 17xxxx, 18xxxx). `pg17/` has all 31 scripts; on 16 or 18 swap in the files of `pg16/` or `pg18/` (three each: checkpoints, reads by statement and slots on 16; checkpoints, I/O and WAL on 18). The table of differences is in [README.md](README.md); [version-differences-16-17-18.md](version-differences-16-17-18.md) explains why.
2. **Choose scripts for the question** from the table in [README.md](README.md). A full health check runs them all: `db` scripts once in each database that matters, `cluster` scripts once.
3. **Privilege.** `GRANT pg_monitor` is enough for every script except `security/hba_rules.sql` (superuser). Run `psql -X -v ON_ERROR_STOP=1 -f <file>` so a failure stops loudly instead of printing a partial answer.
4. **`pg_stat_statements`.** The three `top_queries_*` scripts fail with "relation does not exist" when the extension is not in `shared_preload_libraries` or not created in that database: report it, never install it.
5. **Report** per the shared rule. Invalid indexes, stuck slots, bloat and wraparound age are proposals (`REINDEX`, `DROP INDEX`, `VACUUM`, `pg_terminate_backend` are the owner's).

To change a script, edit `pg17/` and any version folder that holds a copy of it; the README names the differing files.

## Deep references

- [README.md](README.md) - index of the scripts, differences between versions, how this was proven. Read to pick a script.
- [stats-views-and-reset-semantics.md](stats-views-and-reset-semantics.md) - read before trusting any counter-based finding.
- [vacuum-bloat-and-wraparound-concepts.md](vacuum-bloat-and-wraparound-concepts.md) - read when dead rows, autovacuum lag or transaction-ID age appears.
- [locks-and-activity-interpretation.md](locks-and-activity-interpretation.md) - read for blocking, idle-in-transaction, replication lag and slot results.
- [lock-modes-skip-locked-advisory-and-deadlocks.md](lock-modes-skip-locked-advisory-and-deadlocks.md) - read when a blocking or deadlock result needs the lock mechanics, or a queue claim is proposed.
- [connection-limits-and-pooling.md](connection-limits-and-pooling.md) - read when connection counts are high or a pooler is proposed.
- [index-health-queries-explained.md](index-health-queries-explained.md) - read before proposing to drop, rebuild or add an index.
- [version-differences-16-17-18.md](version-differences-16-17-18.md) - read when a script fails or the server is not on a tested version.
- [sources.md](sources.md) and [trigger-evals.md](trigger-evals.md) - provenance; description tuning.
