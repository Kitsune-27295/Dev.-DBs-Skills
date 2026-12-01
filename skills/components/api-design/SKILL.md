---
name: api-design
description: "Design and review production REST-style HTTP APIs consistently, owning only what neighbours leave open: resource naming and method semantics, the right status code per case, a stable pagination and filtering contract, and a findings-with-fixes review checklist that links out for errors, versioning and limits. Framework-neutral. Not for executable contract artefacts and CI drift checks (use `arc42-api-contracts-architecture`), error body format (use `error-handling-problem-details`), breaking-change rollout (use `parallel-change-expand-contract`), limit algorithms (use `rate-limiter-throttler`), edge proxy behaviour (use `api-gateway-reverse-proxy`) or schema, index and query review of the database behind the API (use `database-audit`). Use when reviewing a service's endpoints, deciding how to paginate and filter a listing, or asking how to version without breaking clients."
---

# API Design Review (REST-style)

One idea: **an API is a contract that outlives its first client, so names, codes, paging and filters must follow one predictable rule set that a reviewer can check endpoint by endpoint.**

Boundaries (link, do not restate): error body shape and leak-safe responses are `error-handling-problem-details`. Versioning and removal without breaking clients (expand, migrate, contract) is `parallel-change-expand-contract`. Rate limit algorithms and `429` behaviour are `rate-limiter-throttler`; this skill only requires that limits are documented. Executable specs (OpenAPI, validation, breaking-change diffs in CI) are `arc42-api-contracts-architecture`. Edge status codes (`502`, `503`, `504`), proxies and retries are `api-gateway-reverse-proxy`. Input checking is `validator-input-parser`; authentication and authorization decisions are `authn-authz-guard`.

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
| Too many requests | `429` |

Rules: success and failure never share `200`; do not use `404` to hide `403` unless existence is itself secret; never return `500` for a caller mistake. Pick `400` vs `422` once and apply it everywhere. Body shape for every non-2xx: `error-handling-problem-details`.

## 3. Collections: pagination, filters, sorting

1. **Every collection endpoint is paginated** with a documented default and a hard maximum page size; an unbounded list is a finding.
2. **Prefer cursor (keyset) paging** for large or changing data: the client passes an opaque cursor, the server orders by a unique, stable key. Offset and page number are acceptable only for small, slow-changing sets, since deep offsets are slow and skip or repeat rows when data changes (database side: `database-audit`).
3. **Response contract is fixed:** items, the cursor or link for the next page, and a clear end signal; add a total count only if it is cheap and say that it is optional.
4. **Filters are named query parameters** on the collection, same names as the fields they filter, combined with AND; document multi-value and range syntax once and reuse it. Unknown filter or sort names return `400`, never a silently ignored parameter.
5. **Sorting is explicit and always has a tie-breaker** (the unique key) so pages are deterministic.
6. Changing page size, sort or filters mid-traversal must invalidate or be ignored by an old cursor, not corrupt it.

## 4. Versioning, errors, limits: link out

- **Versioning and deprecation:** prefer additive change; when a break is unavoidable, follow `parallel-change-expand-contract`. Choose one visible version mechanism (path or header), state the deprecation policy and announce removal dates before contracting.
- **Errors:** one shape across the API: `error-handling-problem-details`.
- **Limits:** document the quota and the `429` and `Retry-After` behaviour; the algorithm and the numbers belong to `rate-limiter-throttler`.

## 5. Review output

Return a list of findings, each: endpoint, rule broken (section above), why it hurts a client, proposed fix, severity. Group by endpoint, then by rule. A finding without a proposed fix is not done. Review the spec and the observed behaviour: they can differ (`arc42-api-contracts-architecture` covers drift checks).

## Gotchas

- Mixing `/user/{id}` and `/orders` plural styles within one API.
- `200` with `{"success": false}` in the body.
- Offset pagination on a table that grows during the traversal.
- A filter that is ignored because of a typo, returning the full unfiltered list.
- A `POST` retried by clients that creates duplicates.
- Page size with no maximum, so one call can dump the table.

## Quick Decision Checklist

- [ ] Resource nouns, one casing, plural collections, shallow nesting?
- [ ] Methods match semantics; `GET` is safe; no verbs in paths without reason?
- [ ] Each case returns the single right status code, `400` vs `422` chosen once?
- [ ] Every collection paginated, with a default and a maximum page size?
- [ ] Cursor paging with a unique, stable sort key (or offset justified)?
- [ ] Filters and sorts are named, validated, and reject unknown names?
- [ ] Errors, versioning and limits link to their owner skills, not restated?
- [ ] Output is findings with a fix each?

## Deep references

- [Trigger evals](references/trigger-evals.md) - read when tuning or checking the description.
- [Sources](references/sources.md) - read for the neighbour coverage measurement, baseline gaps, origin, licence and claims not adopted.
