# Trigger evals: adr-architecture

Last verified 2026-11-27 (mental test of the description against these six prompts).

## Should trigger

1. "Write an ADR for moving from REST polling to a message broker." Expected: adr-architecture.
2. "We reversed our caching decision; how do I record that without losing the old reasoning?" Expected: adr-architecture.
3. "Review this ADR: it lists only benefits and one option." Expected: adr-architecture.
4. "Record this decision: we will keep sessions in Redis." (no ADR word) Expected: adr-architecture; also checks that the index row is added.

## Near misses

1. "Should we pick Kafka or RabbitMQ, given latency and ops cost?" Expected: architecture-decision-trees-tradeoffs.
2. "Add 'order' and 'shipment' to our glossary as we just defined them." Expected: domain-modeling.
3. "Document our system with the 12 arc42 sections." Expected: arc42-api-contracts-architecture.
