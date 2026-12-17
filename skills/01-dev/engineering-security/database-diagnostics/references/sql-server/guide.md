# SQL Server diagnostics and audit (2019, 2022, 2025)

Shared rules (version first, read-only, counters in context, zero rows is not healthy, output stays local) are in `SKILL.md`. This page holds the SQL Server specifics and the signed-audit mode. Thirty `SELECT`-only scripts live in `sql2022/` (the baseline); 2019 runs them unchanged and `sql2025/` holds the two files that differ. Sources and statuses: [sources.md](sources.md).

| Task | Mode |
|---|---|
| "Run a health check", "what do waits, VLFs, missing indexes say", moving between versions | A (health check) |
| "Audit this server and sign off", "judge this sp_Blitz output", "turn these DMV results into a plan" | B (signed audit) |

## Mode A: run the scripts

1. **Version first.** Run `sql2022/identity/server_identity.sql` (or read `SERVERPROPERTY('ProductMajorVersion')`): 15 is 2019, 16 is 2022, 17 is 2025. Read the porting guide once ([2019](sql2019-porting.md), [2025](sql2025-porting.md)): permissions and defaults differ, and on 2025 swap in the two files of `sql2025/`.
2. **Choose scripts for the question** from [sql2022/README.md](sql2022/README.md) (area, what it answers, cost). A full health check runs every *light* script; *medium* and *heavy* only with the owner's OK.
3. **Permission:** 2019 needs `VIEW SERVER STATE`; 2022 and 2025 need `VIEW SERVER PERFORMANCE STATE` (or `VIEW SERVER SECURITY STATE` for `dm_server_services`).
4. **Counters:** waits, I/O, missing and unused indexes and top queries accumulate since the last restart or plan creation: compare with `sqlStartTime`. Fragmentation bands (reorganize 5-30%, rebuild above 30%) are convention, not a Microsoft rule.
5. **Run status:** 2022 is the baseline; 2025 ran in part on a real instance (11 scripts, listed in its guide); 2019 was checked against documentation only. `backup_status.sql` does not filter `is_copy_only`, so a copy-only full can show as the last full: check that column before reporting restore points.

## Mode B: the signed audit

1. **Scope and business inputs:** instance and databases in scope, production or not, platform, RPO and RTO per tier, maintenance windows, known pain, compliance scope. Missing facts become written assumptions ([instance, backups and integrity](audit-areas-instance-and-recovery.md) section 0).
2. **Context before judgment:** version, edition, platform, uptime, availability-group role, workload (`identity/server_identity.sql` first).
3. **Collect read-only evidence** with Mode A scripts, light first. Reading output of a First Responder Kit or Ola Hallengren install that is already there is allowed (`jobs/dba_tools.sql` says); installing anything on the audited server is a change, not an audit step.
4. **Judge each area** with the audit-area references and reject the rules of thumb in [common myths](common-myths-debunked.md).
5. **One finding per issue** in the [deliverable template](audit-deliverable-template.md): evidence, impact, severity, confidence, proposed change, risk, rollback, verification. Report what is healthy and what was not checked.
6. **Prioritize** by risk removed per effort (now, next window, backlog). Every change is a script marked `-- PROPOSED CHANGE (review before running)` with prerequisites, risk, rollback and a verification query; a human decides and runs it.

Reject on sight: a verdict with no evidence row; a metric with no window; "no rows, so it is fine"; a fix executed "because it is safe"; a fixed threshold used as a verdict without workload evidence; confidence from a backup job that reports success but was never restored; consistency-checker repair options before a restore was considered. Every claim cites the collector and the row or value; numbers come from results, the owner or labeled assumptions, never memory; each recommendation is checked against version, edition and platform. Full rules: [evidence-and-safety-rules.md](evidence-and-safety-rules.md).

**Severity** (business impact): CRITICAL (data loss or unrecoverability now, active corruption, open door to full compromise; e.g. no restorable backup inside the RPO, suspect pages); HIGH (likely outage, exposure or major slowdown; e.g. FULL recovery with no log backups, public login with sysadmin); MEDIUM (real risk or waste, next window; e.g. no tested restore); LOW (hygiene); INFO (context, positives). Lower a level for a named compensating control; raise it when findings combine into a worse path.

**Confidence:** `verified` (the row proves it, window known), `likely` (fits, a plausible alternative exists; name it), `heuristic` (rule of thumb, no workload evidence), `needs-confirmation` (depends on a business fact or a check you could not run). They are independent: a `needs-confirmation` CRITICAL is still reported first with the one question that settles it. Mode A reports use the same two scales.

Heavy diagnostics (detailed physical index stats, wide index analysis, large event files, `CHECKDB`) need consent and a quiet window. To change a script, edit `sql2022/` (and the `sql2025/` copy if it has one) and name the difference in the porting guide.

## Deep references

- [sql2022/README.md](sql2022/README.md) - index of the 30 scripts and cost class. Read in Mode A step 2.
- [sql2019-porting.md](sql2019-porting.md), [sql2025-porting.md](sql2025-porting.md) - read before running the pack on 15.x or 17.x.
- [version-differences-2019-2022-2025.md](version-differences-2019-2022-2025.md) - read to cross-check porting guides and lifecycle dates.
- [wait-stats-and-blocking-interpretation.md](wait-stats-and-blocking-interpretation.md) - read when interpreting waits, latency, counters or deadlocks.
- [index-dmvs-and-reset-semantics.md](index-dmvs-and-reset-semantics.md) - read before reporting missing or unused indexes.
- [query-store-and-plan-regression.md](query-store-and-plan-regression.md) - read when cached top queries are not enough or plans regress.
- [backup-log-and-recovery-health.md](backup-log-and-recovery-health.md) - read when judging backup history, VLF counts or last CHECKDB.
- [audit-areas-instance-and-recovery.md](audit-areas-instance-and-recovery.md), [audit-areas-performance-security-ha.md](audit-areas-performance-security-ha.md) - Mode B: collectors and judgment per area.
- [common-myths-debunked.md](common-myths-debunked.md), [audit-deliverable-template.md](audit-deliverable-template.md), [evidence-and-safety-rules.md](evidence-and-safety-rules.md) - Mode B: myths, findings template, evidence rules.
- [sources.md](sources.md) and [trigger-evals.md](trigger-evals.md) - provenance; description tuning.
