# Trigger evals: Improve Codebase Architecture (`improve-codebase-architecture`)

## Should trigger

1. "Review this repo's architecture and show me refactors that would make it easier for agents to navigate." Expected: `improve-codebase-architecture`.
2. "Find shallow modules in this codebase and propose deepening candidates with before/after diagrams." Expected: `improve-codebase-architecture`.
3. "I have an hour spare: what architectural friction is hurting testability here?" Expected: `improve-codebase-architecture`.

## Near-miss (should not trigger)

1. "Design the interface of this one new module twice and compare the options." Expected neighbour: `codebase-design`.
2. "Plan the staged refactor of our service layer, one safe step at a time." Expected neighbour: `layered-refactor`.
3. "Choose between a monolith and microservices for this product." Expected neighbour: `architecture-decision-trees-tradeoffs`.
