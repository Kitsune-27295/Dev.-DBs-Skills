# Area 6: Migrations and environments

Two rules: every schema change is a numbered file in the repository, and a command run on a laptop can never reach production data. The lesson's cautionary case is an AI coding agent that deleted a production database (the SaaStr founder's account as reported by The Register; Replit's side is unreported in the article). Sources: [sources.md](sources.md).

## 1. Steps (report first)

1. **How does the schema change today?** Name the migration tool (Prisma, Alembic, Flyway, Knex, Rails, plain SQL) or say there is none (then propose the simplest one for the stack), and how many changes were made by hand in a console. Done when each is named.
2. **Environments.** Which databases exist (development, staging, production), which **environment variable** points the app at each, and whether any two share a database or a credential. Find every place a connection string is chosen.
3. **Drift.** Compare the live schema with what the migration files produce, using the tool's drift or diff command on a copy (Prisma's `migrate dev` detects drift with a shadow database; `migrate deploy` does not). Report every difference.
4. **Baseline.** If there is no history, create a baseline migration from the current schema, numbered first, and mark it as already applied on existing databases (Prisma: `migrate diff` to generate it, `migrate resolve --applied` to record it). If history exists but drifted, write a migration that brings the files level with the live schema without losing data. Later changes are numbered files, one change each.
5. **Least privilege.** The user the running app connects with gets only the `grant` it needs (select, insert, update, delete on its tables), never ownership: in PostgreSQL the right to alter or drop an object comes with owning it and cannot be granted. Migrations run under a separate, owner-level credential used only by the migration step.
6. **Guard production.** Propose a check so destructive commands refuse to run when the target is production (a required confirmation, a different variable name, a read-only default). The generic destructive-action gate is `principle-make-operations-idempotent`.

## 2. Rules

- **Default to the development** database in every script and example; production needs an explicit, separate step.
- Never run a migration against production yourself: hand the owner the command and its expected effect; the owner runs it.
- A migration already applied is never edited; add a new one (Flyway's docs give the same advice once a migration reached a permanent environment; Prisma warns about modified applied migrations).
- Verify schema-history parity in CI on a throwaway database: a fresh install must produce the same normalized catalog declarations (`sqlite_master` / `pg_catalog`) as stepping through every recorded migration, catching retroactive edits to shipped migrations.
- Any migration that alters an existing large table (backfill, rebuild, new index or trigger) requires a measured runtime benchmark on representative volume before merge.
- Never drop a column, index or table that exists only in the live database without the owner's OK.
- Show the plan and the environment table before creating or changing files.
- Objects the ORM cannot express (checks, filtered indexes, denies) are reconciled in SQL and verified from the catalog after a table rebuild; never verify a change against a shared database unless asked, and refuse push or reset commands there (see the ORM-gaps reference).
- Backups are [area-backups.md](area-backups.md); tests of migrations use a throwaway database, see `tdd`.
