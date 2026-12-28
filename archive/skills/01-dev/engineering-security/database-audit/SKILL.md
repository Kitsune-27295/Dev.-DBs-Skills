---
name: database-audit
description: "Read-only audit and router for an app database across seven areas: exposure, backups/restore, usage cost, transactions/races, schema constraints, migrations/environments, and query performance. Ranks findings and writes DB-AUDIT.md naming the first fix; changes nothing and runs nothing against production. Not for whole-app security reviews (`interrogate`), transaction fixes (`principle-make-operations-idempotent`), or deep engine health checks (`database-diagnostics`). Use when asked 'is my DB OK', before launch, to prioritize DB fixes, or for any of those seven areas."
---

# Database audit (router)

One idea: **irreversible harm first, speed last.** A leak or lost data cannot be undone, a bill grows silently, correctness comes before speed. This skill inspects, ranks and writes **DB-AUDIT.md**; the area references hold the procedures. The generic safety steps before any fix (branch, plan first, human review of migrations, one change at a time) live in `interrogate` (its `fundamentals-audit-method.md` reference).

## Rules shared by every area (stated once)

- Read-only: no file other than DB-AUDIT.md is created and no query runs against production. Hand over the statement and the owner runs it.
- Never delete data to make a rule pass; never disable an existing protection to make something work.
- Each fix is its own change (migration) and waits for the owner's OK; report first, fix second.
- A part that does not apply (no VPS, no API, no usage billing) is reported **not applicable**, never forced into findings.
- Lesson statistics (bills, counts of exposed databases, millisecond speed-ups) and incident dates are third-party or the author's claims: cite a source or omit. Provenance and caveats: [sources.md](references/sources.md).

## 1. Steps

1. **Detect:** engine and host, ORM or query layer, migration tool, where the app connects from, and what the code reads (never print secret values). Done when the stack is stated. Evidence comes from read-only statements the owner runs; engine scripts for Postgres, SQL Server and SQLite are in `database-diagnostics`.
2. **Check each area in the run order below**, using its reference as the checklist.
3. **Rate each finding** high, medium or low with a `file:line` or setting that proves it.
4. **Write DB-AUDIT.md:** what is correct, findings by risk each with its area, where to start, and the run order. Shape: [audit-order-and-report-shape.md](references/audit-order-and-report-shape.md).

## 2. Run order and router

Closed doors cannot be reopened, lost data cannot be rebuilt, bills grow silently, speed comes last. Start at the first area with a high-risk finding.

| # | Area, symptom | Why here | Read |
|---|---|---|---|
| 1 | exposure: open port, leaked key, strangers read tables, `using (true)` | a leak cannot be undone | [area-exposure.md](references/area-exposure.md) |
| 2 | backups: "nobody has restored our backup" | safety net for every later fix | [area-backups.md](references/area-backups.md) |
| 3 | cost: exploding bill, per-read pricing | silent and recurring | [area-cost.md](references/area-cost.md) |
| 4 | atomicity: double charge, half-saved order, lost update | correctness | record the finding, then `principle-make-operations-idempotent` fixes it |
| 5 | schema: orphan or duplicate rows, float money, shifted dates | correctness | [area-schema.md](references/area-schema.md) |
| 6 | migrations: hand-edited prod schema, dev and prod share a database | correctness | [area-migrations.md](references/area-migrations.md) |
| 7 | query performance: slow page or list, missing index, offset paging | last, once the house is in order | [area-query-performance.md](references/area-query-performance.md) |

"Is my DB OK" or a pre-launch X-ray runs all seven. Area 4 is recorded only: which operation writes more than once, `file:line` evidence, risk. Document stores push consistency into application code; see the engine choice below. The handout behind this order lists areas 4 to 6 as one block; the order here follows the video ([audit-order-and-report-shape.md](references/audit-order-and-report-shape.md)).

## 3. Which database

Default to a relational database, **Postgres**, for anything with money, users, orders or relations: the engine enforces constraints and transactions, which a document store pushes into your code. A **document** store (Firestore, Mongo) fits loosely structured data with simple access patterns; check usage-based pricing in area 3. Say the reason in one sentence and let the owner decide; this skill never migrates data. Reasoning and limits: [database-choice-reasoning.md](references/database-choice-reasoning.md).

## Quick Decision Checklist

- [ ] Read-only, writing only DB-AUDIT.md, no query against production?
- [ ] Stack stated without printing secrets; inapplicable areas marked not applicable?
- [ ] Each finding rated with a `file:line` or setting that proves it?
- [ ] Run order kept: exposure, backups, cost, then correctness, query performance last?
- [ ] Third-party statistics cited or omitted; each fix waits for the owner's OK; no data migration by this skill?

## Deep references

- [Sources and caveats](references/sources.md) - when you must check which claims were re-verified and which are the lesson's own
- [Audit order and report shape](references/audit-order-and-report-shape.md) - when you write DB-AUDIT.md or must explain the run order
- [Choosing a database](references/database-choice-reasoning.md) - when you justify relational vs document vs key-value vs BaaS
- Area references and their sub-references are linked from the table above and from each area page; read each when you work that area.
- [Trigger evals](references/trigger-evals.md) - when you tune the description or check whether a request belongs here or to a neighbor

## Pack References
- [`references/constraint-types-and-indexes.md`](references/constraint-types-and-indexes.md). Read when applying those detailed rules.
- [`references/analytical-readonly-hygiene.md`](references/analytical-readonly-hygiene.md). Read when applying those detailed rules.
- [`references/gitlab-2017-backup-failures.md`](references/gitlab-2017-backup-failures.md). Read when applying those detailed rules.
- [`references/migrations-drift-and-environment-separation.md`](references/migrations-drift-and-environment-separation.md). Read when applying those detailed rules.
- [`references/orm-gaps-and-shared-databases.md`](references/orm-gaps-and-shared-databases.md). Read when applying those detailed rules.
- [`references/postgres-column-type-pitfalls.md`](references/postgres-column-type-pitfalls.md). Read when applying those detailed rules.
- [`references/restore-test-design.md`](references/restore-test-design.md). Read when applying those detailed rules.
- [`references/runaway-bill-case-and-budget-limits.md`](references/runaway-bill-case-and-budget-limits.md). Read when applying those detailed rules.
- [`references/usage-pricing-mechanics.md`](references/usage-pricing-mechanics.md). Read when applying those detailed rules.
- [`references/rls-policy-performance.md`](references/rls-policy-performance.md). Read when a policy-protected table is slow, a policy calls a function or sub-select, or a security-definer helper is proposed.
- [`references/index-types-jsonb-and-text-search.md`](references/index-types-jsonb-and-text-search.md). Read when a query filters `jsonb`, arrays, text search, `LIKE '%x%'` or a huge append-only time column and a B-tree does not help.
- [`references/data-access-patterns.md`](references/data-access-patterns.md). Read when a transaction wraps an external call, timeouts are missing, writes loop per row, or workers claim queue rows.
- [`references/expand-contract-migrations.md`](references/expand-contract-migrations.md). Read when a migration must ship with zero downtime: lock facts, the three deploy phases, per-change sequences, batched backfill.
