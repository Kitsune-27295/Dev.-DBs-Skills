# Trigger Evals

Last verified 2026-11-27. Starting points for a description check, not a measured result.

## Should trigger (this skill)
1. "Six engineers, ACID checkout, flash sales twice a year: monolith, service-based or microservices?"
2. "We need a place to host a spiky event-driven API. AKS, Container Apps or Functions, and what about a second region?"
3. "Run a one-hour exercise where the team ranks driving characteristics and picks a style for the new platform."

## Near-misses (other skill)
1. "Write the ADR for choosing Container Apps, with context and consequences." -> `adr-architecture`
2. "How do I keep a modular monolith's schemas isolated per module?" -> `monolith-architecture`
3. "Design the sagas and outbox for our order microservices." -> `saga-transactional-outbox-pattern`

---

## Merged from `microkernel-plugin-architecture` (2026-12-03)

# Trigger evals: microkernel-plugin-architecture

Last verified 2026-11-27. Starting-point prompts, not a measured trigger rate.

## Should trigger

1. "We're building a CI runner where customers write their own steps. How should the core and extensions be structured?"
2. "Our payroll engine has a tax-rule if/else per country and customers want their own rules without forking."
3. "Do third-party extensions to our editor need a subprocess sandbox, or is in-process fine?"

## Near misses (expected skill)

1. "Swap our Postgres adapter for an in-memory one behind a port." -> `hexagonal-architecture`
2. "We have two pricing variants that never change; how do we model them?" -> a plain Strategy, no plug-in system (this skill's skip rule)
3. "Retry and circuit-breaker settings for an HTTP client." -> `circuit-breaker-retry-telemetry`

---

## Merged from `pipes-and-filters-pattern` (2026-12-03)

# Trigger evals for pipes-and-filters-pattern

Last verified 2026-11-27. Starting set, not a scored eval.

Should trigger (expected: this skill)
1. "Our PDF ingest is one 900-line function: parse, chunk, embed, index. Help me split it up."
2. "Should each stage of the image pipeline get its own queue or can they run in one process?"
3. "Can I move the validation step after the publish step in this ETL chain?"

4. "We build a feed for each user and context: candidates, fetch data, drop ineligible, score, take top 20, then log. How do we structure the stages, and does the same shape fit our RAG reranker?"

Near-miss (expected: neighbor)
1. "Webhook fired twice and the customer was charged twice" -> `write-integrity-fix`
2. "Design the worker pool and poison-message handling for this job queue" -> `background-worker-job-scheduler`
3. "Keep stock and payment consistent across two services with compensation" -> `saga-transactional-outbox-pattern`
