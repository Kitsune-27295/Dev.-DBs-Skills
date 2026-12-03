# Trigger Evals

Last verified 2026-11-27. Three prompts that should load this skill and three near-misses that belong elsewhere.

## Should trigger

1. "Set up arc42 docs for our new service and tell me which sections to write first." Expected: `arc42-api-contracts-architecture`.
2. "We expose a WebSocket feed. Should it be OpenAPI or AsyncAPI, and what must the docs add beyond the generated reference?" Expected: `arc42-api-contracts-architecture`.
3. "Add CI that validates openapi.yaml and fails on breaking changes." Expected: `arc42-api-contracts-architecture`.
4. "Before the team builds the events API, how should the consumers define what they need and how do we keep supplier and client types from drifting?" Expected: this skill (contract rule 5).
5. "Two functions in the same module call each other; should I write a versioned contract for them?" Expected: this skill, answer no (rule 5, last bullet).

## Near-miss (should not trigger)

1. "Draw a C4 container diagram for this system." Expected: `c4-model-architecture`.
2. "Write an ADR for choosing Kafka over RabbitMQ." Expected: `adr-architecture`.
3. "Split our docs into tutorial, how-to, reference and explanation pages." Expected: `diataxis-documentation-architecture`.

---

## Merged from `adr-architecture` (2026-12-03)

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

---

## Merged from `c4-model-architecture` (2026-12-03)

# Trigger Evals

Last verified 2026-11-27. Should trigger `c4-model-architecture`:

1. "Draw a C4 container diagram for our orders platform."
2. "Our architecture diagram mixes classes and servers; clean it up."
3. "Do we need component diagrams for every service?"

Near-misses:

1. "Fix the syntax error in this Mermaid C4Context block." -> `mermaid`
2. "Fill in arc42 section 5 for this system." -> `arc42-api-contracts-architecture`
3. "Record why we chose Kafka." -> `adr-architecture`

---

## Merged from `mermaid` (2026-12-03)

# Trigger evals

Last verified 2026-11-27

Should trigger `mermaid`:

1. "Draw the sign-up request flow between browser, API and database as a sequence diagram in our README."
2. "This Mermaid block shows a parse error on GitHub; fix it without changing the meaning."
3. "Turn these migrations into an ER diagram I can paste into the docs."

Near-miss, belongs elsewhere:

1. "Which components and containers should our C4 container view include?" Expected: `c4-model-architecture` (Mermaid only draws the result).
2. "Is this diagram even worth drawing, or should the page just be a table?" Expected: the gate in `references/diagram-gate-and-type-per-need.md`; if documentation structure is the question, a docs skill.
3. "Make a polished PNG architecture poster for a slide." Expected: a design or slides tool, not Mermaid syntax work.
