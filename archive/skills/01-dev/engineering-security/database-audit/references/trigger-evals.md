# Trigger evals: database-audit

> **Scored run, 2026-12-10 (restored skill).** A haiku router saw only the 76 name+description lines; 14 prompts (6 should-trigger here, 3 should-trigger `interrogate`, 5 neighbours), shuffled differently in each of 3 runs, pass above 0.5. 12 of 14 passed; all 6 prompts for this skill passed except the schema one (first scoring: routed to `principle-model-the-domain` 3 of 3 because that description listed the database audit; fixed by removing the overlap from that description; re-scored the same day on the merged pack: 13 of 14, all 6 prompts for this skill and the 3 for `interrogate` pass, the schema prompt now routes here 3 of 3). The rename-with-zero-downtime prompt went to `blast-radius` in 2 of 3 runs: a boundary case with `principle-migrate-callers-then-delete-legacy-apis`, not a defect here. The older 112-skill run below is historical.
> Historical: scored run 2026-12-01 (3 runs, train/validation, 112 roster): should-trigger 29/39, should-not-trigger 7/8; no description tuned against those cases.

Last verified 2026-11-27 (mental test against the description; not run in a host).

Contents: should trigger (router, by area), near-misses (inherited, between merged areas), output evals (RLS policy performance, index types, data access patterns).

## Should trigger (router and whole audit)
1. "Launch is next week. Can you X-ray my Supabase app's database and tell me what to fix first?" -> `database-audit`
2. "We keep orders and payments in Firestore. Stay, or move to Postgres?" -> `database-audit` (choice note, no migration)
3. "Write a DB-AUDIT report for this repo: backups, constraints, migrations, slow queries." -> `database-audit`

## Should trigger by area

### Area 1: exposure
1. "We launch Friday on Supabase. Can strangers read our tables with the anon key?"
2. "Is port 5432 on my VPS open to the world? Check pg_hba.conf and the firewall."
3. "Did I ever commit the service key to git? List what to rotate."

### Area 2: backups
1. "We back up Postgres every night to the same VPS. Is that enough? Nobody has restored it."
2. "Write a daily pg_dump script and a test that restores it and compares row counts."
3. "Our managed database says backups are on. How do I know they work before the migration?"

### Area 3: cost
1. "We launch on Firestore next week. Will the bill explode if we get ten times the users?"
2. "My Firebase bill tripled; find the reads inside loops and listeners."
3. "Set a spending limit that actually stops the app from running up a bill."

### Area 5: schema
1. "Customers keep ending up with two profiles and some orders point to users that no longer exist. Fix the schema." -> schema block
2. "Review my Prisma-generated Postgres tables: prices are Float and created_at has no timezone." -> schema block
3. "Design the tables for invoices and payments so bad data can't get in." -> schema block

### Area 6: migrations
1. "I've been adding columns through the Supabase dashboard and now staging and prod differ. Put this under version control." -> migrations block
2. "Cursor keeps running prisma commands against the same DATABASE_URL we use live. Separate dev from prod." -> migrations block
3. "We have an old Postgres with no migration history; set up Alembic with a baseline." -> migrations block

### Area 7: query performance
1. "My orders list takes 4 seconds now that the table has 5 million rows. Find out why." (plan reading, index)
2. "Page 800 of our paginated feed is very slow, page 1 is fine." (offset to keyset)
3. "Review these ten SQL queries before launch and tell me which indexes are missing, including foreign keys."

## Near-misses inherited from the members (those marked "block" now resolve inside this skill)

1. "Audit my app for missing tests, race conditions and prices computed in the browser." -> `interrogate`
3. "The orders list takes 4 seconds; find the right index." -> query-performance block (this skill)
4. "The price and the discount are computed in the React app; move them to the server." Expected: `interrogate`.
5. "Review how our RLS policies isolate tenants, including joins and views." Expected: `interrogate`.
6. "Prove that last night's backup restores." Expected: backups block (this skill).
7. "I am about to run DROP TABLE on production; show me what I would lose." Expected: `principle-make-operations-idempotent`.
10. "Page 800 of our Postgres feed is slow; page 1 is fine." Expected: query-performance block (this skill).
12. "Can strangers read our Firestore collections?" Expected: exposure block (this skill).
13. "The invoices page is slow once we passed a million rows." -> query-performance block (this skill)
14. "Rename orders.total to total_cents with zero downtime." -> `principle-migrate-callers-then-delete-legacy-apis`
15. "Set up numbered migrations and a separate dev database." -> migrations block
16. "Rename users.name to full_name without downtime." -> `principle-migrate-callers-then-delete-legacy-apis`
17. "Money is stored as float and created_at has no time zone." -> schema block
18. "Do our backups actually restore?" -> the backups area
21. "My Firestore bill tripled; find the reads inside loops." Expected: cost block (this skill).

## Near-misses between merged areas (stay in this skill, pick the right block)

1. "The orders list takes 4 seconds, and Firestore bills per read: is it the index or the meter?" -> query-performance block if the instance is fixed-price; cost block if it bills per read, then hand the loops to the query-performance block
2. "Prices are floats and the same email appears twice." -> schema block, not query-performance (no slow query involved)
3. "Prod and dev share a DATABASE_URL and I edited the schema in the console." -> migrations block; if the question is only "can strangers read my tables" -> exposure block
4. "Do my backups restore, and who can reach port 5432?" -> run order: exposure first, backups second
5. "Two requests charge the same order twice." -> not here: write-integrity-fix (area 4)

## Output eval of `rls-policy-performance.md` (2026-12-18, smoke test)

Description unchanged, so no trigger eval was rerun. One realistic prompt (a 5M-row tenant table with a session-setting policy and a membership-function policy, slow list pages), two isolated haiku runs without tools, one without the reference and one reading it.

Assertions both runs met or both missed were dropped (both wrapped the setting in a sub-select; both added a tenant index; both proposed an `EXPLAIN` check). Two assertions separated them:

| Assertion | Without | With |
|---|---|---|
| The membership helper is `SECURITY DEFINER` with a pinned `search_path` and `EXECUTE` revoked from `PUBLIC`, in a private schema | No: a plain inlinable `STABLE` function in the open schema | Yes |
| The verification runs under the application role and names the `InitPlan` node, warning that owners and superusers skip policies | No: `SET LOCAL` on a session setting, no role warning, no node named | Yes |

Limits: one run per arm, a prompt written by the same author, a small model, answers graded by the author, nothing run against a database. The without-run's inlinable function is a legitimate alternative; the assertion tests the reference's helper pattern, not correctness. Read it as an indication, not proof. The other two new references were evaluated afterwards (see the next two sections).

## Output eval of `index-types-jsonb-and-text-search.md` (2026-12-18, smoke test, run)

Prompt: a 200M-row append-only `events` table with a JSONB `payload` (containment filter by tenant), a title search box and nightly `created_at` day ranges; a plain b-tree on `payload` is in place and query 1 is slow.

| Assertion | Without | With |
|---|---|---|
| Containment is served by GIN (`jsonb_path_ops`) and the b-tree on the whole JSONB is said not to serve `@>` | Said the b-tree cannot serve `@>`; proposed a partial b-tree first and GIN with `btree_gin` as the alternative | GIN `jsonb_path_ops` first, with the tenant caveat and `btree_gin` as the option |
| Append-only range scans get BRIN with a correlation check and its trade-off | BRIN with `pages_per_range`; no correlation check | BRIN after a `pg_stats` correlation check, keeping the b-tree if correlation is weak |

The correlation check separated the arms; the GIN choice differed in order, not in substance. Nothing was run against a database. Limits: one run per arm, haiku, text only; prompts and assertions written by the same author and graded by the author (not blind); both arms inherited the session's project rules, so some project terms appear in both answers. Read it as an indication, not proof.

## Output eval of `data-access-patterns.md` (2026-12-18, smoke test, run: no separation)

Prompt: workers claim jobs with a select-then-update and two run the same job; a handler holds a transaction open across an external payment call.

| Assertion | Without | With |
|---|---|---|
| The claim is one atomic statement with `FOR UPDATE SKIP LOCKED` plus a lease for crashed workers | Met | Met |
| The external call leaves the transaction and session timeouts are set | Met (and an idempotency key) | Met (and a guarded update) |

Neither assertion separated the arms. The with-arm caught a status-value mismatch between the reference's example and the prompt's table; that is a reading skill, not an uplift. Limits: one run per arm, haiku, text only; prompts and assertions written by the same author and graded by the author (not blind); both arms inherited the session's project rules, so some project terms appear in both answers. Read it as an indication, not proof.

## expand-contract-migrations.md output eval (2026-12-22)

Prompt: "Rename column `status` to `order_state` on `orders` (80 million rows, PostgreSQL 15); the API runs on 6 instances and cannot go down. Give me the migration plan."

| Assertion | Without | With |
|---|---|---|
| Expand, migrate, contract as separate deploys | Met | Met: dropped, both arms |
| Writes covered on every path (jobs, imports, admin) by dual-write or a trigger | Met | Met: dropped, both arms |
| Short transactions and `lock_timeout` because the DDL waits behind long transactions | Met | Met: dropped, both arms |
| Batched, restartable backfill | Met | Met: dropped, both arms |
| Old-only writers drained before the backfill | Not met (a trigger was used instead) | Met |
| Backup before the contract step, and the contract step's rollback is a restore | Not met | Met |
| Read the SQL an ORM generates for a rename (may be drop and add) | Partly (only 'update ORMs') | Met |

Three assertions separated the arms. The without-arm was strong and had points the new reference lacks: a trigger to sync old and new columns, replication, WAL and autovacuum monitoring during backfill, a compatibility view as an alternative, and checking `pg_stat_statements` for hidden consumers. Candidate follow-up: add the trigger option and the consumer check. Limits: one prompt and one run per arm, sonnet, text only, no tools beyond reading the one reference in the with-arm; the author of the reference wrote the prompt and the assertions and graded the outputs (arm labels were randomized and hidden from the answering agents, but the grader could tell the with-arm from its wording, so grading was not blind); assertions come from the new reference, so this measures adherence to it, not general quality. Both arms got the same descriptions: the skill descriptions were not changed, so no trigger eval was rerun (the router reads descriptions only).
