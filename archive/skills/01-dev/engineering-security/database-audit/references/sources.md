# Sources, caveats and provenance

Contents: common origin, area router, reading limits, claims not adopted, then one section per area (exposure, backups, cost, schema, migrations, query performance).

Merged from seven skills; one section per origin. Each section keeps its URLs, retrieval statuses, reading limits and claims not adopted.

## Common origin: the handout and video

Every area derives its prompt from the handout of the second database lesson of mano deyvin ("Banco de Dados | Fundamentos para Vibe Coders #EP2"): https://manodeyvin.com.br/p/banco-de-dados-fundamentos-para-vibe and the video https://www.youtube.com/watch?v=TL4T9ZESamI. Prompt names per area: "the open door" (1), "backup that comes back" (2), "end-of-month scare" (3), "the schema that refuses bad data" (5), "migrations and separate environments" (6). Lesson statistics and the video's chapter timings are the author's claims, not findings. The video page only returned its title when fetched; its content is not re-verified.

## Area router (database-audit)

Every URL below was re-fetched on 2026-11-27 (summarizing WebFetch tool; Firecrawl unavailable).

| Source | Retrieved status | What it contributed |
|---|---|---|
| Author's handout, https://manodeyvin.com.br/p/banco-de-dados-fundamentos-para-vibe | 200, read 2026-11-27 | Relational vs document framing, "when in doubt, Postgres" (Supabase runs on Postgres), the run order (open port, backup, bill, then transactions/modeling/migrations, performance last), preconditions (branch, read the plan, AI never touches production), the read-only audit prompt (seven areas, risk rating, which prompt fixes each finding, where to start) |
| Video "Banco de Dados \| Fundamentos para Vibe Coders #EP2", channel mano deyvin, https://www.youtube.com/watch?v=TL4T9ZESamI, plus the handout clipping and the full transcript supplied by the curator (2026-12-02) | Full transcript read locally; the earlier fetch had returned only the title | Chapter order confirmed (which database, modeling and constraints, transaction, the missing index line, end-of-month scare, open door, migrations and environments, backup), as were key-value and BaaS framing and the run order: open door, backup, bill, transaction, constraints, migrations, performance last. No behavioral change needed; benchmark figures (58 ms to 0.37 ms on 5 million rows, 20-user load test) and incident figures remain the author's claims |

### Reading limits

- Only the handout was read this round. Video content, publication date (earlier notes say 2026-11-12) and chapter times were not re-verified.
- No scripts or data files in this skill; nothing to re-run.

### Claims not adopted as fact

- Lesson statistics (58 ms to 0.37 ms, US$72k, 16,326 exposed databases): author's or third-party claims, never findings.
- "Postgres has a fixed price per instance": earlier text said so; no page read supports it and managed hosts can bill by usage, so it was removed.
- Redis as disposable storage, Firebase/Mongo opinions, and the key-value and BaaS rows of the choice table: video-only, labeled opinion.
- Run order differs slightly: the handout lists "transactions, modeling and migrations (prompts 2, 1 and 6)" as one block; this skill orders them as the video does (unconfirmed this round) and says so in SKILL.md.
- Seven fix prompts plus one audit prompt: the handout summary read this round shows the seven audit areas and prompt numbers 1 to 7; the "seven prompts" wording itself was not re-checked.

## Area 1: exposure

Every URL below was re-checked on 2026-11-27 (fetched through a summarizing fetch tool; the page text was not read in full).

| Source | Retrieved status | What it contributed |
|---|---|---|
| UpGuard, https://www.upguard.com/blog/everything-everywhere-systemic-data-exposure-in-supabase-apps | 200 | 16,326 databases, method, percentages, causes, limits |
| Wiz, https://www.wiz.io/blog/exposed-moltbook-database-reveals-millions-of-api-keys | 200 | Moltbook timeline, counts, cause, recommendations |
| Tecnoblog, https://tecnoblog.net/noticias/fiesp-expoe-dados-pessoais/ | 200 | FIESP: open Elasticsearch servers, counts, dates |
| Supabase changelog 45329, https://supabase.com/changelog/45329-breaking-change-tables-not-exposed-to-data-and-graphql-api-automatically | 200 | Rollout dates, affected and unaffected, grant guidance |
| Supabase RLS guide, https://supabase.com/docs/guides/database/postgres/row-level-security (added 2026-11-27) | 200 | Policy `to` rule, anon/authenticated, secret key bypass |
| Firebase insecure rules, https://firebase.google.com/docs/firestore/security/insecure-rules (added 2026-11-27) | 200 | `allow read, write: if true` flagged; fixes |
| PostgreSQL pg_hba.conf, https://www.postgresql.org/docs/current/auth-pg-hba-conf.html (added 2026-11-27) | 200 | `trust` meaning; loopback default for `listen_addresses` |
| Video "Banco de Dados / Fundamentos para Vibe Coders #EP2", mano deyvin, 2026-11-12, https://www.youtube.com/watch?v=TL4T9ZESamI | Page content truncated; only the title was confirmed | Lesson framing (chapter 06); transcript from an earlier saved copy |
| Author's handout, https://manodeyvin.com.br/p/banco-de-dados-fundamentos-para-vibe | 200, section "The open door" re-read | The audit prompt (port, secrets, per-table access, report then fix) |

### Corrections made on 2026-11-27

1. Supabase: the old text said "rolled out by project age"; the changelog gives dates (28 April opt-out, 30 May default for new projects, 30 October existing projects). Fixed.
2. UpGuard: added the 9.7% hard-credential share, the Table Editor versus API distinction and its limits.
3. Wiz: email figures differ between summary and body; fixed with exact timeline. "Within a few hours" confirmed (21:48 to about 01:00 UTC).
4. Tecnoblog: the 52,362,032 sum was re-confirmed; added dates.
5. Supabase RLS rules for `to` clause and anonymous sign-ins added; duplicate RLS explanation replaced by a pointer to `interrogate`.

### Reading limits

Pages were read through a summarizing tool, so exact wording was not checked. The video page returned only a title. The video chapter timings (24:10-26:37) were not re-verified. The claim that the Table Editor enables RLS by default rests on UpGuard alone; the Supabase RLS guide does not mention it.

### Claims not adopted as fact

- Any percentage from UpGuard applied to a specific app.
- The video's "up to 180 million" FIESP figure (page itemizes about 52 million).
- Time-limited Firebase test-mode rules (the page read does not cover them).

## Area 2: backups

Every URL below was re-checked on 2026-11-27 (fetched through a summarizing fetch tool; the page text was not read in full).

| Source | Retrieved status | What it contributed |
|---|---|---|
| GitLab postmortem, https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/ | 200 | Timeline, four recovery procedures and why each failed, losses, remediation list, "failed completely" quote |
| GitLab incident report, https://about.gitlab.com/2017/02/01/gitlab-dot-com-database-incident/ | 200 (some images broken) | 17:20 to 23:25 UTC window, removal stopped 23:27, 300 GB to about 4.5 GB, six-hour restore point |
| PostgreSQL pg_dump, https://www.postgresql.org/docs/current/app-pgdump.html (added 2026-11-27) | 200 | Formats, version compatibility, consistency, "generally not the right choice" note |
| PostgreSQL pg_restore, https://www.postgresql.org/docs/current/app-pgrestore.html (added 2026-11-27) | 200 | Archive formats, `-d`, `--create`, `--clean` |
| Author's handout, https://manodeyvin.com.br/p/banco-de-dados-fundamentos-para-vibe | 200, section "Backup that comes back" re-read | The prompt: inventory, daily script, 7 daily and 4 weekly copies, restore test, runbook |
| Video "Banco de Dados / Fundamentos para Vibe Coders #EP2", mano deyvin, 2026-11-12, https://www.youtube.com/watch?v=TL4T9ZESamI | Page content truncated; only the title was confirmed | Lesson framing (chapter 08); transcript from an earlier saved copy |

### Corrections made on 2026-11-27

1. "Five backup mechanisms" is not what the postmortem lists: it numbers four recovery procedures (pg_dump, LVM snapshots, Azure snapshots, replication) and notes WAL archiving was not used. Reworded; the "five" count is not adopted.
2. The 300 GB to 4.5 GB figure appears only in the incident report, not the postmortem. Attributed accordingly.
3. Loss window re-read: postmortem gives 17:20 to 23:30 UTC in one place and 00:00 in another, unreconciled; the incident report gives 17:20 to 23:25. Stated as about six hours.
4. Added: the two snapshots were about 24 and 6 hours old, the cross-account restore detail, the remediation items (backup monitoring, point-in-time recovery, hourly snapshots, recovery testing, owner) and the losses (5,000 projects, 5,000 comments, about 700 accounts).
5. `pg_dump` docs: it refuses a server newer than itself; the old "check the version" advice is now precise. Added the `--create`/`--clean` hazard and the docs' caution that dumps are not generally right for regular production backups.

### Reading limits

Pages were read through a summarizing tool. The video page returned only a title. Chapter timings were not re-verified. The 7 daily and 4 weekly retention is the handout's own recommendation, not from GitLab or PostgreSQL. The version-check shell sketch and the test anatomy are the pack's own and were not run.

### Claims not adopted as fact

- "Five backup mechanisms, none working" (postmortem lists four).
- "Lost 300 GB" (the unrecoverable data was about six hours of changes).
- Any claim of which cause applies to the owner's own system.

## Area 3: cost

Every URL below was re-checked on 2026-11-27 (fetched through a summarizing fetch tool; the page text was not read in full).

| Source | Retrieved status | What it contributed |
|---|---|---|
| The Register, 2020-12-10, https://www.theregister.com/2020/12/10/google_cloud_over_run/ | 200 | 116 billion reads, 33 million writes, just under US$72,000, US$7 budget, defaults, waiver |
| Firebase "Avoid surprise bills", https://firebase.google.com/docs/projects/billing/avoid-surprise-bills | 200 | Alerts do not pause services; spend caps for four services; options; daily Firestore usage; query limits |
| Firestore pricing, https://firebase.google.com/docs/firestore/pricing | 200 | What counts as a read, offset, listeners, 30-minute rule, free quota, rules reads |
| Author's handout, https://manodeyvin.com.br/p/banco-de-dados-fundamentos-para-vibe | 200, section "End-of-month scare" re-read | The prompt steps (billing model, loops/listeners/offset/unbounded, 10x estimate, fix, real cut-off) |
| Video "Banco de Dados / Fundamentos para Vibe Coders #EP2", mano deyvin, 2026-11-12, https://www.youtube.com/watch?v=TL4T9ZESamI | Page content truncated; only the title was confirmed | Lesson framing (chapter 05); transcript from an earlier saved copy |

### Corrections made on 2026-11-27

1. The old case text said the founder had "a card with a US$100 limit"; the page read does not say so. Removed.
2. Added from the article: the free plan auto-upgrade, about 16,000 Cloud Run compute hours, the dashboard showing usage within limits, the founder's remark about instance and concurrency values.
3. SKILL.md said spend caps exist "for a few named services"; now names the four. The old "per-key limit" suggestion (the skill's own, absent from the Firebase page) was dropped in favor of listed options: billing shutdown by notification and lower provider defaults.
4. Pricing: added that deletes do not trigger listener reads, index-entry exception, 1 GiB and 10 GiB quotas, and the `getAfter()` rule reads; the offset, 30-minute and minimum-read claims were confirmed unchanged.
5. The cost formula no longer hard-codes per-100,000 pricing.

### Reading limits

Pages were read through a summarizing tool. The Firebase page says Firestore usage is calculated daily; any claim about alert latency is inference. Prices were not read or adopted. The video page returned only a title.

### Claims not adopted as fact

- The video's "2 hours, 116 billion reads" (the article says the bill built overnight after a day of testing).
- The video's "same thing happened at AWS" (unsourced).
- The US$100 card limit (not confirmed).
- That the vendor will waive a bill again.

## Area 5: schema

Every URL below was re-fetched on 2026-11-27 (summarizing WebFetch tool; Firecrawl unavailable). The PostgreSQL pages served were the version 19 documentation.

| Source | Retrieved status | What it contributed |
|---|---|---|
| PostgreSQL wiki "Don't Do This", https://wiki.postgresql.org/wiki/Don%27t_Do_This | 200 | `money`, `timestamp` vs `timestamptz`, `timestamp(0)`, `BETWEEN`, `char(n)`, `varchar(n)`, `serial`, `NOT IN`, `timetz`, inheritance, rules, `trust` auth; confirmed: no `float` section |
| https://www.postgresql.org/docs/current/ddl-constraints.html | 200 | Each constraint type, null behavior, MATCH FULL, FK actions and column-list form, index advice, immutability assumption of CHECK |
| https://www.postgresql.org/docs/current/sql-altertable.html | 200 | `NOT VALID` for foreign key, check and not-null (not unique or primary key), `VALIDATE CONSTRAINT` lock, `USING INDEX` |
| https://www.postgresql.org/docs/current/ddl-identity-columns.html | 200 | identity semantics, no uniqueness guarantee, no serial comparison |
| https://www.postgresql.org/docs/current/datatype-uuid.html | 200 | UUIDv4 and v7 generation; no ordering or release remarks |
| https://www.postgresql.org/docs/current/sql-syntax-lexical.html | 200 | case folding, quoting, 63-byte truncation |
| https://www.postgresql.org/docs/current/ddl-partitioning.html | 200 | benefits, when it pays, key in unique constraints, concurrent index workaround, many partitions, attach |
| https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization | 200 | random ids are a prevention step; authorization checks are the main one |
| Author's handout, https://manodeyvin.com.br/p/banco-de-dados-fundamentos-para-vibe, section "1. Modelagem e constraints" | 200 | numeric or cents never float, timestamptz, count violators first, reversible migrations, never alter data to pass a constraint, nothing run in production |
| Video "Banco de Dados \| Fundamentos para Vibe Coders #EP2", https://www.youtube.com/watch?v=TL4T9ZESamI | 200, text truncated to the title | Nothing re-verified; chapter timestamps and the Manaus example are unconfirmed |

### Reading limits

Pages were read through a summarizing tool, not verbatim. Third-party Postgres/Supabase skill collection (MIT per the collection) was read earlier for topic coverage only, no text reused; not re-read.

### Claims not adopted as fact

- `0.1 + 0.2` float drift and the "never float" rule: general knowledge and the lesson; the wiki does not discuss `float`, so the skill labels it its own guidance.
- Not-null `NOT VALID` in older PostgreSQL versions: only the version 19 page was read.
- `uuidv7()` introduced in PostgreSQL 18, and its B-tree benefit: not on the type page (general knowledge, verify).
- Gapless sequences are not guaranteed: not on the identity page; general knowledge.
- `OVERRIDING SYSTEM VALUE` syntax: used by the identity page's text but its example is not shown there.
- "Use snake_case, short names": the skill's rule, not a docs requirement.
- Manaus 11 pm report example: illustrative only.

## Area 6: migrations

Every URL below was re-fetched on 2026-11-27 (summarizing WebFetch tool; Firecrawl unavailable).

| Source | Retrieved status | What it contributed |
|---|---|---|
| Author's handout, https://manodeyvin.com.br/p/banco-de-dados-fundamentos-para-vibe, section "6. Migrations e ambientes" | 200 | The prompt: detect the tool, align migrations with the real schema without losing data, separate dev and prod config (agent defaults to dev), least-privilege user with GRANTs, delete nothing live-only without asking, nothing run in production |
| The Register, 2025-07-21, https://www.theregister.com/2025/07/21/replit_saastr_vibe_coding_incident/ | 200 | The founder's account of the deletion, rollback reversal, code-freeze claim, 4,000-record fake data; no Replit statement; no CEO promise |
| https://www.prisma.io/docs/orm/prisma-migrate/workflows/baselining | 200 | Baseline steps (`migrate diff`, `migrate resolve --applied`), dev-database assumption |
| https://www.prisma.io/docs/orm/prisma-migrate/workflows/development-and-production | 200 | `migrate dev` vs `migrate deploy`, shadow database, drift definition, `migrate reset` behavior |
| https://www.prisma.io/docs/orm/prisma-migrate/workflows/prototyping-your-schema | 200 | `db push`: no history, data-loss flag, prototyping only |
| https://www.prisma.io/docs/orm/prisma-migrate/workflows/customizing-migrations | 200 | `--create-only` draft edits (rename, expand and contract, 1-1 direction) |
| https://www.prisma.io/docs/orm/prisma-schema/data-model/unsupported-database-features | 200 | views unsupported, `Unsupported()`, `dbgenerated`, partial indexes via `where`; CHECK not mentioned |
| https://documentation.red-gate.com/flyway/flyway-concepts/migrations/versioned-migrations | 200 | applied once, in order, checksum history table, do not change migrations in permanent environments |
| https://documentation.red-gate.com/fd/baseline-migrations-273875979.html | 404 | nothing; Flyway baseline claims not adopted |
| https://www.postgresql.org/docs/current/ddl-priv.html | 200 | ownership not grantable, GRANT/REVOKE privileges, PUBLIC defaults |
| https://www.postgresql.org/docs/current/catalog-pg-constraint.html | 200 | `contype` codes (including `n`, `t`), `convalidated`, `pg_get_constraintdef()` |
| https://learn.microsoft.com/en-us/sql/relational-databases/system-catalog-views/sys-indexes-transact-sql | 200 | `has_filter`, `filter_definition` |
| https://learn.microsoft.com/en-us/sql/relational-databases/indexes/create-filtered-indexes | 200 | what a filtered index is; no filter on PK or unique constraints |
| Video "Banco de Dados \| Fundamentos para Vibe Coders #EP2", https://www.youtube.com/watch?v=TL4T9ZESamI | 200, text truncated to the title | Nothing re-verified; the 001/002/003 example and "grandmother's recipe" analogy are the video's, unconfirmed |
| Internal project skill, read earlier for method only; no text, names or figures reused | read locally | the two ORM lessons |

### Reading limits

Pages were read through a summarizing tool. Scripts, SQL and data files: the SQL snippets in the references are the skill's own examples and were not run. Prisma pages describe the tool as served on 2026-11-27; behavior of older versions was not checked.

### Claims not adopted as fact

- Replit CEO promised dev/prod separation: only the handout says so, indirectly; the article does not.
- "`migrate reset` causes total data loss": not on the pages read; replaced by the documented behavior.
- Flyway or other tools' baseline commands (`baselineOnMigrate` and similar): the page was a 404 and the versioned-migrations page does not mention them.
- That Prisma cannot express CHECK constraints: not stated on the pages; the reference says to test the tool and version.
- Catalog views for check constraints and DENY permissions on SQL Server: not read.
- Re-applying grants on tables the migration role creates: inference, not on the privileges page.
- What Flyway does when an applied migration's checksum changes: the page does not say.

## Area 7: query performance

Every URL below was re-fetched and checked during the 2026-11-27 rebuild. Last verified 2026-11-27. "current" PostgreSQL documentation was version 19 on that date; versions 15 to 18 remain supported.

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://www.postgresql.org/docs/current/ddl-constraints.html | 200 (summarizing fetch tool) | Primary and unique keys create an index; a foreign key does not on the referencing columns; referenced side must be indexed |
| https://www.postgresql.org/docs/current/sql-createindex.html | 200 (summarizing fetch tool) | `CONCURRENTLY`: no transaction block, two scans, invalid index on failure, one build per table, no partitioned parents; `INCLUDE` limits; expression index notes (added 2026-11-27) |
| https://www.postgresql.org/docs/current/using-explain.html | 200 (summarizing fetch tool) | Reading `EXPLAIN ANALYZE`, per-loop averages, rows removed by filter, rollback for writes (added 2026-11-27) |
| https://www.postgresql.org/docs/current/queries-limit.html | 200 (summarizing fetch tool) | Offset cost; unique `ORDER BY` for stable pages |
| https://www.postgresql.org/docs/current/functions-comparisons.html | 200 (summarizing fetch tool) | Lexicographic row comparison, null stops the comparison; index use is not stated on the page |
| https://www.postgresql.org/docs/current/indexes-multicolumn.html | 200 (summarizing fetch tool) | Leading equality plus first range limit the scan; three-column advice; skip scan described without a version |
| https://www.postgresql.org/docs/18/release-18.html | 200 (summarizing fetch tool) | Skip scan for multicolumn B-tree is new in 18 (added 2026-11-27) |
| https://www.postgresql.org/docs/current/indexes-partial.html | 200 (summarizing fetch tool) | Implication matching, parameter caveat, many partial indexes warning, partial unique |
| https://www.postgresql.org/docs/current/indexes-index-only-scans.html | 200 (summarizing fetch tool) | Visibility map, `INCLUDE` support, oversized entries, GIN has no index-only scans |
| https://www.postgresql.org/docs/current/indexes-expressional.html | 200 (summarizing fetch tool) | Write cost, same-expression rule, unique on `lower()` |
| https://www.postgresql.org/docs/current/ddl-rowsecurity.html | 200 (summarizing fetch tool) | Per-row evaluation, row-local policies best, sub-select races, bypass rules; no indexing advice or benchmarks |
| https://www.postgresql.org/docs/current/pgstatstatements.html | 200 (summarizing fetch tool) | Preload and restart, query ids, columns, normalization, `track` default, `queryid` stability |
| https://www.postgresql.org/docs/current/sql-insert.html | 200 (summarizing fetch tool) | `ON CONFLICT` target, `EXCLUDED`, atomic outcome, cardinality error, `RETURNING` |
| https://www.postgresql.org/docs/current/populate.html | 200 (summarizing fetch tool) | Bulk loading advice |
| https://www.postgresql.org/docs/current/routine-vacuuming.html | 200 (summarizing fetch tool) | No autovacuum analyze on partitioned parents; visibility map |
| https://wiki.postgresql.org/wiki/Don%27t_Do_This | 200 (summarizing fetch tool) | `NOT IN` and `BETWEEN` pitfalls (added 2026-11-27 as re-read) |
| https://web.dev/articles/vitals | 200 (summarizing fetch tool) | Three Core Web Vitals and thresholds; page last updated 2024-10-31 |
| https://manodeyvin.com.br/p/banco-de-dados-fundamentos-para-vibe | 200 (summarizing fetch tool) | The four measured pairs, the CONCURRENTLY remark; server named only as a VPS plan |
| https://www.youtube.com/watch?v=TL4T9ZESamI | 200 but only navigation text returned | Title only; channel, date and chapters could not be re-verified |
| Third-party skill collection on Postgres and Supabase practices, read for topic coverage only, no text reused (MIT per the collection, not verified) | read locally, not re-fetched | Topic list for the gap table |
| Internal project skill, read for method only, no text, names or figures reused | read locally | Triage order |

### Reading limits

- Pages were read through a summarizing fetch tool, not raw HTML; quotes are paraphrased.
- The documentation fetched is the "current" version (19); statements about older versions rest on the release notes cited.
- No script or data file in this skill was edited or run in this rebuild.

### Claims not adopted

- The author's millisecond figures (58 to 0.37 ms, 151 to 0.64 ms, 104 to 0.15 ms, 232 to 0.18 ms): not reproduced; illustrative only.
- The earlier "2 vCPU, 8 GB" test server: the handout names only a VPS plan, so it is dropped.
- The video's throughput remarks (requests per second): not interpretable, not quoted.
- The internal skill's "about 4x" RLS cost: unverified.
- Planner use of an index for the row-comparison keyset pattern: not stated on the page; check with `EXPLAIN`.
- Indexing advice for RLS policy columns: the documentation gives none; it is the skill's inference.

## Added 2026-12-18: RLS performance, index types, data-access patterns

| Source | Status | Used for |
|---|---|---|
| github.com/supabase/agent-skills, skill `supabase-postgres-best-practices`, commit c9be0e9 (MIT, Copyright (c) 2026 Supabase; licence confirmed through the GitHub API) | read in full for 7 of its reference files (RLS performance, index types, JSONB, full-text search, short transactions, SKIP LOCKED, batch inserts) | topic selection only; ideas restated in own words, SQL rewritten, no text copied |
| PostgreSQL documentation pages listed at the top of each new reference | cited, not re-fetched in this pass | the technical claims; check against your version |

Not adopted: upstream multipliers ("5-10x", "100x+", "10-100x") and the product-specific helper calls; the upstream schema, primary-key, constraint, foreign-key-index, pagination, upsert and N+1 pages were judged already covered by existing references and not re-expressed. Planner caching of a wrapped sub-select (InitPlan) and `provolatile` semantics rest on the PostgreSQL docs, not on a measurement in this pack.

## expand-contract-migrations.md (2026-12-22)

Ideas from the ECC v2.2.3 `database-migrations` skill (MIT, mirror `upstream/ecc`), restated in the pack's own words. Read in full: the v2.2.3 `SKILL.md`, and the diff to a later upstream revision that corrected its lock and rewrite claims (added columns still take an `ACCESS EXCLUSIVE` lock, `NOT NULL` without a default fails on a populated table instead of rewriting it, volatile defaults rewrite). This file follows the corrected facts, not the v2.2.3 wording. The `NOT NULL` via validated check constraint step is from PostgreSQL knowledge, not re-fetched: confirm against the `ALTER TABLE` page for the version in use. Not adopted: the Prisma, Drizzle, Kysely, Django and golang-migrate command sections.
