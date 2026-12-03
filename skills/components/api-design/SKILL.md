---
name: api-design
description: "Design and review HTTP APIs and their request-handling edge: REST resource naming, method semantics, status codes, cursor pagination, filtering and sorting; API gateways and reverse proxies (RFC 9110 forwarding, 502/503/504, edge offloading); HTTP, message and UI routing (Front Controller, L7, EIP); middleware and interceptor chains (ordering, short-circuiting); and rate limiting/throttling (token/leaky bucket, sliding window, bulkheads, load shedding, 429/Retry-After). Not for executable OpenAPI/AsyncAPI CI checks (use `arc42-api-contracts-architecture`), error bodies (use `error-handling-problem-details`), breaking-change rollout or caller retries (use `twelve-factor-cloud-native`), client-shaped BFFs (use `bff-pattern`), auth policy (use `authn-authz-guard`), caching (use `caching-strategies`) or DB review (use `database-audit`). Use when designing or reviewing REST endpoints, pagination, edge gateways, routers, middleware pipelines, or rate limits."
---

# API Design, Edge Gateway, Routing, Middleware & Rate Limiting

One idea: **an API is a contract that outlives its first client — keep resource design, edge forwarding, destination routing, middleware ordering, and admission control governed by explicit, non-overlapping rules.**

## Modes / Use cases

| Mode | Focus | Where to go |
|---|---|---|
| **REST API design & review** (core) | Resource naming, HTTP methods, status codes, pagination, filtering, sorting, findings-with-fixes review | Follow sections 1–5 below |
| **API gateway & reverse proxy** | RFC 9110 forwarding (`Connection`, `Via`, loops, non-idempotent retries), `502`/`503`/`504`, edge offloading without business logic | Read [API gateway & reverse proxy](references/mode-api-gateway-reverse-proxy.md) when designing or reviewing edge proxies, gateways, or upstream status mapping |
| **Routing (HTTP, message, UI)** | Single destination decision: Front Controller, L7 gateway routing, EIP Content-Based Router / Splitter / Recipient List, SPA router | Read [Router & front controller](references/mode-router-front-controller-routing.md) when designing route tables, Front Controllers, or message/UI routing |
| **Middleware & interceptor chain** | Ordered cross-cutting pipeline (Chain of Responsibility), Message Filter, short-circuiting, response-started hazards | Read [Middleware & interceptor chain](references/mode-middleware-interceptor-chain.md) when ordering cross-cutting handlers or debugging pipeline side effects |
| **Rate limiter & throttler** | Admission control by bottleneck resource, token/leaky bucket, sliding window, concurrency bulkheads, load shedding, `429`/`Retry-After` | Read [Rate limiter & throttler](references/mode-rate-limiter-throttler.md) when choosing limit algorithms, counter placement, or overload protection |

Boundaries (link, do not restate): error body shape and leak-safe responses are `error-handling-problem-details`. Versioning and removal without breaking clients (expand, migrate, contract) and caller retry/backoff are `twelve-factor-cloud-native`. Executable specs (OpenAPI, validation, breaking-change diffs in CI) are `arc42-api-contracts-architecture`. Client-specific aggregation gateways are `bff-pattern`. Input parsing and boundary DTOs are `validator-input-parser`; authentication and authorization decisions are `authn-authz-guard`; caching is `caching-strategies`; DB query/index review is `database-audit`.

## 1. Resources and methods

- **Nouns for resources, plural for collections** (`/orders`, `/orders/{id}`); pick one casing and one id style for the whole API and keep it.
- **Hierarchy shows ownership, not every relation.** Nest one level when the child cannot exist without the parent (`/orders/{id}/lines`); beyond that, give the child its own top-level path and filter by parent.
- **Methods carry the semantics:** `GET` reads and is safe; `PUT` replaces and is idempotent; `PATCH` changes part; `DELETE` removes and is idempotent; `POST` creates or runs a non-idempotent action. A verb in the path (`/createOrder`) is a smell; a genuine action with no resource shape may be a sub-resource (`POST /orders/{id}/cancellations`).
- `GET` must not change state. A non-idempotent create that clients retry needs an idempotency key (`write-integrity-fix`).

## 2. Status codes: one right answer per case

| Case | Code |
|---|---|
| Read ok | `200` |
| Created; return the new resource's location | `201` (+ `Location`) |
| Accepted for async work, not done yet | `202` (+ a status resource) |
| Success with no body | `204` |
| Malformed syntax or wrong type | `400` |
| Not authenticated / not allowed | `401` / `403` |
| Resource or route absent | `404` |
| Method not supported on the resource | `405` |
| State conflict, duplicate, version mismatch | `409` (or `412` with preconditions) |
| Well-formed but fails a rule | `422` |
| Too many requests | `429` (+ `Retry-After`) |

Rules: success and failure never share `200`; do not use `404` to hide `403` unless existence is itself secret; never return `500` for a caller mistake. Pick `400` vs `422` once and apply it everywhere. Body shape for every non-2xx: `error-handling-problem-details`. Edge upstream codes (`502`/`503`/`504`): see [API gateway & reverse proxy](references/mode-api-gateway-reverse-proxy.md).

## 3. Collections: pagination, filters, sorting

1. **Every collection endpoint is paginated** with a documented default and a hard maximum page size; an unbounded list is a finding.
2. **Prefer cursor (keyset) paging** for large or changing data: the client passes an opaque cursor, the server orders by a unique, stable key. Offset and page number are acceptable only for small, slow-changing sets, since deep offsets are slow and skip or repeat rows when data changes (database side: `database-audit`).
3. **Response contract is fixed:** items, the cursor or link for the next page, and a clear end signal; add a total count only if it is cheap and say that it is optional.
4. **Filters are named query parameters** on the collection, same names as the fields they filter, combined with AND; document multi-value and range syntax once and reuse it. Unknown filter or sort names return `400`, never a silently ignored parameter.
5. **Sorting is explicit and always has a tie-breaker** (the unique key) so pages are deterministic.
6. Changing page size, sort or filters mid-traversal must invalidate or be ignored by an old cursor, not corrupt it.

## 4. Edge, routing, pipeline & admission control (summary)

- **Gateway / proxy:** offload TLS, token validation, logging, and protocol translation at the edge, never business logic; strip hop-by-hop headers, add `Via`, never auto-retry non-idempotent requests ([mode-api-gateway-reverse-proxy.md](references/mode-api-gateway-reverse-proxy.md)).
- **Routing:** isolate the destination decision ("where does this go?") in one table-driven Front Controller, L7 router, or EIP router with no hidden bypass routes ([mode-router-front-controller-routing.md](references/mode-router-front-controller-routing.md)).
- **Middleware:** keep cross-cutting handlers ordered explicitly, short-circuit early when possible, and never mutate headers or call `next` after the response has started ([mode-middleware-interceptor-chain.md](references/mode-middleware-interceptor-chain.md)).
- **Rate limiting:** limit the resource that saturates first (RPS, concurrency, cost weight), pick the matching algorithm and counter placement, and return `429` with `Retry-After` ([mode-rate-limiter-throttler.md](references/mode-rate-limiter-throttler.md)).
- **Versioning & errors:** prefer additive change (`twelve-factor-cloud-native`); use one error shape (`error-handling-problem-details`).

## 5. Review output

Return a list of findings, each: endpoint or layer, rule broken, why it hurts a client, proposed fix, severity. Group by endpoint/component, then by rule. A finding without a proposed fix is not done. Review both the spec and observed behaviour (`arc42-api-contracts-architecture` covers drift checks).

## Gotchas

- Mixing `/user/{id}` and `/orders` plural styles within one API, or returning `200` with `{"success": false}`.
- Offset pagination on a growing table, unbounded page sizes, or silently ignoring unknown filter/sort names.
- A retried `POST` creating duplicates, or a gateway auto-retrying non-idempotent requests.
- Business logic creeping into an API gateway or Front Controller, or hiding upstream `502`/`504` behind `500`.
- Middleware mutating headers after `Response.HasStarted`, or RPS limits that miss a concurrency bottleneck.

## Quick Decision Checklist

- [ ] Resource nouns, one casing, plural collections, shallow nesting, semantic methods (`GET` safe)?
- [ ] Single right status code per case (`400` vs `422` consistent; `502`/`503`/`504` preserved at edge)?
- [ ] Every collection paginated (default + max), cursor-paged with stable tie-breaker, unknown filters/sorts rejected?
- [ ] Gateway free of business logic, hop-by-hop stripped, routing isolated, middleware ordered safely?
- [ ] Rate limits target the first-saturating resource with documented `429` + `Retry-After`?
- [ ] Errors, versioning, auth, and specs linked to their owner skills, not restated?
- [ ] Review output lists findings with a concrete fix each?

## Deep references

- [API gateway & reverse proxy](references/mode-api-gateway-reverse-proxy.md) — read when designing or reviewing edge proxies, RFC 9110 forwarding, upstream `502`/`503`/`504`, or edge offloading.
- [Router & front controller](references/mode-router-front-controller-routing.md) — read when designing HTTP Front Controllers, L7 gateway route tables, EIP message routers, or SPA routing.
- [Middleware & interceptor chain](references/mode-middleware-interceptor-chain.md) — read when building or ordering Chain of Responsibility / middleware pipelines or Message Filters.
- [Rate limiter & throttler](references/mode-rate-limiter-throttler.md) — read when choosing rate-limit/throttling algorithms, distributed counters, bulkheads, or load shedding.
- [Trigger evals](references/trigger-evals.md) — read when tuning or checking the description.
- [Sources](references/sources.md) — read for neighbour coverage measurement, baseline gaps, origin, licence, and unadopted claims.
- [references/aspnetcore-middleware-pipeline-order.md](references/aspnetcore-middleware-pipeline-order.md) — read when you need ASP.NET Core Middleware Pipeline and Ordering.
- [references/chain-of-responsibility-and-message-filter.md](references/chain-of-responsibility-and-message-filter.md) — read when you need Chain of Responsibility and Message Filter.
- [references/client-side-history-routing.md](references/client-side-history-routing.md) — read when you need Client-Side Routing with the History API.
- [references/client-side-rate-limiting-and-capacity-leasing.md](references/client-side-rate-limiting-and-capacity-leasing.md) — read when you need Client-Side Rate Limiting and Capacity Leasing.
- [references/eip-message-routing-patterns.md](references/eip-message-routing-patterns.md) — read when you need EIP Message Routing Patterns.
- [references/front-controller-and-gateway-routing.md](references/front-controller-and-gateway-routing.md) — read when you need Front Controller and Gateway Routing.
- [references/gateway-offloading-and-aggregation.md](references/gateway-offloading-and-aggregation.md) — read when you need Gateway Offloading and Aggregation.
- [references/rfc9110-intermediaries-and-status-codes.md](references/rfc9110-intermediaries-and-status-codes.md) — read when you need RFC 9110: Intermediaries, Forwarding and Status Codes.
- [references/stripe-limiters-and-load-shedding.md](references/stripe-limiters-and-load-shedding.md) — read when you need Stripe's Four Limiters, Priorities and Rollout.
- [references/throttling-strategies-and-algorithms.md](references/throttling-strategies-and-algorithms.md) — read when you need Throttling Strategies, Algorithms and Server-Side Considerations.
