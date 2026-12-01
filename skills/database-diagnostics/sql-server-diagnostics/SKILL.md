---
name: sql-server-diagnostics
description: "Diagnose or audit a SQL Server instance in two modes. Mode A runs ready, read-only health-check scripts (30 per version, 31 on 2025; folders for 2019, 2022, 2025) covering configuration, backups, VLFs, tempdb, memory, I/O, waits, top queries, indexes, deadlocks, availability, Agent jobs and logins, and reads the output with its reset and version caveats. Mode B is the signed audit: evidence before opinion, one finding per issue with severity and confidence, myths rejected, unchecked areas as gaps, ranked plan of proposed (never run) fixes. 2022 is the baseline, 2019 was checked against documentation only, 2025 was partly run. Not for app-level database audits or restore drills (use `database-audit`), generic query tuning (use `database-audit`) or PostgreSQL (use `postgres-diagnostics`). Use when asked to check, audit, sign off or upgrade a SQL Server, mentions DMVs, wait stats, page life expectancy, missing indexes, backup gaps, VLFs, sp_Blitz output, or a ranked remediation plan."
---

# SQL Server diagnostics and audit (2019, 2022 and 2025)

One idea: **one read-only script per question, run against the right version folder, read with the counter reset in mind; and when a verdict must be signed, every claim is a row of evidence with a severity, a confidence and a safe next step.** Thirty `SELECT`-only scripts per version live in `references/sql2019/`, `sql2022/`, `sql2025/` (31 on 2025). They change nothing, so the risks are load and exposure of what they print. Sources and statuses: [references/sources.md](references/sources.md).

Boundaries: application-level database fundamentals (exposure, backups, schema, cost, migrations, performance) and restore drills belong to `database-audit`; `database-audit` is the generic version of the index and query scripts; generic safety around any fix is `fundamentals-audit`.

## Use-case table

| Task / symptom | Mode and block |
|---|---|
| "Run a health check", "what do waits / VLFs / missing indexes say" | Mode A (section 1) |
| Moving between 2019, 2022, 2025 | Mode A + porting guides |
| "Audit this server and sign off", "judge this sp_Blitz output", "turn these DMV results into a plan" | Mode B (section 2) |
| Rating anything | Section 3 (one scale, both modes) |

## 1. Mode A: run the scripts

1. **Pick the version first.** Run `references/sql2022/identity/server_identity.sql` (or read `SERVERPROPERTY('ProductMajorVersion')`): 15 is 2019, 16 is 2022, 17 is 2025. Use that version's folder and read its guide once (`references/sql2019-porting.md`, `references/sql2025-porting.md`): permissions and defaults differ.
2. **Choose scripts for the question** from the table in `references/sql2022/README.md` (area, what it answers, cost). A full health check runs every *light* script; *medium* and *heavy* only with the owner's OK.
3. **Run one script at a time**, with a login holding that version's permission (2019: `VIEW SERVER STATE`; 2022 and 2025: `VIEW SERVER PERFORMANCE STATE`). Keep each result next to the script name.
4. **Read counters in context.** Waits, I/O, missing and unused indexes and top queries accumulate since the last restart (or plan creation): compare with `sqlStartTime` before judging. Fragmentation bands (reorganize 5-30%, rebuild above 30%) are convention, not a Microsoft rule, and advice rather than an order.
5. **Report** per area: what the result says, what it does not prove, severity and confidence (section 3) and the next check. A script that returns nothing is "nothing found", never "healthy".

Run status differs by folder: 2025 ran in part on a real instance (11 scripts, listed in its guide), 2019 was only checked against documentation, 2022 is the baseline. Say "not run on <version>" for anything not covered. `backup_status.sql` does not filter `is_copy_only`, so a copy-only full can show as the last full: check that column before reporting restore points. To change a script, edit it in every version folder where it exists, name the difference in the porting guide's "differs" or "changes" section, and run `python scripts/check_versions.py references sql20 references/sql2019-porting.md references/sql2025-porting.md`.

## 2. Mode B: the signed audit

1. **Scope and business inputs.** Ask for instance and databases in scope, production or not, platform (box, Linux, VM, managed), RPO and RTO per database or tier, maintenance windows, known pain, compliance scope. These are the owner's facts; when missing, write the assumption used ([instance, backups and integrity](references/audit-areas-instance-and-recovery.md) section 0).
2. **Context before judgment.** Version, edition, platform, uptime (`sqlStartTime`), AG role, workload type: run `identity/server_identity.sql` first.
3. **Collect read-only evidence** with Mode A scripts per area, one at a time, light first. If the First Responder Kit or Ola Hallengren's solution is already installed (`jobs/dba_tools.sql` says), reading its output is allowed; installing anything on the audited server is a change, not an audit step.
4. **Judge each area** with the rules in the audit-area references and reject the myths in [common myths](references/common-myths-debunked.md).
5. **Write findings**, one issue each, in the [deliverable template](references/audit-deliverable-template.md): evidence, impact, severity, confidence, proposed change, risk, rollback, verification.
6. **Report positives and gaps.** Say what is healthy (so nobody touches it) and what was not checked and why.
7. **Prioritize** by risk removed per effort: now, next change window, backlog. Every change stays a proposal.
8. **Self-check** with the checklist below.

Evidence rules: every finding cites the collector name and the row or value, counters carry their window; numbers come from results, the owner, or are labeled assumptions, never memory; check each recommendation against version, edition and platform (online rebuild is an edition feature; managed services hide instance settings); query text and names can hold personal data, so summarize or mask. Full rules: [evidence and safety](references/evidence-and-safety-rules.md).

Reject on sight: a verdict with no evidence row; a metric with no window; "no rows returned, so it is fine"; a fix executed "because it is safe"; a fixed threshold (percentage, counter value, ratio) used as a verdict without workload evidence; confidence from a backup job that reports success but was never restored; consistency-checker repair options proposed before a restore was considered.

## 3. One scale for both modes

**Severity** (business impact, not interest):

| Level | Meaning | Examples |
|---|---|---|
| CRITICAL | Data loss or unrecoverability now, active corruption, open door to full compromise | No restorable backup inside the RPO, suspect pages, CHECKDB errors, encryption certificate never backed up |
| HIGH | Likely outage, exposure or major slowdown in normal operation | FULL recovery with no log backups, public login with sysadmin, log disk nearly full |
| MEDIUM | Real risk or waste; fix in the next change window | No tested restore, CHECKDB older than target, unbounded `max server memory` |
| LOW | Hygiene, small impact | Naming, unused index on a small table, inconsistent file growth |
| INFO | Context, positives, items for human confirmation | Version and lifecycle dates, a healthy area |

Lower a level when a compensating control exists and name it; raise it when findings combine into a worse path (an over-privileged login that also owns a trusted database).

**Confidence** (how solid the evidence is): `verified` (the result proves it, you can quote the row, the counter window is known); `likely` (fits, but a plausible alternative exists; name it); `heuristic` (rule of thumb, no workload evidence yet); `needs-confirmation` (depends on a business fact or a check you could not run).

Severity and confidence are separate: a `needs-confirmation` CRITICAL is still reported first, with the one question or check that settles it. This replaces the earlier "risk (high, medium, low)" wording of the script pack, so a Mode A report and a Mode B audit rate identically.

## 4. Read-only guardrails (both modes)

- Production is queried only after the owner approves the list; hand over the command when you cannot run it.
- Run only `SELECT`-style collectors. Never `sp_configure` with a value, `ALTER`, `DBCC` repair, `KILL`, index maintenance or rebuild, `UPDATE STATISTICS`, plan forcing, cache clearing, counter resets, or creating objects for tool output on a server the owner did not name disposable.
- Heavy diagnostics (detailed physical index stats, wide index analysis, large event files, `CHECKDB`) need consent and a quiet window.
- Output holds host names, accounts and query text: keep it in the report, do not paste it to external services. Secrets never go on a command line, in a report or in chat.
- Remediation is a script marked `-- PROPOSED CHANGE (review before running)` with prerequisites, risk, rollback and a verification query; a human decides and runs it.

## Quick Decision Checklist

- [ ] Version identified first; matching script folder and porting guide chosen.
- [ ] Scripts chosen for the question; medium and heavy only with the owner's OK; one at a time, right permission.
- [ ] Counters compared with `sqlStartTime` before judging.
- [ ] Empty output reported as "nothing found", never "healthy"; "not run on <version>" stated where true.
- [ ] Each finding: evidence, window, severity, confidence (same scale in both modes); critical and high ones explain the mechanism in a sentence.
- [ ] Mode B: scope and business inputs (or assumptions), positives, coverage gaps, no myth used as a reason.
- [ ] Every fix is a PROPOSED CHANGE script valid for the target version and not executed; plan ordered by risk removed per effort.
- [ ] Sensitive values masked; output kept out of external services.

## Deep references

- [references/sql2022/README.md](references/sql2022/README.md): index of the 30 scripts and cost class. Read in Mode A step 2.
- [references/sql2019-porting.md](references/sql2019-porting.md): what changes on 2019. Read before running the pack on 15.x.
- [references/sql2025-porting.md](references/sql2025-porting.md): what changes on 2025. Read before running the pack on 17.x.
- [references/wait-stats-and-blocking-interpretation.md](references/wait-stats-and-blocking-interpretation.md): read when interpreting waits, latency, counters or deadlocks.
- [references/index-dmvs-and-reset-semantics.md](references/index-dmvs-and-reset-semantics.md): read before reporting missing or unused indexes.
- [references/query-store-and-plan-regression.md](references/query-store-and-plan-regression.md): read when cached top queries are not enough or plans regress.
- [references/backup-log-and-recovery-health.md](references/backup-log-and-recovery-health.md): read when judging backup history, VLF counts or last CHECKDB.
- [references/version-differences-2019-2022-2025.md](references/version-differences-2019-2022-2025.md): read to cross-check porting guides and lifecycle dates.
- [references/audit-areas-instance-and-recovery.md](references/audit-areas-instance-and-recovery.md): Mode B; read when choosing collectors and judging configuration, backups, restores and CHECKDB.
- [references/audit-areas-performance-security-ha.md](references/audit-areas-performance-security-ha.md): Mode B; read when judging indexes, waits, security and availability groups.
- [references/common-myths-debunked.md](references/common-myths-debunked.md): Mode B; read before accepting any rule of thumb as a finding.
- [references/audit-deliverable-template.md](references/audit-deliverable-template.md): Mode B; read when writing findings, summary and plan.
- [references/evidence-and-safety-rules.md](references/evidence-and-safety-rules.md): Mode B; read before connecting, handling output or reviewing pasted tool output.
- [references/trigger-evals.md](references/trigger-evals.md): read when tuning the description.
- [references/sources.md](references/sources.md): URL statuses, reading limits, claims not adopted.
