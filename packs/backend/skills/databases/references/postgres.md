# PostgreSQL diagnostics

Read-only. `GRANT pg_monitor` covers these; `pg_hba_file_rules` needs superuser. Start with `SHOW server_version_num`, uptime and `stats_reset`.

```sql
-- who blocks whom, right now
SELECT w.pid, pg_blocking_pids(w.pid) AS blockers, w.state, now()-w.xact_start AS xact_age
FROM pg_stat_activity w WHERE cardinality(pg_blocking_pids(w.pid)) > 0;
-- open and idle-in-transaction
SELECT pid, state, now()-xact_start AS xact_age, now()-state_change AS in_state
FROM pg_stat_activity WHERE xact_start IS NOT NULL ORDER BY xact_start LIMIT 20;
-- dead rows and vacuum
SELECT relid::regclass, n_dead_tup, n_live_tup, last_autovacuum FROM pg_stat_user_tables
ORDER BY n_dead_tup DESC LIMIT 20;
-- transaction id age
SELECT datname, age(datfrozenxid) FROM pg_database ORDER BY 2 DESC;
-- WAL held by slots (primary)
SELECT slot_name, active, wal_status,
       pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn) AS retained_bytes
FROM pg_replication_slots;
-- invalid indexes
SELECT indexrelid::regclass FROM pg_index WHERE NOT indisvalid;
-- heaviest statements (needs pg_stat_statements preloaded and created)
SELECT calls, total_exec_time, mean_exec_time, rows, left(query,200)
FROM pg_stat_statements ORDER BY total_exec_time DESC LIMIT 20;
```

## Reading
- Vacuum is held back by long or idle transactions, forgotten prepared transactions and stale slots: check them before proposing `VACUUM`. `VACUUM FULL` takes an exclusive lock and needs space.
- `autovacuum_freeze_max_age` defaults to 200 million; warnings start about 40 million before wraparound.
- A stalled slot with unbounded retention can fill the disk.
- Row locks do not appear as rows in `pg_locks`; use `pg_blocking_pids`.
- Unused index: `idx_scan = 0` over a full business cycle, on primary and replicas, not backing a constraint.

## Version differences (check current docs)
| Change | Version |
|---|---|
| Checkpoint counters moved from `pg_stat_bgwriter` to `pg_stat_checkpointer` | 17 |
| `pg_stat_statements.blk_read_time` renamed `shared_blk_read_time` | 17 |
| Slots gain `inactive_since`, `invalidation_reason` | 17 |
| `pg_stat_io.op_bytes` replaced by byte columns; WAL write and sync columns leave `pg_stat_wal` | 18 |

On "column does not exist", suspect the version first.
