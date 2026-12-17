# Trigger evals

> **Scored run, 2026-12-10 (merged skill; covers all three engines).** A haiku router saw only the 77 name+description lines; 12 prompts (5 should-trigger here across Postgres, SQL Server and SQLite, 3 for `database-audit`, 4 other neighbours), shuffled differently in each of 3 runs, pass above 0.5: 12 of 12 passed, every run unanimous. The prompts were written by the same author as the description, so the score is likely optimistic. No with-skill vs baseline output eval was run; the scripts were last run by their original author (see each `sources.md`), not re-run here.


Last verified 2026-11-27. Hand-written prompts, not a measured run.

Should trigger `database-diagnostics`:

1. "Run a health check on our Postgres 17 primary and tell me what looks risky."
2. "Replication lag keeps growing and disk is filling on the primary: which slot is holding WAL?"
3. "Which indexes on this Postgres 16 database look unused, duplicate or invalid?"

Near misses (expected owner in brackets):

1. "This one orders query takes 3 s, read its plan and fix it." [`database-audit`]
2. "Audit our app's database for exposure, backups and schema constraints." [`database-audit`]
3. "Health check for our SQL Server 2022 instance." [`database-diagnostics`]
