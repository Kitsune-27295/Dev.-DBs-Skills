# Fail-Closed Quota and Eligibility Cache

Last verified 2026-11-30. Our own design guidance; not quoted from a standard. It applies to a cache whose entries answer "may I use this resource now?": remaining quota per account, entitlement, rate-limit window, availability of an upstream credential.

## 1. Why this cache is different

Most caches are allowed to serve a stale or default value on a miss. A quota or eligibility cache is not: a wrong "yes" spends money, hits a provider limit or breaks a customer's entitlement, while a wrong "no" only skips a candidate for a short time. The errors are asymmetric, so the default must lean to the safe side.

## 2. Rules

1. **Unknown means exclude.** A missing, expired-without-refresh, unparseable or errored entry makes the candidate ineligible. It is never treated as "unlimited" or "probably fine". Selection continues with the candidates that are known to be eligible.
2. **Distinguish unknown from zero.** Store three states: `known_available` (with the value and its fetch time), `known_exhausted` (with a reset time if the source gave one) and `unknown`. Only the first is eligible.
3. **Refresh in the background.** A request that finds an entry stale or unknown does not wait for the origin: it excludes the candidate now and schedules a refresh (stale-while-revalidate where the staleness is bounded, otherwise exclude). The next request benefits.
4. **Cap concurrent refreshes.** Many accounts becoming stale together (cold start, deploy, a shared TTL) would send a burst to the quota source. Bound in-flight refreshes with a semaphore, add TTL jitter per entry, and coalesce so one key is refreshed by one task at a time (single flight). Excess refreshes queue or wait for the next cycle; they do not run in parallel.
5. **Bound staleness explicitly.** Each entry has a maximum age after which `known_available` degrades to `unknown`. Write the number next to the cache; the right value is the time in which the real quota can change materially.
6. **Treat refresh failure as unknown, not as the last value.** If the origin errors or times out, keep the old entry's data for diagnostics but do not extend its eligibility. Back off the retry for that key (see `circuit-breaker-retry-telemetry`), and keep a short negative TTL so a failing origin is not hammered.
7. **Write-through on observed truth.** When a call returns a quota header or an exhausted error, update the entry immediately from that response: it is fresher than any poll.
8. **Never fall back to "all candidates" when none is known.** If every candidate is unknown or exhausted, return a distinct "no eligible capacity" error to the caller, and let a background refresh run; do not pick one blindly.

## 3. Failure modes

| Smell | Effect | Fix |
|---|---|---|
| Miss treated as available | Calls go to exhausted accounts, errors and cost | Three states; unknown excluded |
| Refresh inline on the request path | Latency spikes and origin load on every stale hit | Background refresh, exclude meanwhile |
| Unbounded parallel refresh after a deploy | Stampede on the quota source, which then rate-limits you | Semaphore, jitter, single flight |
| Last good value kept alive after refresh errors | Stale "available" persists | Max age degrades to unknown |
| Empty candidate set falls back to a default pool | Silent over-use | Explicit no-capacity error |

## 4. Telemetry and tests

Count per state (`known_available`, `known_exhausted`, `unknown`), refresh in-flight gauge and its cap, refresh failures, and requests rejected for no capacity; no account ids or tokens in metric attributes.

| Test | Proves |
|---|---|
| Entry missing or unparseable | Candidate excluded, refresh scheduled, no origin call on the request path |
| 200 simultaneous stale entries | In-flight refreshes never exceed the cap |
| Origin down, entry past max age | State becomes unknown and stays excluded |
| All candidates unknown | Distinct no-capacity error, not a blind pick |
| Response carries exhausted signal | Entry updated at once from that response |

Neighbors: cap and coalesce rebuilds with `rate-limiter-throttler`; stampede defenses in [stampede-and-thundering-herd.md](stampede-and-thundering-herd.md).
