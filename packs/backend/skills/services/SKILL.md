---
name: services
description: "Use when building or reviewing a backend service or HTTP API: endpoints, status codes, pagination, API versioning, rate limits, auth, retries, NestJS or Node routes, a file-result cache, or ranking a feed. Covers sizing, contracts, tenant scoping, safe writes, error shape and top-K pipelines. Not for MCP servers (`mcp-servers`) or database tuning (`databases`)."
---

# Backend services

One idea: fix the contract, the tenant boundary and the failure behavior before writing routes.

> **Kind:** procedure, model-invoked. **Role:** service engineer; it proves behavior through real requests.

## 1. Size before choosing

State, or ask for: peak requests per second and read/write mix, tenancy model, data sensitivity (public, internal, personal, health, card), latency and availability targets, acceptable data loss (RPO) and recovery time (RTO), team size.

Default to one modular deployable on one relational database. Split a service out only when at least two hold: conflicting scaling profiles, a required isolation or compliance boundary, or separate teams already blocked on each other's releases. Keep the existing stack; a new one needs a reason the current one fails.

Done when: each recommendation names the targets it serves and the assumptions it rests on.

## 2. Write the contract

One versioned artifact per boundary (OpenAPI, AsyncAPI, Protocol Buffers, JSON Schema) is the authority. Change it first, then regenerate types, then change provider and consumers. Read [references/http-contract.md](references/http-contract.md) when designing or reviewing endpoints, status codes, errors, pagination, versioning, or a change two sides build in parallel.

Done when: required, nullable, enum, error and compatibility behavior is written for every operation touched.

## 3. Enforce identity at every object

- Tenant and user come from the verified credential, never from body, query or path.
- Every by-ID read and write filters by owner or tenant in the same query. A guard that checks only the role leaves other tenants' rows reachable.
- Routes parse and authorize; services hold rules; repositories are the only place with SQL. Responses are built from an explicit field list, never the stored entity.

Read [references/auth.md](references/auth.md) when touching tokens, sessions, passwords, OAuth or permission checks.

Done when: a test shows tenant A receives the documented refusal for tenant B's object on each route.

## 4. Make writes survive retries and crashes

- A write a client may repeat takes an idempotency key stored under a unique constraint, with the result saved in the same transaction.
- A database change plus a message needs an outbox row in that transaction, not two independent calls.
- An in-process array or unawaited promise is not a job queue: a restart or serverless freeze loses it.
- Every outbound call has a timeout. Retry only transient failures (network, 429, 502, 503, 504) on idempotent calls, with capped attempts, jitter and `Retry-After`.
- A stored procedure that catches all errors and returns `{success:false}` looks successful to a caller that checks only the transport error. Let it raise.

Done when: "runs twice" and "stops halfway" each have a stated end state.

## 5. Protect capacity

Read [references/rate-limiting.md](references/rate-limiting.md) when adding or reviewing limits, quotas or 429 handling. Read [references/caching-and-ranking.md](references/caching-and-ranking.md) when caching expensive results or assembling a ranked top-K list (feed, triage, reranker).

Done when: each expensive route has a bound (rate, concurrency or size) and the behavior when a dependency is down.

## 6. Prove it on the running service

Call the real endpoint: success, invalid input, missing credential, foreign object, duplicate write, over-limit. Validate the actual response against the contract artifact, since static types accept a cast that hides wrong data. For NestJS specifics read [references/nestjs.md](references/nestjs.md) when the service uses it.

Done when: those calls and their outputs are recorded.

## Gotchas

- Turning a synchronous function `async` to await its work changes its contract: callers that read the result get a promise. Keep the signature asked for, or change every caller with it.
- Offset paging slows with depth and skips or repeats rows while data changes.
- IDs above 2^53 lose digits in JavaScript: the database driver must return them as string or bigint; converting after parsing is too late.
- `jwt.verify` without an explicit algorithm list, issuer and audience accepts more tokens than intended.
- Per-process rate counters multiply by instance count and reset on deploy.
- Raw validation or database errors in responses leak internals; log them with a request ID and return a stable code.

## Quick Decision Checklist

- [ ] Sizing assumptions stated
- [ ] One authoritative contract, changed before code
- [ ] Every by-ID access scoped by tenant, with a cross-tenant test
- [ ] Writes safe to repeat; no in-memory jobs that must not be lost
- [ ] Timeouts, bounded retries and limits defined
- [ ] Real requests exercised, refusals included

Read [references/sources.md](references/sources.md) when auditing where these rules came from.
