# Trigger evals: twelve-factor-cloud-native

Last verified 2026-11-27. Mental test set for the description; run it again after any description edit.

## Should trigger

1. "Our Express app keeps carts in memory and breaks when we scale to 3 pods. What should change?" Expected: this skill (VI Processes).
2. "Where should STRIPE_SECRET and a feature-flag default live, and can the frontend read them?" Expected: this skill (variable classification).
3. "Review my Dockerfile and entrypoint for twelve-factor problems; deploys drop requests." Expected: this skill (V, IX, XI).

## Near misses

1. "Add circuit breaker and jittered retries around the payments client." Expected: `circuit-breaker-retry-telemetry`.
2. "Design OAuth login with refresh token rotation." Expected: `authn-authz-guard`.
3. "Scan the repo and its git history for leaked keys." Expected: `security-audit`.

---

## Merged from `circuit-breaker-retry-telemetry` (2026-12-03)

# Trigger evals for circuit-breaker-retry-telemetry

Last verified 2026-11-27 (mental test against the current description; not run against a host).

## Should trigger

1. "Our checkout calls payments, tax and shipping; when shipping hangs, everything stalls. How do we isolate it?" Expected: `circuit-breaker-retry-telemetry`.
2. "A short outage turned into an hour-long one because every service retried three times." Expected: `circuit-breaker-retry-telemetry`.
3. "Add traces and metrics so we can see retries and breaker trips, and keep telemetry during a backend outage." Expected: `circuit-breaker-retry-telemetry`.

## Near misses

1. "Cache the catalog in Redis with a 60 second TTL." Expected: `caching-strategies`.
2. "Allow each tenant 1,000 requests per minute and answer 429." Expected: `rate-limiter-throttler`.
3. "Make the payment webhook safe to deliver twice." Expected: `write-integrity-fix`.

Also a near miss: "Define the JSON error body for a 503." Expected: `error-handling-problem-details`.

---

## Merged from `parallel-change-expand-contract` (2026-12-03)

# Trigger evals: parallel-change-expand-contract

Last verified 2026-11-27. Prompts a description should (or should not) fire on.

## Should trigger
1. "We need to rename `users.first_name` to `given_name` on a live Postgres table with no downtime. How do we sequence it?" Expected: this skill.
2. "Our public API returns `name`; we want `givenName` and `familyName` but old mobile apps must keep working." Expected: this skill.
3. "Review this plan: one deploy adds a NOT NULL column, backfills it and drops the old one." Expected: this skill.

4. "Our backfill and the new index run in the same migration transaction and lock the table for minutes; how do we restructure it, and how do we roll back?" Expected: this skill.

## Near-miss (should not trigger)
1. "Set up a migration tool with numbered files and separate dev and prod databases." Expected: `database-audit`.
2. "Find dead flags and unused endpoints we can delete from this repo." Expected: `simplification-audit`.
3. "Review whether our schema uses the right column types and constraints." Expected: `database-audit`.
