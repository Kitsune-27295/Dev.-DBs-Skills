# Trigger evals: database-audit

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 29/39 (train 18/23, validation 11/16); should-not-trigger 7/8 (train 5/5, validation 2/3). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

Last verified 2026-11-27 (mental test against the description; not run in a host).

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

1. "Audit my app for missing tests, race conditions and prices computed in the browser." -> `fundamentals-audit`
2. "Audit this SQL Server instance: waits, VLFs, missing indexes, with severity per finding." -> `sql-server-diagnostics`
3. "The orders list takes 4 seconds; find the right index." -> query-performance block (this skill)
4. "The price and the discount are computed in the React app; move them to the server." Expected: `never-trust-the-client`.
5. "Review how our RLS policies isolate tenants, including joins and views." Expected: `security-audit`.
6. "Prove that last night's backup restores." Expected: backups block (this skill).
7. "I am about to run DROP TABLE on production; show me what I would lose." Expected: `ops-safety`.
8. "Check the backup history and log chain health of our SQL Server instance." Expected: `sql-server-diagnostics`.
9. "Write the postmortem for last week's outage." Expected: `incident-handling`.
10. "Page 800 of our Postgres feed is slow; page 1 is fine." Expected: query-performance block (this skill).
11. "Checkout is slow and I do not know whether it is the database, API or browser." Expected: `application-performance`.
12. "Can strangers read our Firestore collections?" Expected: exposure block (this skill).
13. "The invoices page is slow once we passed a million rows." -> query-performance block (this skill)
14. "Rename orders.total to total_cents with zero downtime." -> `parallel-change-expand-contract`
15. "Set up numbered migrations and a separate dev database." -> migrations block
16. "Rename users.name to full_name without downtime." -> `parallel-change-expand-contract`
17. "Money is stored as float and created_at has no time zone." -> schema block
18. "Do our backups actually restore?" -> the backups area
19. "Is my Postgres server healthy? Check locks, connections and vacuum." Expected: `postgres-diagnostics`.
20. "The checkout page is slow; I do not know if it is the database, the API or the browser." Expected: `application-performance`.
21. "My Firestore bill tripled; find the reads inside loops." Expected: cost block (this skill).

## Near-misses between merged areas (stay in this skill, pick the right block)

1. "The orders list takes 4 seconds, and Firestore bills per read: is it the index or the meter?" -> query-performance block if the instance is fixed-price; cost block if it bills per read, then hand the loops to the query-performance block
2. "Prices are floats and the same email appears twice." -> schema block, not query-performance (no slow query involved)
3. "Prod and dev share a DATABASE_URL and I edited the schema in the console." -> migrations block; if the question is only "can strangers read my tables" -> exposure block
4. "Do my backups restore, and who can reach port 5432?" -> run order: exposure first, backups second
5. "Two requests charge the same order twice." -> not here: write-integrity-fix (area 4)
