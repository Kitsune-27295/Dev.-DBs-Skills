# Trigger evals: sql-server-diagnostics (Mode A scripts and Mode B signed audit)

> **Scored run, 2026-12-01 (single blind pass).** A haiku-class router saw only the 112 name+description lines and the anonymized prompts of all 15 merged skills. Should-trigger passed 7/8; should-not-trigger passed 3/3 (a pass means the skill was, or was not, among the up to 3 skills chosen). Labels were derived from each case's `Expected` text; a few cases are mislabeled near-misses or sit between two skills, so read misses against the case, not as defects by default. One run per prompt, no train/validation split yet.

Last verified 2026-12-01. Run in a fresh context, about 3 times each; a prompt passes at a trigger rate above 0.5.

## Should trigger

1. "Run a health check on our SQL Server 2022 instance and tell me what looks risky." Expected: `sql-server-diagnostics`.
2. "Top waits show PAGEIOLATCH_SH and LCK_M_X, how do I read that?" Expected: `sql-server-diagnostics` (waits reference).
3. "We are moving from SQL Server 2019 to 2025: which of these DMV queries break?" Expected: `sql-server-diagnostics` (porting guides).

## Should trigger: Mode B (signed audit)

1. "Audit our production SQL Server before the renewal and give me a report I can hand to the CIO."
2. "Here is sp_Blitz output from a customer. Which findings are real, and how bad are they?"
3. "I collected these DMV results; turn them into a ranked remediation plan, with severity and confidence."

## Near-misses between the two modes (both stay here)

1. "Run the wait-stats script and tell me what it means." -> Mode A, report with the same severity/confidence scale, no sign-off.
2. "Is this instance healthy? Sign off." -> Mode B: run Mode A scripts first, then judge, rate and sign.

## Near-misses (should not trigger)

1. "Audit my app's database across exposure, backups, cost and migrations." Expected: `database-audit`.
2. "This Postgres query is slow, add the right index." Expected: `query-performance` or `postgres-diagnostics`.
3. "Prove our backups really restore into a scratch database." Expected: `database-audit` (restore drill).
