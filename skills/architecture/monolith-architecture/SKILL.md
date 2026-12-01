---
name: monolith-architecture
description: "Single-deployable architecture in two modes: the plain monolith and the Monolith-First decision (one process, in-process calls, ACID transactions, stateless replicas behind a load balancer, extracting only one edge when justified) and the modular monolith (autonomous DDD bounded-context modules with hidden internals, a schema per module, public contracts or in-process events, an architecture test that fails the build on boundary leaks, Spring Modulith and .NET reference designs). Not for independently deployed services (microservices-architecture), layers inside one module (layered-n-tier-architecture), outbox mechanics (saga-transactional-outbox-pattern) or sacrificial-architecture theory (yagni-evolutionary-architecture). Use when starting a greenfield system, deciding monolith vs microservices, reviewing a single deployable, or stopping modules from reaching into each other's code or tables."
---

# Monolith Architecture (plain and modular)

One idea: ship the behavior as a **single deployment unit** with in-process calls and one transactional database, avoiding the "Microservice Premium" until boundaries are proven and scale truly requires distribution; inside it, partition code and data into **autonomous vertical modules (bounded contexts)** with hidden internals, a schema per module and explicit public contracts. Sources, retrieved statuses and claims not adopted: [references/sources.md](references/sources.md).

## Use-case table

| Task or symptom | Go to |
|---|---|
| New product, unclear domain, "start with microservices?" | Block A, then [Monolith First evolution paths](references/monolith-first-evolution-paths.md) |
| Sessions or uploads break when running several replicas | Block A rule 3 and Mistakes |
| One workload has radically different scaling needs | Block A, "Peel off an edge" |
| Modules import each other's tables or entities | Block B rules 1-4 |
| Need a boundary check in CI | Block B rule 6 and the Spring Modulith references |
| Choosing structure, containers, monolith vs microservices dimensions | [Monolith structure, deployment and comparison](references/monolith-structure-deployment-and-comparison.md) |
| Prerequisites for splitting into services | `microservices-architecture` |

## Vocabulary

| Term | Meaning |
|---|---|
| Monolith | one process, one build artifact, one pipeline, in-process calls |
| Monolith First | start as a monolith even if microservices may come later; discover Bounded Context boundaries in code before hardening them over the network |
| Microservice Premium | operational, latency, consistency and tooling tax of distribution (owner: `microservices-architecture`) |
| All-in-One / Layered monolith | one project with everything / one deployable split into internal layers or projects |
| Horizontal Clone Scaling | run identical stateless replicas behind a load balancer; scale the whole process, not sub-modules |
| Sacrificial monolith | built to be discarded after reaching market (theory: `yagni-evolutionary-architecture`) |
| Application module | vertical slice for one bounded context owning its domain, logic and persistence |
| Public API / named interface | the thin contract (facade, command/query interface, published integration events) and the only types another module may import |
| Integration event | immutable fact one module publishes so others react, decoupled in time in-process |
| Logical data isolation | one database server, a separate schema per module, no cross-module joins |

## Block A: plain monolith and Monolith First

1. **Single deployment unit, in-process calls.** Every feature ships in the same artifact; modules talk through fast, type-checked calls, not network RPCs.
2. **ACID by default.** Unified data allows native transactions (`BEGIN ... COMMIT`) instead of Sagas or eventual consistency.
3. **Stay stateless for horizontal scaling.** Keep sessions, uploads and shared caches in the database, Redis or object storage, so the process can be duplicated across N servers behind a load balancer.
4. **Separate internally early** (presentation, logic, data, or feature slices): refactoring across modules in a monolith is an IDE operation, across microservices a distributed migration.
5. **Pay the Microservice Premium only when earned.** No microservices on day one; wait until boundaries stabilize and team size or scaling bottlenecks exceed one deployment unit. Fowler rates his evidence as sparse and the advice tentative.

Evolution order:
1. Start single-unit with clear folder/package boundaries (`layered-n-tier-architecture`, `clean-architecture`, or Block B).
2. Automate a fast CI/CD pipeline: unit and integration tests against a real test database on every commit; deploy one artifact atomically.
3. Scale vertically and horizontally first: tune queries (`database-audit`), cache, add stateless replicas.
4. Peel off an edge only when one workload (video transcoding, high-frequency webhook ingestion) has radically different scaling or reliability needs; keep the core intact.

| Test scope | Test | Uses |
|---|---|---|
| Domain logic | unit | in-process calls, no network mocks |
| Database and transactions | integration | real test database verifying ACID rollbacks and constraints |
| HTTP / UI routes | functional | in-process server against the test database |
| Deployment artifact | smoke | boots the container/binary, checks health and one critical flow |

**Worth it:** most greenfield products, startups and MVPs, small-to-medium teams, domains whose Bounded Contexts are still emerging, strong transactional consistency with low ops overhead. **Not worth it:** dozens of teams colliding on release trains, or components needing heterogeneous runtimes, strict fault isolation or 100x asymmetric compute that replicas cannot absorb.

## Block B: modular monolith

1. **Hide internals by default.** Entities, value objects, repositories and mappings are package-private or `internal`; only the facade or an integration-events contract is visible. .NET reference: only the IntegrationEvents assembly may be referenced; Spring Modulith: base package is the API, sub-packages are internal.
2. **No cross-module joins, shared tables or foreign keys.** Own schema per module; the .NET reference forbids shared data and cross-module transactions.
3. **Prefer asynchronous in-process events over synchronous calls** for reactions between modules. This is this skill's default, not a universal rule: Spring Modulith also allows calls across declared dependencies, the .NET reference prohibits direct calls. Use a synchronous contract call only when an immediate answer is required. Event reliability (outbox, inbox, idempotent handlers): `saga-transactional-outbox-pattern`.
4. **Cross the boundary with primitives and contract DTOs**, never a domain or ORM entity.
5. **Each module picks its own internal complexity** (inference from the reference, where only some modules use CQRS and one uses event sourcing): rich DDD in a core module, plain CRUD in a supporting one. Layering inside: `layered-n-tier-architecture`, `clean-architecture`. Per-module registration blocks so no module resolves another's internals: composition-root rules in `solid-principles`.
6. **Verify boundaries in CI.** Spring Modulith `ApplicationModules.of(...).verify()`, NetArchTest (.NET) or ArchUnit (Java) fail the build on illegal access; check cycle support in your tool. Add the check with the first module.

Building order: (1) discover bounded contexts (event storming, domain mapping) and create `modules/<context>` instead of global horizontal layers; (2) isolate persistence: own schema, migration history, ORM context; (3) define the public API and registration block, keep the rest internal; (4) wire reliable messaging only where an event must survive a crash (per-module outbox/inbox, or Spring Modulith's publication registry); (5) lock boundaries with the architecture test on every commit.

| Level | Test | Uses |
|---|---|---|
| Module domain and use cases | unit / acceptance | public facade with in-memory fakes |
| Module slice (`@ApplicationModuleTest`) | integration | boots only that module (default STANDALONE); mock missing beans, many mocks signal coupling |
| Architecture verification | static | no illegal access, no cycles where supported |
| Cross-module scenario | integration | A publishes, B's listener reacts (Scenario API or polling probe) |

General test shape: `testing-pyramid-and-shapes`.

**Worth it:** several bounded contexts, growing teams wanting module ownership without service ops cost, a monolith that may later extract a module (Fowler: modular at API and storage makes a split fairly simple; few cases reported). **Not worth it:** single-context CRUD, or needing independent runtimes, languages or release cycles now (`microservices-architecture`).

## Mistakes to catch

- **Monolith equals Big Ball of Mud:** any file importing any table or UI helper. A monolith is a deployment topology, not an excuse to skip modular design.
- **Premature microservices on greenfield:** ten services before boundaries are understood cement wrong boundaries behind network APIs.
- **Local state blocking scale:** sessions or uploads on the container filesystem give replicas inconsistent state.
- **Fragile deployments:** a test suite so slow that teams fear deploying. Keep tests fast, deployment automated.
- **Decomposing a tangled monolith overnight:** with no internal boundaries, extracting services creates a distributed ball of mud; go modular first (Block B).
- **Cheating at the database:** separate packages but `JOIN`s across module tables in a shared schema.
- **A global `shared/domain` dump** (`User`, `Account`) imported everywhere; each context owns its representation, share only technical building blocks.
- **One DI container with no module scope**, so any handler can inject another module's repository.
- **Fire-and-forget in-memory events after commit** with no persisted record: a crash loses them.
- **`OPEN` modules left permanent** in Spring Modulith; the docs read heavy use as weak modularization.

## Quick Decision Checklist

- [ ] Single deployment unit, Microservice Premium deferred until earned?
- [ ] Modules separated internally (layers or feature slices), not a big ball of mud?
- [ ] Process stateless: sessions, uploads, caches outside local memory?
- [ ] Native ACID transactions instead of Sagas for cross-feature changes?
- [ ] Query tuning, caching and replicas tried before splitting; any split limited to one edge?
- [ ] Modules are vertical bounded contexts with internals behind a thin public contract?
- [ ] Each module owns its schema; no cross-module joins, shared tables or foreign keys; only primitives and DTOs cross?
- [ ] Events that must not be lost are persisted in the publishing transaction; no shared global domain folder?
- [ ] CI runs an architecture test for illegal access (and cycles if supported)?
- [ ] Fast automated CI/CD with tests against a real test database?
- [ ] Is one deployable really enough, or does a driver need microservices?

## Deep references

- [Monolith First evolution paths](references/monolith-first-evolution-paths.md): read when arguing greenfield decisions, evolution options and the counter-argument.
- [Monolith structure, deployment and comparison](references/monolith-structure-deployment-and-comparison.md): read for internal layering, containers, monolith vs microservices dimensions.
- [Modular monolith DDD reference implementation](references/modular-monolith-ddd-reference-implementation.md): read when you need a concrete full-autonomy .NET example (module rules, outbox/inbox, testing).
- [Spring Modulith structure and verification](references/spring-modulith-structure-and-verification.md): read when the stack is Spring Boot (module detection, named interfaces, `verify()`).
- [Spring Modulith events and testing](references/spring-modulith-events-and-testing.md): read when wiring or testing events in Spring Modulith (publication registry, externalization, module tests).
- [Trigger evals](references/trigger-evals.md): read when tuning the description.
- [Sources](references/sources.md): read for URLs, retrieved statuses, reading limits, claims not adopted.
