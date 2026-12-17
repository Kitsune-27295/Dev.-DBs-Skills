# Sources: SQL Server Diagnostics

Contents: Origin 1: script pack (Mode A); Origin 2: audit method (Mode B, formerly sql-server-audit).

Two origins: the script pack (Mode A, section "Origin 1") and the signed audit method (Mode B, formerly `sql-server-audit`, section "Origin 2"). Each keeps its own retrieval statuses and not-adopted claims.

Last verified 2026-11-27.

## Origin 1: script pack (Mode A)

### Provenance

This skill was not derived from official documentation. The author first wrote private DDL/SQL best-practice files for SQL Server 2022 (the author's own unpublished material, no public URL); the `database-diagnostics` skill and its 2022 script set were created from them. The author then researched and created the SQL Server 2019 and 2025 ports; the PostgreSQL skill and the SQLite skill followed the same pattern. The official pages below are used only to verify claims, in the author's own words; no page text is copied.

### Retrieved sources

Every URL below was re-fetched with WebFetch on 2026-11-27 (Firecrawl had no credits); all returned 200 with page content. All paths start with `https://learn.microsoft.com/en-us/` and, for `sql/` pages, were read as `?view=sql-server-ver17` (it carries "Applies to" and permission notes for 2019 and 2022). Learn now serves DMV pages from `system-dynamic-management-objects/`; the old `-views/` path still resolved.

| Source (path) | Status | What it confirms |
|---|---|---|
| `sql/relational-databases/system-dynamic-management-views/sys-dm-os-wait-stats-transact-sql` | 200; first 100000 of 156344 characters read | Reset by restart or `DBCC SQLPERF CLEAR`, signal wait, CXPACKET/CXCONSUMER/CXSYNC split, LOGBUFFER, HADR_SYNC_COMMIT, XACT lock waits, hash wait types and their platforms, permissions by version |
| `sql/relational-databases/system-dynamic-management-views/sys-dm-io-virtual-file-stats-transact-sql` | 200 | Stall columns, queued-stall meaning, counters start at service start, permissions by version |
| `sql/relational-databases/system-dynamic-management-views/sys-dm-os-performance-counters-transact-sql` | 200 | Cumulative per-second counters, snapshot, ratio and base counter types, error 3409, not persisted across restart |
| `sql/relational-databases/extended-events/use-the-system-health-session` | 200 | What `system_health` records, 15 s latch and 30 s lock thresholds, 4x5 MB files (10x100 MB on Standard and Enterprise); no event name given |
| `sql/relational-databases/indexes/tune-nonclustered-missing-index-suggestions` | 200 | Limits list, 600-group cap, reset events, key-order rule, merge example |
| `sql/relational-databases/system-dynamic-management-views/sys-dm-db-missing-index-group-stats-transact-sql` | 200 | Columns, 600-row cap, not persisted, updated per execution, permissions |
| `sql/relational-databases/system-dynamic-management-views/sys-dm-db-index-usage-stats-transact-sql` | 200 | Counter semantics, reset on start and detach, first-use row creation, excluded index types, permissions |
| `sql/relational-databases/system-dynamic-management-views/sys-dm-exec-query-stats-transact-sql` | 200 | Plan-lifetime rows, units and accuracy, offsets, `query_hash`, spill and grant columns, permissions |
| `sql/relational-databases/performance/monitoring-performance-by-using-the-query-store` | 200 | Defaults per version, three stores, wait stats since 2017, secondary replicas "Applies to 2025", `master`/`tempdb` limit, DDL not captured, consistency check |
| `sql/relational-databases/system-catalog-views/sys-database-query-store-options-transact-sql` | 200 | `desired_state_desc`, `actual_state_desc`, storage columns, `readonly_reason`, permissions |
| `sql/relational-databases/system-catalog-views/sys-query-store-runtime-stats-transact-sql` | 200 | Units, `execution_type` 0/3/4, per-interval aggregation, DOP reporting quirk, permissions |
| `sql/relational-databases/system-tables/backupset-transact-sql` | 200 (page dated 2024-02; compatibility list stops at 160) | `type` codes, copy-only, compression columns, 2022-only columns, `time_zone`, history cleanup |
| `sql/relational-databases/system-dynamic-management-views/sys-dm-db-log-info-transact-sql` | 200 | VLF columns, 2022 formula note, permissions by version, 100-VLF example |
| `sql/t-sql/functions/databasepropertyex-transact-sql` | 200 | `LastGoodCheckDbTime` rules and versions, `IsOptimizedLockingOn` (2025), `Status` caveat |
| `sql/relational-databases/backup-restore/backup-compression-sql-server` | 200 | ZSTD in 2025, `ALGORITHM = ZSTD`, server option value 3, ratio from `backupset` columns |
| `sql/database-engine/breaking-changes-to-database-engine-features-in-sql-server-2025` | 200 | Linked server and replication encryption defaults, `trust_distributor_certificate`, log shipping monitor, Full-Text `index_version = 1` |
| `sql/t-sql/statements/alter-database-transact-sql-compatibility-level` | 200 (output saved to a file, searched for "170") | 170 is the SQL Server 2025 level |
| `sql/sql-server/what-s-new-in-sql-server-2022` | 200 (served the ver17 rendering) | VLF growth rule, Query Store on by default, `last_valid_restore_time`, new server roles, Query Store on secondary replicas listed |
| `sql/sql-server/what-s-new-in-sql-server-2025` | 200 | Optimized locking, tempdb governance, ADR in tempdb, ZSTD, vector index (preview, `PREVIEW_FEATURES`), Resource Governor in Standard, Linux platforms, PBKDF2, discontinued and deprecated items |
| `lifecycle/products/sql-server-2019` | 200 | Fixed policy; 2019-11-04, mainstream end 2025-03-01, extended end 2030-01-09 (Pacific time) |
| `lifecycle/products/sql-server-2022` | 200 | 2022-11-16, 2028-01-12, 2033-01-12 |
| `lifecycle/products/sql-server-2025` | 200 | 2025-11-18, 2031-01-07, 2036-01-07 |

### Reading limits

- The wait-stats page was read only up to character 100000 of 156344; later wait-type entries were not read.
- Pages were read through a summarizing extractor; "no change found" on a very long page is weaker than on a short one.
- The `.sql` scripts, `scripts/check_versions.py` and the `sql2019`, `sql2022` and `sql2025` folders were not edited, run or re-verified in this pass.
- Pages named in the porting guides but not re-fetched on 2026-11-27: `deprecated-database-engine-features-in-sql-server-2025`, `sys-databases`, `sys-vector-indexes`, `linked-servers-database-engine`, `optimized-locking`, `sys-sql-logins`, `sys-dm-os-sys-info`, `sys.dm_exec_requests`, `sys.dm_os_waiting_tasks`. Their claims stand as the guides state them and carry the 2026-11-16 check date.

### Claims not adopted

- **CU32 on the lifecycle page.** The 2019 page lists no update; the CU32 (15.0.4430.1) statement in `sql2019-porting.md` is an author note, not to be quoted.
- **Hash wait names on the 2025 engine.** The wait-stats page ties `HTBUILD_AGG`, `HTBUILD_JOIN`, `HTDELETE_AGG`, `HTDELETE_JOIN` to Azure SQL, Synapse and Managed Instance policies and keeps unsuffixed types for on-premises. That the SQL Server 2025 engine splits them is not stated; the earlier claim was weakened.
- **Windows Server 2025 support** for SQL Server 2025: not on any page read; removed from the 2025 guide.
- **Password hash leading byte `0x03` and the RFC2898 label:** What's New 2025 only says PBKDF2 is the default; the `sys.sql_logins` page was not re-fetched.
- **ZSTD recorded in `backupset`.** The `backupset` page lists compression algorithm only as introduced in 2022 with default `MS_XPRESS`; it does not say ZSTD appears. Unconfirmed.
- **`xml_deadlock_report` event name.** The `system_health` page says deadlock graphs are collected but does not name the event. Unconfirmed on every version.
- **Query Store on secondary replicas in 2022.** What's New 2022 still lists it; the Query Store page applies it to 2025. Treat 2025 as documented.
- **Plan changes under compatibility level 170** (optional parameters, estimator): author's reading, not re-checked against the 160-to-170 differences table.
- **Latency and VLF thresholds.** Only the "above 100 VLFs" illustration is Microsoft's. Disk-latency rules of thumb and the 5 and 30 percent fragmentation bands are convention; the physical-stats page was not read.
- **Missing-index rank formula.** The script divides impact by 100; the Microsoft example does not. Only the scale differs, not the order.
- **`backup_status.sql` and copy-only fulls.** Observed in the script text (author's reading), not a documentation claim; caveat kept in `SKILL.md`.
- **Real-instance evidence.** The 11 scripts run on a 17.0.4065.4 instance come from the author's own test notes in `sql2025-porting.md`; not checked here. 2019 and 2022 pack behavior was not run either.
- **Blocking.** No script reads live blocking; the guidance comes from the wait-stats page only.

## Origin 2: audit method (Mode B, formerly sql-server-audit)

Every URL below was checked during skill authoring (2026-11-24) and re-fetched in the rebuild on 2026-11-27.

Retrieved with WebFetch (Firecrawl had no credits). All Microsoft Learn paths start with `https://learn.microsoft.com/en-us/sql/` and were read for `?view=sql-server-ver17`; the page date is the `ms.date` front matter. "200 OK" means content was returned. A page read in part is noted. Nothing was copied, only restated in own words.

| Source | Retrieved status | What it contributed |
|---|---|---|
| [BrentOzarULTD/SQL-Server-First-Responder-Kit](https://github.com/BrentOzarULTD/SQL-Server-First-Responder-Kit) (README) | 200 OK (2026-11-27); first 100000 of 104871 characters read | Priority 1-49 means act now; the main check skips user-database checks above 50 databases unless a "bring the pain" switch is set; real-time sample default 5 s and a since-startup switch; index procedure modes 0-4; session killer read-only unless its execute switch is Y; the update procedure runs code fetched from GitHub (pin a release tag; it needs SQL Server 2025 or Azure SQL DB); platform support; one-time permission grant; MIT license |
| [ola.hallengren.com — backup](https://ola.hallengren.com/sql-server-backup.html) | 200 OK (2026-11-27) | Verify off by default; checksum and compression follow instance settings; no cleanup unless a time is set, then only after success; log backups newer than the last full or differential are kept; change-backup-type off; copy-only off |
| [ola.hallengren.com — index and statistics maintenance](https://ola.hallengren.com/sql-server-index-and-statistics-maintenance.html) | 200 OK (2026-11-27) | Defaults 5% and 30% fragmentation and 1000 minimum pages, attributed by the page to vendor guidance; statistics update off by default |
| [ola.hallengren.com — integrity check](https://ola.hallengren.com/sql-server-integrity-check.html) | 200 OK (2026-11-27) | Execute defaults to Y, N only prints the commands; default command is the full check; physical-only and extended-logical options are exclusive; time limit |
| [sqlskills.com — Wait statistics, or please tell me where it hurts](https://www.sqlskills.com/blogs/paul/wait-statistics-or-please-tell-me-where-it-hurts/) | 200 OK (2026-11-27); first 100000 of 122259 characters read | Waits-and-queues method, signal versus resource time, benign-wait filtering, no universal threshold, persist snapshots over time |
| [sqlskills.com — Wait types library](https://www.sqlskills.com/help/waits/) | 200 OK (2026-11-27); first 100000 of 123323 characters read | Library exists and covers 2005 to 2025; usage terms forbid republishing, so nothing was copied |
| [sqlskills.com — Backup myths (30 of 30)](https://www.sqlskills.com/blogs/paul/a-sql-server-dba-myth-a-day-3030-backup-myths/) | 200 OK (2026-11-27) | The 30 backup myths and corrections (restore proof, log clearing, chain, cumulative differentials, checksum, retention, system databases, plan restore first) |
| [sqlskills.com — BACKUP WITH CHECKSUM does not replace CHECKDB (27 of 30)](https://www.sqlskills.com/blogs/paul/a-sql-server-dba-myth-a-day-2730-use-backup-with-checksum-to-replace-dbcc-checkdb/) | 200 OK (2026-11-27) | Three reasons: pages without checksums after old upgrades, infrequent or partial coverage, corruption in memory before the write |
| [sqlskills.com — Why you should not shrink your data files](https://www.sqlskills.com/blogs/paul/why-you-should-not-shrink-your-data-files/) | 200 OK (2026-11-27) | Fragmentation example (about 0.4% to 99.3%), cost, exceptions, new-filegroup alternative |
| [sqlskills.com — tempdb configuration survey results and advice](https://www.sqlskills.com/blogs/paul/tempdb-configuration-survey-results-and-advice/) | 200 OK (2026-11-27) | Just over half of 600+ systems use one file; equal sizes; check file latency and avoidable use first; per-core ratio only linked |
| `database-engine/configure-windows/server-memory-server-configuration-options` | 200 OK (2026-11-27); page dated 2025-08-26 | Upper limit recommended in all versions; quick figure 75% of memory not used by others; buffer pool only; starting formula; setup suggests a value on Windows since 2019; min essential on virtual machines; min near max discouraged; locked pages need an upper limit |
| `database-engine/configure-windows/configure-the-max-degree-of-parallelism-server-configuration-option` | 200 OK (2026-11-27); page dated 2025-08-26 | NUMA table for 2016 and later, 0 not recommended (up to 64 processors), setup recommendation since 2019, overrides, effect on consistency checks |
| `t-sql/database-console-commands/dbcc-checkdb-transact-sql` | 200 OK (2026-11-27); page dated 2026-07-10 | What the full check covers; physical-only recommended for frequent use plus a periodic full run, and it skips column-value and FILESTREAM checks; repair as last resort, restore first; disabled indexes not examined |
| `relational-databases/backup-restore/back-up-and-restore-of-sql-server-databases` | 200 OK (2026-11-27); page dated 2026-08-27 | Testing is required, restore then run the consistency check; separate storage; encrypt backups; verify options; untrusted-backup risk and auditing of backup events |
| `relational-databases/indexes/reorganize-and-rebuild-indexes` | 200 OK (2026-11-27); page dated 2026-10-27 | No fixed thresholds; page density often matters more; rebuild updates statistics with a full scan except partitioned or resumable builds; reorganize does not update statistics; offline rebuild can repair a nonclustered index; small indexes; fill factor; measure with Query Store |
| `relational-databases/security/sql-server-security-best-practices` | 200 OK (2026-11-27); page dated 2026-05-07 | Least privilege, group-based access, control-server grant instead of sysadmin (sysadmin ignores deny), no command-shell procedures, surface area, file encryption needs certificates, Always Encrypted over masking, server-level audit, strict encryption from 2022, backups separate from a common administrator |
| `t-sql/statements/alter-database-transact-sql-set-options` | 200 OK (2026-11-27); page date not read; first 100000 of 271606 characters read (page-verify, auto-shrink, auto-close) | Page verify default is checksum and upgraded databases keep the old setting; auto-shrink not recommended; auto-close effects |
| `database-engine/availability-groups/windows/overview-of-always-on-availability-groups-sql-server` | 200 OK (2026-11-27); page dated 2026-01-26 | Secondaries are not backups; failover is not caused by database-level problems; the backup preference is not enforced for ad hoc backups |
| `relational-databases/performance/best-practice-with-the-query-store` | 200 OK (2026-11-27); page dated 2026-01-26 | Regressed-queries and top-consumers views for before and after comparison |

### Reading limits

- First Responder Kit README, the wait-statistics post and the waits library were cut short as noted; later sections were not read.
- Hallengren pages were read for the three procedures named only; sibling procedures' execute switches were not read.
- The Learn security section on auditing, TDE and vulnerability assessment beyond the best-practices summary was not read; lifecycle dates come from `the script pack (Mode A)` and were not re-checked here.
- The collector scripts of `the script pack (Mode A)` named in the areas files were not opened, edited or run in this rebuild.

### Claims not adopted as fact

- A page life expectancy target, NOLOCK guidance, local variables as a parameter-sniffing fix, implicit-conversion rules, and a cost-threshold number: no fetched source settled them.
- "One tempdb file per core is a myth": the survey post only links to that entry (unread); the audit judges tempdb by contention evidence. The survey's roughly 15 ms latency cue was not adopted as a threshold.
- The severity of a missing page-verify checksum setting and of an unbacked-up data-at-rest encryption certificate are this skill's own judgment (the second inferred from the vendor statement that protected files cannot be read without the certificates).
- The severity scale, confidence levels, evidence ledger and deliverable template are this skill's own convention.

### Provenance note

Method ideas on evidence before opinion, severity with confidence and read-only defaults were prompted by a third-party skill read for ideas, no text reused. The collectors are the ones already in `the script pack (Mode A)`.
