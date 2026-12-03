# Trigger evals: api-design

Authored as a held-out set; not yet run through a scored trigger eval.

## Should trigger
1. "Review the endpoints of this orders service and tell me what is inconsistent." Expected: this skill.
2. "How do I paginate and filter this listing so clients don't break when data changes?" Expected: this skill.
3. "How do I version my API without breaking existing clients?" Expected: this skill, linking `parallel-change-expand-contract`.

## Near-miss (should not trigger)
1. "What should the 422 error body look like?" Expected: `error-handling-problem-details`.
2. "Write an OpenAPI spec and fail CI on breaking changes." Expected: `arc42-api-contracts-architecture`.
3. "Which rate limiting algorithm fits our public API?" Expected: `rate-limiter-throttler`.
4. "Our gateway returns 502 on upstream timeouts; what should it return?" Expected: `api-gateway-reverse-proxy`.
5. "Page 800 of our feed is slow in Postgres." Expected: `database-audit`.

---

## Merged from `api-gateway-reverse-proxy` (2026-12-03)

# Trigger evals — api-gateway-reverse-proxy

Last verified 2026-11-27. Hand-written prompts; not run against a host.

Should trigger (expected skill: `api-gateway-reverse-proxy`):
1. "We terminate TLS at an nginx in front of five services. What should the proxy do, and what should stay in the services?"
2. "Our custom proxy returns 500 whenever the backend is slow, and it retries POSTs. What should it return and retry?"
3. "Backends see the proxy's IP instead of the client's. How do we pass the client context safely?"

Near-miss (expected skill in brackets):
1. "Mobile and web need different payloads from the same services; who should own the API?" [`bff-pattern`]
2. "Route /orders/* to the orders service and send unmatched messages to a dead-letter channel." [`router-front-controller-routing`]
3. "Pick a token bucket or a sliding window for per-user limits." [`rate-limiter-throttler`]

---

## Merged from `router-front-controller-routing` (2026-12-03)

# Trigger evals — router-front-controller-routing

Last verified 2026-11-27. Hand-written prompts; not run against a host.

Should trigger (expected skill: `router-front-controller-routing`):
1. "Orders go to different inventory systems depending on item type, and unknown types must not vanish. How do I design the router?"
2. "My single-page app's Back button leaves the site. How should pushState, replaceState and popstate be wired?"
3. "We want to send 10 percent of /search traffic to v2 and roll back by config. Where does that decision live?"

Near-miss (expected skill in brackets):
1. "Terminate TLS, validate tokens and rate limit at the edge." [`api-gateway-reverse-proxy`]
2. "Order logging, auth and compression steps in an ASP.NET Core pipeline." [`middleware-interceptor-chain`]
3. "Should mobile and web have separate backend APIs?" [`bff-pattern`]

---

## Merged from `middleware-interceptor-chain` (2026-12-03)

# Trigger Evals: middleware-interceptor-chain

Last verified 2026-11-27. Check the description against these before editing it.

## Should trigger

1. "My CORS preflight returns 401 in ASP.NET Core; where should UseCors go relative to UseAuthentication?" -> middleware-interceptor-chain
2. "I need a custom middleware that logs a correlation id before and after every request." -> middleware-interceptor-chain
3. "Should I model these validation steps as a chain of handlers, decorators or filters?" -> middleware-interceptor-chain

## Near misses

1. "Pick which handler gets this command based on its type." -> `router-front-controller-routing`
2. "Terminate TLS and aggregate three backends at the edge." -> `api-gateway-reverse-proxy`
3. "Choose a token bucket vs sliding window for the API." -> `rate-limiter-throttler`

---

## Merged from `rate-limiter-throttler` (2026-12-03)

# Trigger Evals: rate-limiter-throttler

Last verified 2026-11-27. Check the description against these before editing it.

## Should trigger

1. "Our public API gets hammered by one tenant; add per-tenant limits and return proper 429s." -> rate-limiter-throttler
2. "Bulk-load 10k records into a database that throttles us; how do I pace the calls?" -> rate-limiter-throttler
3. "Under overload, how do we drop low-priority traffic first without flapping?" -> rate-limiter-throttler

## Near misses

1. "Where in the ASP.NET pipeline does UseRateLimiter go?" -> `middleware-interceptor-chain`
2. "Retry failed calls with jittered backoff." -> `circuit-breaker-retry-telemetry`
3. "Cache expensive query results to cut database load." -> `caching-strategies`
