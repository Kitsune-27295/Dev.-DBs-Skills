# Sources

Ideas restated and queries rewritten; no text or scripts copied. Read 2026-12-28.

| Path | Contribution | Licence |
|---|---|---|
| `archive/.../database-audit/SKILL.md` and `references/area-*.md`, `audit-order-and-report-shape.md` | harm order, report shape, per-area steps | MIT |
| `.../references/{exposure-incidents-and-lessons,supabase-grants-and-rls,gitlab-2017-backup-failures,restore-test-design,runaway-bill-case-and-budget-limits,usage-pricing-mechanics}.md` | exposure, restore and cost rules (incident figures not adopted) | MIT |
| `.../references/{constraint-types-and-indexes,keys-identifiers-and-partitioning,postgres-column-type-pitfalls,missing-foreign-key-index,database-choice-reasoning}.md` | schema rules (author timings not adopted) | MIT |
| `.../references/{expand-contract-migrations,migrations-drift-and-environment-separation,orm-gaps-and-shared-databases}.md` | migrations | MIT (ideas also from ECC) |
| `.../references/{data-access-patterns,end-to-end-triage-order,index-types-jsonb-and-text-search,pagination-and-index-design,query-rewrites-and-explain-reading,rls-bulk-writes-and-upserts,rls-policy-performance}.md` | query, index, RLS | MIT (ideas also from Supabase agent skills, MIT) |
| `.../references/analytical-readonly-hygiene.md` | nothing: concerns building a query tool | MIT |
| `.../database-audit/references/{sources,trigger-evals}.md` | provenance and old routing only | MIT |
| `archive/.../database-diagnostics/SKILL.md`, `references/postgres/**` | read-only rules, Postgres reading and version notes | MIT |
| `.../references/sql-server/**` | SQL Server collectors, judgment, audit method | MIT |
| `.../references/sqlite/**` | SQLite checks and caveats | MIT |
| `.../database-diagnostics/references/trigger-evals.md` and per-engine trigger evals | nothing: routing prompts | MIT |
| `upstream/ecc/skills/clickhouse-io/SKILL.md` | design and ingestion topics; `FINAL`, key order and count-state advice corrected | MIT |
| `upstream/ecc/skills/mysql-patterns/SKILL.md` | MySQL and MariaDB rules | MIT |
| `upstream/ecc/skills/postgres-patterns/SKILL.md` | cheat sheet topics; global timeout, reload and foreign-key query advice not adopted | MIT |
| `upstream/ecc/skills/prisma-patterns/SKILL.md` | ORM traps; `updateMany` timestamp and `findUnique` claims not adopted, `undefined` filter added | MIT |
| `upstream/ecc/skills/redis-patterns/SKILL.md` | cache, lock, stream topics; write-through and lock caveats added | MIT |
| Prisma docs (null and undefined, client and schema reference), ClickHouse docs (primary key, ReplacingMergeTree), MySQL 8.4.0 release notes | verification | referenced only |

## Executed 2026-12-29

Every SQL block: `postgres:18` (18.7, also as a `pg_monitor` role) and SQLite 3.49.2 on `alpine:3.22`. Statements
named in the references: `mysql:8.4`, `mariadb:lts` (12.3), `redis:8`, `clickhouse/clickhouse-server` (26.12), and
the PostgreSQL migration and restore rules. Prisma CLI help on 7.10.1 and 8.0.1; a version note was added.
Not run: SQL Server (needs a licence acceptance), Supabase, Prisma client queries.
