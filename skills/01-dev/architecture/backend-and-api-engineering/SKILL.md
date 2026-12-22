---
name: backend-and-api-engineering
description: "Design, scaffold, and harden backend services and REST/GraphQL/gRPC APIs: size workload assumptions first (read/write ratio, p99 QPS, tenancy, PII/PHI tier, SLO/error budget, RPO/RTO), pick a modular monolith or service topology, shape OpenAPI/Zod boundary validation, auth (OAuth 2.1/JWT/RBAC + Argon2id), safe ORM/PostgreSQL queries (N+1/indexes), and error taxonomies. Not for read-only database health audits (`database-audit` or `database-diagnostics`), high-level module seams alone (`architect`), or language-only rules (`typescript-best-practices`, `rust-best-practices`). Use when scaffolding a new backend or fullstack API, designing REST/GraphQL contracts, picking a backend stack (Express/Fastify, FastAPI, Django, NestJS, Go, Rust), hardening auth/rate limits, or fixing slow N+1 backend endpoints."
---

# Backend and API Engineering

One idea: **lock workload assumptions, tenant boundaries, and typed external contracts before scaffolding routes or queries, and default to a modular monolith over premature microservices.**

## 1. Size the workload before picking stack or topology

State or ask for these five constraints before locking a stack, cache, or service split:

1. **Traffic & read/write mix:** projected 1-year p99 QPS and read/write ratio.
2. **Tenancy model:** single-tenant, shared multi-tenant (row-level tenant key), or isolated multi-tenant.
3. **Data sensitivity tier:** public, internal, PII, PHI, or PCI (drives encryption, audit logs, and key isolation).
4. **Reliability & recovery floor:** latency SLO (p50/p95/p99), uptime target, RPO, and RTO.
5. **Team size & cadence:** fewer than ~25 engineers strongly favors one modular monolith on PostgreSQL rather than distributed RPC hops.

Done when every recommendation lists its latency, SLO, and recovery targets alongside the chosen stack.

## 2. Choose the default stack cleanly

| Context | Default stack | Swap when |
|---|---|---|
| TypeScript web/API team | Fastify 5 + TypeScript + PostgreSQL + Zod | NestJS when decorators/DI conventions already dominate; Hono on edge runtimes |
| Python data/async APIs | FastAPI + Pydantic v2 + SQLAlchemy/asyncpg | Django + DRF when built-in admin, CMS, and ORM batteries save weeks |
| High-concurrency / low-latency service | Go (`chi`/`gin`) or Rust (`axum`) + SQLx | Only extract out of a monolith when scaling or deploy isolation requires it |

Thin vertical slice rule: build one end-to-end authenticated resource (schema -> repository -> service -> controller -> integration test) before multiplying endpoints. Read [references/stack-and-slo-sizing.md](references/stack-and-slo-sizing.md) when evaluating monolith splits, caching, or Django/ORM tuning.

## 3. Enforce contract, auth, and persistence boundaries

- **Layering:** routes/controllers only parse, validate, call auth guards, and map domain results to HTTP responses; domain/business rules stay out of ORM models and route handlers; repositories never leak raw DB errors to clients.
- **Validation & error envelope:** validate every request body, query, and param with a runtime schema at the boundary (e.g., Zod or Pydantic); return consistent structured errors (such as RFC 9457 `ProblemDetails` or `{ error: { code, message, details }, meta: { requestId } }`) with exact status codes (`400`, `401`, `403`, `404`, `409`, `429`).
- **Auth & abuse controls:** hash passwords with Argon2id, use short-lived access tokens (`RS256`/`EdDSA`) or opaque session tokens from env/vaults (never hardcoded secrets), use OAuth 2.1 + PKCE for delegated flows, verify object/tenant ownership on every by-ID query (`SELECT ... WHERE id = $1 AND tenant_id = $2`), and apply rate limits plus security headers before expensive handlers.
- **Database hygiene:** use parameterized queries strictly; index equality/composite filters (`(tenant_id, status)`), watch Django/ORM N+1 traps (`select_related` for FK/O2O, `prefetch_related` for M2M/reverse FK), and defer schema health deep-dives to `database-audit`.

Read [references/api-contracts-and-auth.md](references/api-contracts-and-auth.md) when implementing auth middleware, pagination, rate limiting, or migration safety checks.

## Gotchas

- **Offset pagination degrades at depth:** prefer cursor/keyset pagination on ordered tables with millions of rows.
- **Rate limiters keyed only by body email or client headers are bypassable:** validate at edge/IP + account principal and ignore spoofed `X-Forwarded-For` unless behind trusted proxies.
- **Shared dev/prod migrations or unscoped ORM updates corrupt data:** always pair schema changes with reversible forward/down checks and test queries against realistic tenant fixtures (`tdd`).

## Quick Decision Checklist

- [ ] Workload assumptions (QPS, read/write, tenancy, sensitivity, SLO/RPO/RTO) stated?
- [ ] Stack justified with a vertical slice plan before broad scaffolding?
- [ ] Boundary validation, structured errors, tenant-scoped queries, and Argon2id/auth enforced?
- [ ] N+1 traps checked (`EXPLAIN ANALYZE` or ORM eager loading) and DB/security handoffs routed to `database-audit` / `interrogate`?

## Deep references

- [references/stack-and-slo-sizing.md](references/stack-and-slo-sizing.md): workload sizing heuristics, modular monolith vs service triggers, Django/FastAPI/Node tradeoffs, and fullstack integration boundaries. Read when choosing stack or sizing SLOs.
- [references/api-contracts-and-auth.md](references/api-contracts-and-auth.md): layered scaffold layout, error taxonomy, OAuth 2.1/JWT/Argon2id defaults, rate limits, and query/pagination rules. Read when wiring routes, auth, or repositories.
- [references/rate-limiting.md](references/rate-limiting.md): where to limit, key choice, algorithm table, 429/`Retry-After`/RateLimit contract, client backoff, distributed counters, fail-open vs fail-closed, metrics and tests. Read when designing or reviewing API rate limits, quotas, throttling, or 429 handling.
- [references/sources.md](references/sources.md): synthesis provenance and design decisions. Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
- [references/consumer-first-contract-change.md](references/consumer-first-contract-change.md): one authoritative contract per boundary, consumer-job design, change order, provider and consumer verification against the same artifact. Read when a frontend and a backend (or two services) change one boundary in parallel and fields drift.
