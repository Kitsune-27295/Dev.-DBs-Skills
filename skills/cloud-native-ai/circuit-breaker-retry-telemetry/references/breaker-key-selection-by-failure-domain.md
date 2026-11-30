# Choosing the Breaker Key by Failure Domain

Last verified 2026-11-30. Our own design guidance, derived from the one-breaker-per-independent-domain rule in `SKILL.md`; it is not quoted from a standard. Typical case: a gateway or agent that calls one or more upstream providers with several accounts, credentials or API keys each.

## 1. The question

A breaker key decides **which failures count together and which calls are cut together**. Too coarse and one bad account blocks healthy ones; too fine and a dead network path is rediscovered by every account separately, each paying timeouts. Pick the key by asking: **what is the narrowest thing that, when it breaks, makes every call through it fail?**

## 2. Key by failure class

| Failure seen | What is actually broken | Breaker key | Counts toward it |
|---|---|---|---|
| Connect error, DNS failure, TLS failure, timeout on connect, proxy refused | The route: network path, proxy, region endpoint | Provider route (provider plus endpoint or proxy) | Yes; it fails every account on that route |
| 401, 403 on one credential, account suspended, quota exhausted on one account | One account or credential | Account (route plus account id) | Yes, at that account only |
| 429 with an account-scoped limit | One account | Account | Yes, honoring `Retry-After`; this is a cooldown, see section 4 |
| 429 or 5xx that every account sees at once | The provider or a shared limit | Provider route | Yes, once several accounts agree |
| Request too large, context overflow, invalid argument, content rejected, malformed request | The request itself | None | **No**: do not count it on any breaker; retrying elsewhere will fail the same way |
| 5xx from a model or backend specific to one resource | That resource (model, shard, tenant) | Resource within the route | Yes, narrowly |

Rule of thumb: **network errors key at the route, not the account**, because a dead proxy fails all accounts and per-account breakers would each need to fail first, multiplying wasted timeouts and spreading the same outage across many circuits.

## 3. Request-scoped failures must not trip account breakers

A failure that depends on the content of one request (too many tokens, bad schema, refused content) says nothing about the health of the account or route. If it counts, one oversized prompt repeated a few times opens the breaker and blocks every other healthy request, which turns a caller bug into an outage. Classify the error before it reaches the breaker, and let the classifier return one of: `route`, `account`, `resource`, `request` (not counted). Do not try a different account for a `request` failure; return the error to the caller.

## 4. Cooldown and an absolute ceiling

Open duration usually grows after repeated reopenings, and a provider may send `Retry-After` or a reset time that is much larger than you want to honor. Without a ceiling, one header (or a bug that sends a date far in the future) can lock a key for hours or days.

- Take `max(computed backoff, server hint)` only up to an **absolute ceiling** set per key class (for example minutes for a route, longer for a quota that truly resets daily). The ceiling is a configuration value with a stated reason, not a magic number.
- Apply the ceiling to the final cooldown, after jitter and growth, not only to one term.
- When the ceiling cuts a server hint, log that fact (key, hint, applied value) so the policy is auditable.
- Half-open probes after the cooldown use a small number of calls; one success closes the breaker, one failure reopens it with the next, still capped, duration.

## 5. Selection when keys differ in state

When a caller can choose among accounts on one route: skip accounts whose breaker is Open, skip the whole route if the route breaker is Open, and do not fall through to the next route for a `request` failure. If every candidate is Open, fail fast with a distinct error that says which level (route or account) blocked, so the caller does not retry blindly.

## 6. Telemetry for keys

Emit the key class (`route`, `account`, `resource`) as a low-cardinality attribute; do not put raw account ids, tokens or full URLs into metric attributes (log a stable hashed or opaque id at most). Count rejections per key class, ceiling applications, and `request`-class errors that were deliberately not counted.

## 7. Tests

| Test | Proves |
|---|---|
| N connect errors across different accounts | The route breaker opens, the account breakers stay closed |
| Repeated context-overflow error on one account | No breaker opens; the error is returned unchanged |
| `Retry-After` far beyond the ceiling | Cooldown equals the ceiling and the cut is logged |
| One account returns 401 while another succeeds | Only the failing account is skipped |
