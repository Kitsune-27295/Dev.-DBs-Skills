# Trigger Evals: microservices-architecture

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
