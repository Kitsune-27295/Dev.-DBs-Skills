# Trigger Evals: background-worker-job-scheduler

Last verified 2026-11-27. Check the description against these before editing it.

## Should trigger

1. "Our nightly report cron runs twice because we have three replicas; how do we stop that?" -> background-worker-job-scheduler
2. "Build a queue consumer that survives restarts and doesn't loop forever on a bad message." -> background-worker-job-scheduler
3. "Do I need leader election for this scheduler, or is a lock enough?" -> background-worker-job-scheduler

## Near misses

1. "Cap each tenant to 100 requests per second with 429s." -> `rate-limiter-throttler`
2. "Add exponential backoff and a circuit breaker around the payment call." -> `circuit-breaker-retry-telemetry`
3. "Publish an event reliably after the database commit." -> `saga-transactional-outbox-pattern`

---

## Merged from `state-machine-workflow-engine` (2026-12-03)

# Trigger Evals

Last verified 2026-11-27. Starting points for a description check, not a measured result.

## Should trigger (this skill)
1. "Our Order has status plus isPaid, isShipped, isCancelled and bugs from impossible combos. Model the lifecycle."
2. "Refunds are allowed only after shipping and never twice; where do those rules live?"
3. "Table, State pattern or XState for an approval flow with a timeout and parallel review tracks?"

## Near-misses (other skill)
1. "Coordinate payment, stock and shipping services with compensation on failure." -> `saga-transactional-outbox-pattern`
2. "Store every status change as an immutable event and rebuild state by replay." -> `event-sourcing-pattern`
3. "Make illegal states unrepresentable with sum types in the domain model." -> `defensive-domain-modeling`
