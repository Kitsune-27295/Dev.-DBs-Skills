# Trigger Evals: microservices-architecture

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 7/8 (train 4/5, validation 3/3); should-not-trigger 5/5 (train 3/3, validation 2/2). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

Last verified 2026-11-27 (merge near-misses added 2026-12-01). Expected skill per prompt.

## Should trigger: microservices design and adoption

1. "We have 12 services but they all write to one Postgres schema and deploy together. Is this microservices?"
2. "Three teams are blocked by shared releases; should we split the order domain out, and what must be in place first?"
3. "How do I keep an order and a payment service consistent without distributed transactions?" (here: pointer to `saga-transactional-outbox-pattern` for the mechanics)

## Should trigger: SOA / ESB versus microservices

1. "Our bank runs a MuleSoft ESB with business rules in it; are we doing microservices or SOA?"
2. "Manager asks what actually differs between SOA and microservices, scope or size?"
3. "How do we get off a canonical enterprise data model and shared database without a big-bang rewrite?"

## Near misses between the two modes (both stay in this skill)

1. "Are our 12 services really microservices, or SOA with a shared database and an ESB-like gateway?" -> `microservices-architecture` (nine characteristics plus SOA block)
2. "Should we replace our ESB with Kafka and a handful of microservices?" -> `microservices-architecture` (SOA block, then readiness checks)

## Near misses (other skills)

1. "Design saga compensation for order and payment services" -> `saga-transactional-outbox-pattern`
2. "Structure our single deployable app into bounded-context modules" -> `monolith-architecture`
3. "Should we start with a monolith?" -> `monolith-architecture`
4. "Our Lambda cold starts are slow" -> `serverless-architecture`
5. "Which event patterns fit event-carried state transfer?" -> `event-driven-architecture`

---

## Merged from `serverless-architecture` (2026-12-03)

# Trigger Evals

Last verified 2026-11-27. Expected skill per prompt.

Should trigger `serverless-architecture`:
1. "Our Lambda behind API Gateway times out and opens a new Postgres connection each call; how do we fix it?"
2. "Would moving our nightly webhook processing to Cloud Functions make sense cost-wise?"
3. "Kinesis consumer keeps retrying one bad record and the shard is stuck."

Near-misses:
1. "Tune retry backoff and circuit breaker for a REST client" -> `circuit-breaker-retry-telemetry`
2. "Split our order system into services" -> `microservices-architecture`
3. "Explain event sourcing versus event notification" -> `event-driven-architecture`

---

## Merged from `actor-model-space-based-architecture` (2026-12-03)

# Trigger Evals

Last verified 2026-11-27. Starting points for a description check, not a measured result.

## Should trigger (this skill)
1. "Our IoT backend keeps row-locking the devices table; we have 2M devices each with its own state. Should each device be an Orleans grain?"
2. "Review this Akka actor: it calls a blocking SQL driver inside onMessage and its mailbox keeps growing."
3. "Ticket sales spike 50x for ten minutes and the database melts even with a cache. Would space-based architecture with processing units help?"

## Near-misses (other skill)
1. "Should we pick microservices or a modular monolith for a 6-person team?" -> `architecture-decision-trees-tradeoffs`
2. "Design a Kafka topic layout with consumers and event-carried state transfer." -> `event-driven-architecture`
3. "Split writes and reads so list screens do not query every aggregate." -> `cqrs-pattern`
