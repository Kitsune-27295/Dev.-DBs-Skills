# Trigger Evals: microservices-architecture

> **Scored run, 2026-12-01 (single blind pass).** A haiku-class router saw only the 112 name+description lines and the anonymized prompts of all 15 merged skills. Should-trigger passed 7/8; should-not-trigger passed 5/5 (a pass means the skill was, or was not, among the up to 3 skills chosen). Labels were derived from each case's `Expected` text; a few cases are mislabeled near-misses or sit between two skills, so read misses against the case, not as defects by default. One run per prompt, no train/validation split yet.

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
