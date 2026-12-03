# Sources: Twelve-Factor and Cloud-Native Design

Every URL below was re-fetched on 2026-11-27 with WebFetch (Firecrawl unavailable). Last verified 2026-11-27.

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://12factor.net/ | 200 OK | The twelve factor titles; page credited to Adam Wiggins, marked "Last updated 2017", footer copyright 2026 Salesforce, no license stated |
| https://12factor.net/config | 200 OK | Config definition, publish-the-repo test, env vars, named-environments caveat |
| https://12factor.net/build-release-run | 200 OK | Three stages, release IDs, immutability, rollback, build vs run complexity |
| https://12factor.net/processes | 200 OK | Stateless share-nothing, sticky sessions, asset compile, scratch use |
| https://12factor.net/disposability | 200 OK | Fast start, SIGTERM, web and worker shutdown, re-entrant jobs, crash-only |
| https://12factor.net/logs | 200 OK | Unbuffered stdout, environment-side routing, Logplex, Fluentd, Splunk named |
| https://12factor.net/dev-prod-parity | 200 OK | Three gaps, SQLite/PostgreSQL advice, adapter caveat |
| https://kloudease.com/en/blog/12-15-factor-app-cloud-native-standards/ | 200 OK (vendor blog) | Three extra factors, Hoffman attribution, CNCF model mention, telemetry quote |
| https://nextjs.org/docs/app/guides/environment-variables | 200 OK (page lastUpdated 2026-08-25) | `NEXT_PUBLIC_` build-time inlining, frozen values, runtime reads under dynamic rendering |
| https://vite.dev/guide/env-and-mode | 200 OK | `VITE_` exposure, `envPrefix`, secrets warning, `.env.local` |
| Internal placement checklist (earlier draft) | Not re-read | Method only; no names reused |

## Reading limits

- Pages for factors I, II, IV, VII, VIII and XII were not re-fetched; the "typical violation" cells for them are own commentary.
- WebFetch returns a model-written summary of each page, not raw text, so exact wording was not compared.
- The Hoffman book and the CNCF Cloud Native Maturity Model were not read; they are known only through the vendor article.
- No scripts or data files exist in this skill.

## Claims not adopted as fact

- The earlier draft's "Retrieved 2026-11-22" and "(2011/2026)" edition labels: the site is marked last updated 2017.
- A table mapping original factors to extensions (Logs to Telemetry, Config to Credentials, Disposability to Kubernetes needs): not found in the article summary; dropped.
- A claim that an SREaaS provider treats JSON logs with correlation IDs, Prometheus metrics, a health endpoint and an SBOM as prerequisites: not confirmed; dropped.
- "Release is runnable instantly" and "Heroku" as co-author attribution: not confirmed.
- Kubernetes probe, resource and termination-period advice: practice, not a source claim.

---

## Merged from `circuit-breaker-retry-telemetry` (2026-12-03)

# Sources — Circuit Breaker, Retry, Bulkhead and OpenTelemetry

Every URL below was checked during skill authoring (2026-11-22) and re-checked in a from-zero rebuild (2026-11-27). Last verified 2026-11-27.

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker | 200 OK via WebFetch, 2026-11-27 (ms.date 2025-02-05), read in full | Closed, Open, Half-Open states; time-windowed failure counter and consecutive success counter; design considerations; when not to use; 429 free-tier example; retry must respect breaker exceptions |
| https://learn.microsoft.com/en-us/azure/architecture/patterns/retry | 200 OK via WebFetch, 2026-11-27 (ms.date 2024-07-18), read in full | Cancel, retry immediately, retry after delay; idempotency; single-context retry advice; INFO-then-ERROR logging; when not to use |
| https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead | 200 OK via WebFetch, 2026-11-27 (ms.date 2026-03-19), read in full | Consumer and service partitioning, messaging isolation, design considerations, platform controls, Kubernetes example |
| https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ | 301 Moved Permanently to https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter, which returned 200 OK via WebFetch, 2026-11-27 (published 2019-12-05) | Timeout derivation (p99.9), selfish retries, 3^5 = 243 amplification, token bucket (SDK, 2016), breaker caution, jitter for periodic work, idempotency tokens, capped-backoff caveat, TLS timeout anecdote |
| https://azure.microsoft.com/en-us/blog/using-the-retry-pattern-to-make-your-cloud-application-more-resilient/ | 200 OK via WebFetch, 2026-11-27 (2018 blog post) | Cloud hosting does not give resilience by itself; SDK retries; EF Core retry example; Polly and service meshes |
| https://opentelemetry.io/docs/concepts/signals/ | 200 OK via WebFetch, 2026-11-27 | Traces, Metrics, Logs, Baggage supported; Events and Profiles in development or proposal |
| https://opentelemetry.io/docs/concepts/signals/traces/ | 200 OK via WebFetch, 2026-11-27 | Span model, span context, attributes, events vs attributes, links, status, kinds, tracer provider |
| https://opentelemetry.io/docs/concepts/semantic-conventions/ | 200 OK via WebFetch, 2026-11-27 | Purpose and scope of semantic conventions; the page makes no stability statement |
| https://opentelemetry.io/docs/collector/resiliency/ | 200 OK via WebFetch, 2026-11-27 | In-memory queue, file_storage WAL, Kafka; default queue size and 5 minute retry window; metrics to watch; loss scenarios; topology advice |
| https://opentelemetry.io/docs/specs/semconv/http/http-spans/ (added 2026-11-27) | 200 OK via WebFetch | `CLIENT` kind, Error status on 4xx and 5xx, `http.request.resend_count`, `error.type`, stability |
| https://opentelemetry.io/docs/specs/semconv/http/http-metrics/ (added 2026-11-27) | 200 OK via WebFetch | `http.client.request.duration` histogram in seconds, required attributes, cardinality notes |
| https://opentelemetry.io/docs/specs/otel/logs/data-model/ (added 2026-11-27) | 200 OK via WebFetch | Trace context fields on log records, severity ranges |
| https://www.w3.org/TR/trace-context/ (added 2026-11-27) | 200 OK via WebFetch | `traceparent` format, `tracestate`, Recommendation status (2021-11-23 edition) |
| https://www.pollydocs.org/strategies/index.html and https://www.pollydocs.org/pipelines/index.html (added 2026-11-27) | 200 OK via WebFetch | Built-in strategies (retry, circuit breaker, fallback, hedging, timeout, rate limiter); pipeline nesting examples; no stated universal order |
| https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/ (added 2026-11-27) | 200 OK via WebFetch, but both reads returned only site navigation (body truncated); content not read | Nothing; the full, equal and decorrelated jitter formulas were not verified from it |

## Reading limits

- Fetches go through a summarizing model, so quotes are as reported by that summary; recheck a clause before quoting it.
- Firecrawl was not used (no credits); WebFetch only.
- The Azure circuit-breaker page and the Azure caching-related links to other patterns were not followed beyond the pages above.
- No scripts or data files exist in this skill.

## Claims not adopted as fact

- The nesting order Fallback, Retry, Breaker, Timeout and Bulkhead: Polly's pages show nesting in both directions and no universal rule. Kept only as our reasoned default.
- 4xx terminal and 5xx, 429, timeouts retryable: not read from a fetched source; kept as our working rule.
- Full jitter as `random(0, min(cap, base * 2^n))`: our formulation; the original AWS jitter post could not be read.
- `resilience.circuit_breaker.state`, `resilience.retry.attempts`, `resilience.bulkhead.rejected`, `fallback.used`: our own names; no OpenTelemetry convention for them was found in the pages read.
- The earlier draft's "4^4 = 256 attempts" and "3^4 = 81" examples: arithmetic was inconsistent; only the source's 3^5 = 243 is kept.
- The earlier draft's "retry must be inside" or "abort when Open" wording beyond the Azure statement that retry logic should stop when the breaker indicates a non-transient fault.
- Setting span status Error only on ultimate failure: contradicts the HTTP client span convention for each attempt; replaced.

---

## Merged from `parallel-change-expand-contract` (2026-12-03)

# Sources — Parallel Change (Expand and Contract)

Every URL below was checked during skill authoring (2026-11-27), read with WebFetch.

| Source | Retrieved status | What it contributed |
|---|---|---|
| [Danilo Sato, "Parallel Change" on Martin Fowler's site](https://martinfowler.com/bliki/ParallelChange.html) | 200 OK, dated 13 May 2014 | Three phases (expand, migrate, contract), Kerievsky credit (2006, talk 2010), Grid example, applications (refactoring, database, deployments, remote APIs), feature flag and branch by abstraction companions, caveats. |
| [Prisma Data Guide, The Expand and Contract Pattern](https://www.prisma.io/dataguide/types/relational/expand-and-contract-pattern) | 200 OK, no publication date on the page | Seven steps, table-split example, dual writes, rollback limits, nullable or defaulted new columns. |
| [Prisma docs, expand-and-contract migrations](https://www.prisma.io/docs/guides/database/data-migration) | 200 OK; the page targets Prisma ORM 8, labeled a release candidate, and links an ORM 7 version | Boolean-to-enum example, `check` and `dataTransform` semantics, transaction and retry behavior, the write gap between expand and contract, tool warnings. |
| [PostgreSQL docs, ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html) (added 2026-11-27) | 200 OK, "current" version | ADD COLUMN default and rewrite rules, SET NOT NULL scan and CHECK shortcut, NOT VALID and VALIDATE CONSTRAINT locks, DROP COLUMN behavior. |

## Reading limits
- The previous text said it was retrieved on 2026-11-22; it was re-read in full on 2026-11-27 and corrected as listed below.
- The Prisma pages were read as summaries from WebFetch, not word for word; Prisma command names are version-specific.
- PostgreSQL behavior is quoted for "current"; the page names no release for the rewrite rules, so older servers were not checked. MySQL, SQL Server and other engines were not read.
- No scripts or SQL files exist in this skill to re-verify; the two SQL sketches are the author's own illustrations and were not executed.

## Claims not adopted as fact
- "Origin of the pattern (Danilo Sato)": Sato wrote the article; the page credits Kerievsky with the technique.
- "Dual-writing guarantees rollback": the Prisma guide says rollback can lose data after reads cut over.
- "Prisma docs describe throttled backfill, avoiding table locks and zero-query monitoring": neither Prisma page covers batching, throttling, locks or monitoring; these are this skill's design (inference).
- "Database triggers vs application dual-writes": the Data Guide does not mention triggers.
- "Kafka or RabbitMQ event payload changes": no source read; kept only as a labeled inference.
- "500 rows per batch": an example number with no source; removed.
- Whether the Prisma Data Guide is still current: it carries no date.

## ECC synthesis merge (2026-12-01)

Idea only, restated in own words; no source text copied. Licence: marked "ok" in the ficha.

| Origin id | Ficha | Adopted | Not adopted |
|---|---|---|---|
| `database-migrations` (skill) | idea-level observation notes (not published), "MERGE / REJECT (resumo)" | Forward-only production history (rule 3); concurrent index builds and batched backfill outside the DDL transaction (rule 5, playbook section). The concurrency facts come from general PostgreSQL knowledge and were not re-fetched; marked so in the playbook | Per-ORM checklists |
