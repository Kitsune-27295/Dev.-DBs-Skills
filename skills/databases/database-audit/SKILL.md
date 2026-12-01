---
name: database-audit
description: Read-only audit and router for an application's database across seven areas - exposure (open port, leaked key, tables the public API can read), backups (untested restore), usage cost (exploding bill), transactions and races, schema constraints (orphan or duplicate rows, float money, naive timestamps), migrations and environments (hand-edited prod schema, dev and prod sharing a database) and query performance (slow page, missing index). Detects the stack, rates findings, writes one DB-AUDIT.md naming the first area to fix, gives the default engine choice and holds the shared rules. Changes nothing; runs nothing against production. Not for tests, client trust or races (use fundamentals-audit; race and transaction fixes use write-integrity-fix) or a deep engine health check (use postgres-diagnostics, sql-server-diagnostics or sqlite-diagnostics). Use when someone asks "is my DB OK", wants an X-ray before launch, or must decide which database problem to fix first.
---

# Database audit (router)

One idea: **irreversible harm first, speed last.** A leak or lost data cannot be undone, a bill grows silently, correctness comes before speed. This skill inspects, ranks and writes **DB-AUDIT.md**; the area references hold the procedures. The generic safety steps before any fix (branch, plan first, human review of migrations, one change at a time) live in `fundamentals-audit`.

## Rules shared by every area (stated once)

- Read-only: no file other than DB-AUDIT.md is created and no query runs against production. Hand over the statement and the owner runs it.
- Never delete data to make a rule pass; never disable an existing protection to make something work.
- Each fix is its own change (migration) and waits for the owner's OK; report first, fix second.
- A part that does not apply (no VPS, no API, no usage billing) is reported **not applicable**, never forced into findings.
- Lesson statistics (bills, counts of exposed databases, millisecond speed-ups) and incident dates are third-party or the author's claims: cite a source or omit. Provenance and caveats: [sources.md](references/sources.md).

## 1. Steps

1. **Detect:** engine and host, ORM or query layer, migration tool, where the app connects from, and what the code reads (never print secret values). Done when the stack is stated. `sql-server-diagnostics`, `postgres-diagnostics` and `sqlite-diagnostics` hold read-only scripts for evidence.
2. **Check each area in the run order below**, using its block here and its reference as the checklist.
3. **Rate each finding** high, medium or low with a `file:line` or setting that proves it.
4. **Write DB-AUDIT.md:** what is correct, findings by risk each with its area, where to start, and the run order. Shape: [audit-order-and-report-shape.md](references/audit-order-and-report-shape.md).

## 2. Router: symptom to area

| Symptom or request | Area | Read |
|---|---|---|
| open port, leaked key, strangers can read tables, `using (true)` | 1 exposure | [area-exposure.md](references/area-exposure.md) |
| "nobody has restored our backup", backups only assumed | 2 backups | [area-backups.md](references/area-backups.md) |
| exploding bill, per-read pricing, Firestore launch | 3 cost | [area-cost.md](references/area-cost.md) |
| double charge, half-saved order, lost update | 4 atomicity | `write-integrity-fix` |
| orphan or duplicate rows, float money, shifted dates | 5 schema | [area-schema.md](references/area-schema.md) |
| hand-edited prod schema, dev and prod share a database | 6 migrations | [area-migrations.md](references/area-migrations.md) |
| slow page or list, missing index, offset paging | 7 query performance | [area-query-performance.md](references/area-query-performance.md) |
| "is my DB OK", pre-launch X-ray | all | this page |

## 3. Run order

Closed doors cannot be reopened, lost data cannot be rebuilt, bills grow silently, speed comes last:

| # | Area | Why here |
|---|---|---|
| 1 | exposure, secrets, access rules | a leak cannot be undone |
| 2 | backups that restore | safety net for every later fix |
| 3 | bills that scale with usage | silent and recurring |
| 4 | multi-write operations (`write-integrity-fix`) | correctness |
| 5 | constraints, money and time types | correctness |
| 6 | schema history and environments | correctness |
| 7 | slow queries and indexes | last, once the house is in order |

Start at the first area with a high-risk finding. The handout lists areas 4 to 6 as one block; this page orders them as the video does ([audit-order-and-report-shape.md](references/audit-order-and-report-shape.md)).

## 4. Area blocks

### Area 1: exposure (the open door)
- Port: where the database runs; on a VPS read `listen_addresses`, `pg_hba.conf`, firewall. Postgres listens on loopback by default, so exposure is configured: all-address bind, `0.0.0.0/0` line, or `trust` over TCP. Name each opening with its setting.
- Secrets: search client code, public variables (`NEXT_PUBLIC_`, `VITE_`, `EXPO_PUBLIC_`) and git history; a deleted secret stays in history. List what to **rotate**. The service key never reaches the browser (`never-trust-the-client`).
- Tables: for every table the public API sees, say in plain words who can read, insert, update, delete. Flag `using (true)`, `with check (true)`, Firebase `allow read, write: if true`, security switched off, over-granted roles. On Supabase read grants and policies.
- Treat unauthenticated write as serious as read. Re-test from outside after each fix.
- RLS references order and the dated incident claims: [area-exposure.md](references/area-exposure.md), [exposure-incidents-and-lessons.md](references/exposure-incidents-and-lessons.md), [supabase-grants-and-rls.md](references/supabase-grants-and-rls.md).

### Area 2: backups that come back
- A backup never restored is a hope. Inventory what exists, how often, where, and how far back it can return; mark unknowns.
- Daily dump (`pg_dump -Fc` or the engine's equivalent) copied **outside the server**, row counts of main tables stored beside it, retention 7 daily and 4 weekly (the lesson's rule, not a standard). Logical dumps are the simple case; name continuous archiving when a day of loss is too much.
- Restore the newest copy into a **separate database** (never production; beware `pg_restore --create` and `--clean`, which target the name stored in the archive) and compare tables and row counts. Done when it prints a pass or a named difference.
- No password in the script; schedule the restore test and alert on failure; `pg_dump` refuses a server newer than itself, so check versions.
- Write a short runbook: how to restore, how long the drill took, what is lost. A managed provider's backups still need the drill.
- Details: [area-backups.md](references/area-backups.md), [restore-test-design.md](references/restore-test-design.md), [gitlab-2017-backup-failures.md](references/gitlab-2017-backup-failures.md). Go/no-go before destructive commands: `ops-safety`.

### Area 3: bills that scale with usage
- A budget alert is not a cap: alerts do not pause services, and spend-cap budgets exist for only a few named services (Firestore is not one). Check what the provider offers.
- Step list: state the billing model (fixed instance vs per read, write, traffic); find real-time listeners and the read patterns owned by area 7; estimate **reads per user per day** and the cost at **10 times** the users, with the arithmetic and the provider's current pricing page.
- Fix the simplest way: listener narrowed to the visible screen; for loops, offset and unbounded reads apply the area 7 fixes.
- Propose a limit that really cuts (quota, budget notification wired to a controlled billing shutdown, lower provider defaults such as max instances); if none exists for the service, say so.
- Show the list and plan before touching files; do not switch database, provider or business rules. Prices change: a figure is a claim until read at its source.
- Details: [area-cost.md](references/area-cost.md), [usage-pricing-mechanics.md](references/usage-pricing-mechanics.md), [runaway-bill-case-and-budget-limits.md](references/runaway-bill-case-and-budget-limits.md).

### Area 4: multi-write operations
- Not handled in this skill. Atomicity, concurrent updates and repeated requests (transactions, races, idempotency) belong to `write-integrity-fix`.
- The audit only records the finding (which operation writes more than once, evidence `file:line`, risk) and names that skill as the fixer.
- Run it fourth: correctness before speed, after exposure, backups and cost.
- Document stores push consistency into application code; see the engine choice below.

### Area 5: schema and constraints
- List every table with keys, types and constraints; flag text columns that hold numbers or dates and data copied across tables.
- Money as `float` or `double` is a finding (the skill's own guidance); `money` is a poor fit; use `numeric` or integer cents plus a currency column. Moments in time: `timestamptz`, not naive `timestamp`.
- For each code-side validation write the equivalent constraint: foreign key, `not null`, `unique` (email, slug, external id, one profile per user), `check`.
- **Count the damage first**: read-only count of orphans, duplicates, nulls, out-of-range rows on a restored copy, or hand the query to the owner. `unique` needs clean rows; `NOT VALID` then `VALIDATE CONSTRAINT` avoids long locks on large tables (procedure in `parallel-change-expand-contract`).
- One rule per migration, each reversible, with a plan for offending rows (fix, or quarantine and ask).
- Renames and retypes are another change. The foreign-key index belongs to area 7.
- Tests on a real test database prove a bad insert is rejected (`integration-tests`).
- Details: [area-schema.md](references/area-schema.md), [constraint-types-and-indexes.md](references/constraint-types-and-indexes.md), [postgres-column-type-pitfalls.md](references/postgres-column-type-pitfalls.md), [keys-identifiers-and-partitioning.md](references/keys-identifiers-and-partitioning.md).

### Area 6: migrations and environments
- Two rules: every schema change is a numbered file in the repository, and a laptop command can never reach production data.
- Name the migration tool (or propose the simplest) and count console edits. List environments, the variable pointing at each, and any shared database or credential.
- Drift: compare the live schema with what the migration files produce, on a copy (Prisma `migrate dev` detects drift via shadow database; `migrate deploy` does not). No history: baseline migration numbered first, marked applied on existing databases.
- Least privilege: the app user gets only the grants it needs, never ownership; migrations run under a separate owner-level credential.
- Guard production: destructive commands refuse a production target (confirmation, different variable name, read-only default); every script defaults to development.
- A migration already applied is never edited; add a new one. CI parity check on a throwaway database; benchmark migrations that alter large tables.
- Never drop live-only objects without the owner's OK; reconcile ORM-inexpressible objects in SQL and verify from the catalog.
- Details: [area-migrations.md](references/area-migrations.md), [migrations-drift-and-environment-separation.md](references/migrations-drift-and-environment-separation.md), [orm-gaps-and-shared-databases.md](references/orm-gaps-and-shared-databases.md).

### Area 7: query performance (last)
- One idea: **measure first, change one thing, measure again.** An unused index still costs every write; justify each by a named, measured query.
- Find the five most used queries (code, logs, `pg_stat_statements`: needs preload and restart; say which window) plus the ones reported slow.
- `EXPLAIN ANALYZE` on a development copy with production-sized anonymized data, never production; wrap writes in `BEGIN ... ROLLBACK`; multiply times by `loops`; check estimated against actual rows first.
- Smallest fix: index on filter, sort or join column **and every foreign key** (Postgres does not index the referencing side); N+1 to `JOIN` or `= ANY($1)`; keyset paging instead of large `OFFSET`; no function around an indexed column; `EXISTS` instead of `count(*) > 0`, `NOT EXISTS` instead of `NOT IN`.
- Unbounded queries get a row limit. These loop, offset and unbounded fixes are the single owner for area 3 too.
- Build indexes with `CREATE INDEX CONCURRENTLY` in its own non-transactional migration; drop an `INVALID` leftover; `ANALYZE` after expression indexes.
- Re-measure, report before and after, keep tests green.
- Server-wide health: `postgres-diagnostics`; end-to-end page slowness: `application-performance`.
- Details: [area-query-performance.md](references/area-query-performance.md), [query-rewrites-and-explain-reading.md](references/query-rewrites-and-explain-reading.md), [pagination-and-index-design.md](references/pagination-and-index-design.md), [missing-foreign-key-index.md](references/missing-foreign-key-index.md), [rls-bulk-writes-and-upserts.md](references/rls-bulk-writes-and-upserts.md), [end-to-end-triage-order.md](references/end-to-end-triage-order.md).

## 5. Which database

Default to a relational database, **Postgres**, for anything with money, users, orders or relations: the engine enforces constraints and transactions, which a document store pushes into your code. A **document** store (Firestore, Mongo) fits loosely structured data with simple access patterns; check usage-based pricing in area 3. Say the reason in one sentence and let the owner decide; this skill never migrates data. Reasoning and limits: [database-choice-reasoning.md](references/database-choice-reasoning.md).

## Quick Decision Checklist

- [ ] Read-only, writing only DB-AUDIT.md, no query against production?
- [ ] Engine, host, ORM, migration tool and connection origin stated without printing secrets?
- [ ] All seven areas checked, inapplicable ones marked not applicable?
- [ ] Each finding rated with a `file:line` or setting that proves it?
- [ ] Run order exposure, backups, cost, then correctness, with query performance last?
- [ ] Every port opening named; service key absent from client code, public variables and git history; published secrets listed for rotation?
- [ ] Who can read, insert, update, delete explained per table; `using (true)` and `allow ... if true` flagged?
- [ ] Backup lives outside the server, row counts stored, restore goes to a separate database, scheduled and alerted, password kept out of the script?
- [ ] Billing model known, reads per user per day and cost at 10x shown, a limit that really cuts proposed or its absence stated?
- [ ] No float or `money` for money, no naive timestamp, every code-side validation mirrored by a constraint, damage counted before each rule, one reversible migration per rule?
- [ ] Every schema change a numbered file, drift reported, defaults to development, app user without ownership, applied migrations never edited?
- [ ] Slow queries measured with `EXPLAIN ANALYZE` on a copy, foreign keys indexed, N+1, `OFFSET`, wrapped columns and `count(*) > 0` checked, before and after reported?
- [ ] Third-party statistics cited or omitted; each fix waits for the owner's OK; no data migration by this skill?

## Deep references

- [Sources and caveats](references/sources.md) - when you must check which claims were re-verified and which are the lesson's own
- [Audit order and report shape](references/audit-order-and-report-shape.md) - when you write DB-AUDIT.md or must explain the run order
- [Choosing a database](references/database-choice-reasoning.md) - when you justify relational vs document vs key-value vs BaaS
- Area references and their sub-references are linked in the blocks above; read each when you work that area.
- [Trigger evals](references/trigger-evals.md) - when you tune the description or check whether a request belongs here or to a neighbor
