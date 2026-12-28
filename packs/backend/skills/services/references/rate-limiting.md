# Rate limiting

## Where and by what key
- Edge or gateway: cheap flood rejection per IP or credential class. Application: per user, tenant, route, cost. Scarce dependency: concurrency cap.
- Key on the verified tenant or user, then API key, then source IP for anonymous traffic.
- Login and reset need two keys together: source IP and target account.
- Never key on values the client can rotate (body e-mail alone, arbitrary headers, `X-Forwarded-For` not set by your own proxy).
- NAT puts many users behind one IP: give anonymous limits headroom.

## Algorithm
| Algorithm | Note |
|---|---|
| Fixed window | simplest; allows up to twice the limit across a boundary |
| Sliding window counter | cheap approximation; good default per key |
| Token bucket | steady rate plus a chosen burst |
| Concurrency limit | bounds in-flight work; must release on success, error, timeout and disconnect |

Expensive endpoints usually need a rate and a concurrency limit. Weight by cost when routes differ widely.

## Response
- 429 (RFC 6585), not cached, with `Retry-After` (seconds preferred, RFC 9110) and a stable code.
- Quota headers: the IETF `RateLimit-Policy` / `RateLimit` pair is an Internet-Draft (version 12 read 2026-12-18); pin a version or keep your existing `X-RateLimit-*` names. Check the current draft.
- Server overload is 503, not 429.

## Distributed counters
- One atomic operation (script or increment with expiry) that sets the TTL; never read then write.
- One clock: the store's.
- Decide per route what happens when the store is down: reads usually fail open; login and payment fail closed or fall to a strict local limit. Record it.
- Dark-launch a new limit (count, do not reject), keep a switch to disable it without a deploy.
- Metrics by route and limit name, never by raw user or IP; alert on fail-open events.

## Client side
Wait at least `Retry-After`; otherwise capped exponential backoff with full jitter and a total deadline. Retry writes only with an idempotency key.

## Tests
Limit then 429 then recovery; tenants isolated; spoofed headers do not reset; window-boundary burst within the documented ceiling; parallel instances; store outage; counters expire.
