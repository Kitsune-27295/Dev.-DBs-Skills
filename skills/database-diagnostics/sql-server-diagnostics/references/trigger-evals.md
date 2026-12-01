# Trigger evals: sql-server-diagnostics (Mode A scripts and Mode B signed audit)

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 8/8 (train 5/5, validation 3/3); should-not-trigger 3/3 (train 2/2, validation 1/1). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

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
