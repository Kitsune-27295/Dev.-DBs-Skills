# SQL Server

Version first: `SERVERPROPERTY('ProductMajorVersion')` 15 = 2019, 16 = 2022, 17 = 2025. DMV permission: 2019 `VIEW SERVER STATE`; 2022+ `VIEW SERVER PERFORMANCE STATE` (and security-state for some). Note `sqlserver_start_time` from `sys.dm_os_sys_info`; most counters accumulate since then. As read 2026-11-27, 2019 is out of mainstream support (extended to 2030-01-08): check the lifecycle page.

## Where to look
| Question | Source | Caveat |
|---|---|---|
| Waits | `sys.dm_os_wait_stats` (drop idle waits) | names a resource, not a cause; take two snapshots for "now"; `CXPACKET` meaning changed in 2022 |
| Latency | `sys.dm_io_virtual_file_stats` | stall / operations; thresholds are community convention |
| Backups | `msdb.dbo.backupset` | filter `server_name` (restores import history); ignore `is_copy_only` fulls as a base; history may be pruned; proves nothing restores |
| Integrity | `msdb.dbo.suspect_pages`, `DATABASEPROPERTYEX(name,'LastGoodCheckDbTime')` | 1900-01-01 = never recorded |
| Log | `sys.dm_db_log_info`, `log_reuse_wait_desc` | many VLFs slow recovery |
| Indexes | missing-index and usage DMVs | estimates since restart, capped at 600 groups, cleared by table changes; merge, never paste |
| Top queries | `sys.dm_exec_query_stats` | only cached plans; microseconds; history needs Query Store (off by default on 2019; check `actual_state_desc`) |
| Blocking | `sys.dm_exec_requests`, `sys.dm_os_waiting_tasks` | live only |

## Judgment
- FULL recovery with no log backups: high. No restorable chain inside the RPO, or suspect pages: critical; protect backups before anything, restore before repair.
- The default max server memory is effectively unlimited: set it, and leave headroom, since thread stacks, extended procedures, linked-server providers and other allocations fall outside it. MAXDOP follows Microsoft's NUMA table, not 0 by habit.
- Fragmentation percentages (5/30) are tool defaults; a rebuild's gain is often the statistics update. Auto-shrink on is a finding. A secondary replica is not a backup.
- 2025 upgrades: linked servers on OLE DB 19 default to `Encrypt=Mandatory`; check the breaking-changes page.

## Signed audit
Agree scope, RPO, RTO, windows; mark assumptions. Keep an evidence ledger (id, source, window, result, confidence) and cite it in each finding. Report positives and coverage gaps; no clean verdict with large gaps. Heavy checks (physical index stats, `CHECKDB`, event files) need consent and a quiet window. Each change is a `PROPOSED CHANGE` block with prerequisites, risk, rollback and verification. Re-rate tool output (sp_Blitz priorities are not your severity) and ask its sample window. Installing tools is a change to the server.
