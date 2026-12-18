# Rate limiting for HTTP APIs

Decide what to limit, by which key, with which algorithm, and what the client sees. Standards cited here are listed in `sources.md`. Numbers below are examples to size, not defaults to copy.

Contents: 1 Where to limit, 2 Key choice, 3 Algorithm choice, 4 Response contract, 5 Client behavior, 6 Distributed concerns, 7 Observability, 8 Test checklist.

## 1. Where to limit

| Layer | Good at | Blind to |
|---|---|---|
| Edge / gateway / WAF | Cheap rejection of floods and scans before app cost; per-IP and per-credential-class caps | Business meaning (tenant plan, endpoint cost) |
| Application middleware | Per-user, per-tenant and per-route quotas; cost-weighted requests | Traffic that never reaches the app |
| Dependency guard (DB pool, queue, third party) | Protecting the scarce resource itself | Who caused the load |

Use layers together: a coarse edge cap, a per-principal app limit, and a concurrency cap on the endpoints that are expensive. Rate limiting is not authorization and not DDoS defense; RFC 6585 section 7.2 itself notes that answering every flood request with a 429 costs resources and dropping connections may be better.

## 2. Key choice

- Pick the key that matches who you are protecting others from: authenticated tenant or user first, API key next, source IP only for anonymous traffic.
- Pre-auth endpoints (login, password reset, signup) need two keys at once: source IP and the target account, so one attacker cannot lock out a victim and one account cannot be sprayed from many IPs. Respond identically for known and unknown accounts.
- Never key on a client-supplied value that the client can rotate: `X-Forwarded-For` unless set by your own trusted proxy, request-body e-mail alone, a self-chosen header. Take the client address from the last trusted hop.
- Shared NAT and mobile carriers put many users behind one IP: give anonymous IP limits generous headroom and prefer the account key once known.
- Put the tenant id from the validated credential in the key, never from the payload or route.
- Keep key cardinality bounded (a hash of the principal, a TTL on every counter) so an attacker cannot exhaust limiter memory.

## 3. Algorithm choice

| Algorithm | Behavior | Strength | Weakness | Pick when |
|---|---|---|---|---|
| Fixed window | Counter reset each interval | Simplest, one counter | Up to 2x the limit across a window boundary | Coarse daily or hourly quotas |
| Sliding window (log) | Timestamps of recent requests | Exact | Memory grows with the limit | Small limits needing precision |
| Sliding window (counter) | Weighted blend of current and previous window | Cheap, close to exact | Approximation | Default for per-key request caps at scale |
| Token bucket | Tokens refill at a steady rate up to a capacity; one per request | Allows controlled bursts, two knobs (rate, burst) | Burst can still hit the backend | Public APIs where short spikes are normal; Stripe describes using it for its request limiter |
| Leaky bucket | Queue drained at a fixed rate | Smooth output to the backend | Adds latency, queue can fill | Protecting a fragile downstream |
| Concurrency limit | Cap on in-flight requests | Bounds real resource use, ignores arrival rate | Needs release on every exit path | Slow or expensive endpoints (exports, reports, uploads) |

Rules of thumb: request-rate limiters and concurrency limiters answer different questions, so expensive endpoints usually need both. Count cost, not calls, when endpoints differ widely (a bulk export costs more than a read). Separate load shedding (protect the system when it is saturated, drop low-priority traffic first) from per-client fairness (rate limits).

## 4. Response contract

Reject with `429 Too Many Requests` (RFC 6585 section 4). The 429 response must not be cached. The spec leaves the counting and identification method to you, so document it in the API contract.

- `Retry-After` (RFC 9110 section 10.2.3): either delay-seconds (`Retry-After: 120`) or an HTTP-date. Send it on every 429; prefer seconds, which avoid clock skew.
- Body: the pack error envelope or RFC 9457 problem details with a stable machine `code` (for example `rate_limited`) and a client-safe message. The IETF draft registers problem types `quota-exceeded` (429), `abnormal-usage-detected` (429) and `temporary-reduced-capacity` (503), with a `violated-policies` list; use them or your own stable codes, never free text only.
- Quota headers on success and on 429, following the IETF httpapi draft (`draft-ietf-httpapi-ratelimit-headers-12`, an Internet-Draft, so pin the version you implement): `RateLimit-Policy: "burst";q=100;w=60` states the policy (quota `q`, window `w` in seconds) and `RateLimit: "burst";a=50;w=30` states the current state (available quota `a`, effective window `w`). Older drafts and many vendors use `RateLimit-Limit`, `RateLimit-Remaining`, `RateLimit-Reset` or `X-RateLimit-*`; if you serve existing clients, keep their names and document which form you emit.
- When `Retry-After` and the quota window disagree, the draft says `Retry-After` wins.
- Do not put sensitive data in partition keys or policy names echoed to clients.
- Use 503, not 429, when the cause is server capacity rather than this client's usage.

## 5. Client behavior

- On 429 or 503 with `Retry-After`: wait at least that long; do not retry earlier.
- Without it: exponential backoff with a cap and random jitter (for example full jitter: sleep a random value between zero and the current backoff ceiling) so many clients do not retry in lockstep.
- Cap total attempts and total elapsed time; surface the failure after that.
- Retry only idempotent requests, or writes protected by an idempotency key; a 429 means the request was not processed, but a timeout may mean it was.
- A positive remaining quota is not a promise that the next request succeeds, and later responses may omit the headers (draft section 3.1.1, 7).
- Smooth outgoing traffic with a client-side limiter instead of reacting to 429s only.

## 6. Distributed concerns

- Counters shared across instances need an atomic read-modify-write: one Lua script or an atomic increment with expiry in the store, never GET then SET. Set the TTL in the same operation so a crash cannot leave an immortal key.
- Take time from one source (the store's clock or a monotonic server clock), not from each app node or from the client.
- Per-node local limits are cheap but multiply the effective limit by the node count; use them only as a coarse first layer.
- Decide fail-open versus fail-closed per route and write it down: if the limiter store is down, public read endpoints usually fail open (availability), while login, payment and other abuse-sensitive routes fail closed or fall back to a strict local limit. Stripe's engineering post recommends failing open on limiter errors and having kill switches.
- Dark launch a new limit (count and log what it would reject, without rejecting) before enforcing, then tune from real traffic.
- Keep a feature flag or config switch to disable one limiter without a deploy.
- Raise limits by plan or tenant tier from configuration, not code.

## 7. Observability

- Metrics: allowed and limited counts by route and limit name, limiter store errors, store latency, and the fail-open count. Do not label by raw user id or IP (cardinality); sample or aggregate.
- Alert on a sudden rise in 429 for one tenant (possible client bug or abuse) and on any fail-open event.
- Log the limit name, route, a hashed or truncated principal id and the request id. Never log credentials, tokens, API keys or request bodies.
- Track the share of 429 that clients retried successfully; a high retry-storm ratio means the contract or backoff guidance is unclear.

## 8. Test checklist

- [ ] Requests up to the limit return 200, the next one returns 429, after the window (or refill) it returns 200 again.
- [ ] 429 carries `Retry-After`, the stable error code and the quota headers; it is not cacheable.
- [ ] Two tenants or users do not consume each other's quota; a spoofed `X-Forwarded-For` or rotated body e-mail does not reset the limit.
- [ ] Burst at the window boundary does not exceed the documented ceiling of the chosen algorithm.
- [ ] Concurrency limit releases its slot on success, error, timeout and client disconnect.
- [ ] Parallel requests from several app instances never exceed the limit by more than the documented tolerance (use a fake clock plus a real shared store).
- [ ] Limiter store outage follows the documented fail-open or fail-closed choice per route.
- [ ] Counters expire; memory and key count stay bounded under many distinct keys.
- [ ] Logs from a limited request contain no secrets.
