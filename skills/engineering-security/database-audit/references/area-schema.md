# Area 5: Schema and constraints

Application code has bugs; a constraint does not forget. The goal is that the database refuses bad data even when the code is wrong. Index side of foreign keys: [missing-foreign-key-index.md](missing-foreign-key-index.md) (single owner). Sources: [sources.md](sources.md).

## 1. Steps (report first)

1. **List every table with its columns, types and constraints.** Done when each table shows its primary key, foreign keys, and which columns are `not null`, `unique` or checked. Flag text columns that hold numbers or dates, and data copied across tables that should live in one place.
2. **Money.** Any price, balance or total stored as `float` or `double` is a finding (this skill's own guidance: floats cannot hold decimal fractions exactly; the PostgreSQL wiki does not discuss `float`). The wiki calls the `money` type a poor fit (no fractional cents, rounding, meaning tied to the `lc_monetary` setting) and prefers `numeric`, with the currency in an adjacent column. Integer **cents** is the common alternative; the wiki mentions integer only as a rare option.
3. **Time.** A `timestamp` without zone where the moment matters is a finding: use `timestamptz`. The wiki allows plain `timestamp` only for values handled abstractly, with no date arithmetic, and not for UTC values.
4. **Missing rules.** Read the validations in the code (front end and back end) and write the equivalent constraint for each. Then, for each relation without a **foreign key**, each column that should be `not null`, each natural identifier (email, slug, external id) without `unique`, and each value with a valid range or set without a `check`, write the constraint you would add. **One per subject** tables (one profile per user) need a unique key on the subject.
5. **Count the damage first.** Before proposing a constraint, run a read-only `count` query for the rows that already break it (orphans, duplicates, nulls, out-of-range), on a recent restored copy, or hand the read-only query to the owner. Report the number. `unique` and primary keys need clean rows first. `NOT VALID` skips the scan of existing rows for a foreign key or check, and in the current PostgreSQL 19 docs for `not null` too (check your version); `VALIDATE CONSTRAINT` runs later under a lighter lock. Renames and retypes with no downtime go in stages: add the new column, backfill, switch callers, then drop the old one (`principle-migrate-callers-then-delete-legacy-apis`).
6. **Propose migrations**, one rule per migration, each with a way back (the reverse statement) and a plan for the rows that already break the rule (fix, or quarantine and ask). Never delete data to make a constraint pass; the owner decides.

## 2. Rules

- Nothing runs against production: you hand over the SQL and the counts.
- Tests on a real test database prove a bad insert is rejected; see `tdd`.
- Renaming or dropping columns is a different change; keep this one to adding rules.
