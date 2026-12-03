---
name: microservices-architecture
description: "Design, review, and split distributed service architectures: Microservices (independently deployable subdomain services, private databases, Fowler-Lewis nine characteristics, microservice premium, distributed-monolith traps), enterprise SOA / ESB contrast and incremental migration, Serverless FaaS & BaaS (stateless event-triggered functions, cold starts, connection-pool protection, DLQs), and Actor Model / Space-Based Architecture (isolated actors or virtual grains, supervision, in-memory processing units off the DB hot path). Not for single-deployable designs (use monolith-architecture) or event-broker and saga mechanics (use event-driven-architecture). Use when splitting toward microservices, auditing an ESB estate, designing serverless functions, or scaling high-concurrency stateful workloads with actors or space-based grids."
---

# Microservices Architecture (SOA Contrast, Serverless & Actor/Space-Based Modes)

One idea: structure a distributed system around **independently deployable, loosely coupled units** — subdomain **Microservices** with private databases by default, or **Serverless FaaS/BaaS** for bursty stateless triggers, or **Actors / Space-Based Processing Units** for extreme stateful concurrency — while avoiding the **Distributed Monolith** and heavyweight **ESB** traps. Sources and their claims: [references/sources.md](references/sources.md).

## Modes / Use cases

| Mode / Situation | Go to | Read when |
|---|---|---|
| **Microservices (default)** — subdomain services, private DBs, adoption readiness, distributed-monolith audit | Core procedure below | Splitting a monolith, checking whether services are truly microservices, or designing cross-service writes/reads |
| **SOA / ESB contrast & migration** — canonical models, logic in the bus, Strangler Fig + ACL off legacy ESB | Block SOA below & [soa-migration-workflow.md](references/soa-migration-workflow.md) | Comparing SOA with microservices or auditing and migrating off an enterprise ESB estate |
| **Serverless (FaaS & BaaS)** — stateless event-triggered functions, cold starts, warm reuse, DB connection guards, DLQs | [references/mode-serverless-architecture.md](references/mode-serverless-architecture.md) | Designing Lambda/Functions triggers, guarding relational DBs from concurrency bursts, or isolating handler envelopes |
| **Actor Model & Space-Based Architecture** — isolated Actors / Virtual Grains, supervision, in-memory Processing Units | [references/mode-actor-model-space-based-architecture.md](references/mode-actor-model-space-based-architecture.md) | Eliminating shared mutable state/DB bottlenecks under extreme stateful concurrency (IoT, gaming, ticketing, trading) |

## Mode synthesis (specialized distributed compute)

- **Serverless (FaaS & BaaS):** Composes managed BaaS and short-lived stateless FaaS functions that scale to zero; keep domain logic out of the provider handler, guard relational DBs with proxies/concurrency caps, and attach DLQs + least-privilege IAM — see [references/mode-serverless-architecture.md](references/mode-serverless-architecture.md).
- **Actor Model & Space-Based Architecture:** Removes shared mutable state and central DB hot-path contention via fine-grained Actors/Grains exchanging immutable messages (with parent supervision) or replicated in-memory Processing Units with async write-behind — see [references/mode-actor-model-space-based-architecture.md](references/mode-actor-model-space-based-architecture.md).

## Vocabulary (Fowler, Lewis & Richardson)

| Term | Meaning (test sentence) |
|---|---|
| Service | out-of-process component with network communication that deploys independently ("can I deploy it on Tuesday without redeploying any other?") |
| Business Capability / Subdomain | slice of what the business does (`Order Management`, `Catalog`) setting a boundary, not a technical layer |
| Database per Service | persistent data private, reachable only through the published API ("no other service holds credentials or writes SQL against my tables") |
| Smart Endpoints, Dumb Pipes | services own domain logic; the fabric only routes (no ESB holding orchestration rules) |
| Saga & Transactional Outbox | local ACID steps with compensations and atomic DB+event handoff (`event-driven-architecture`) |
| Consumer-Driven Contract | client-authored test suite verifying the provider still satisfies the client without running 20 live services |
| ESB / canonical model | SOA's central bus and company-wide data schema; the failure mode when it holds business logic |

## Non-negotiable invariants

1. **Independent deployability is the litmus test.** Lockstep deployment, or a shared mutable library of domain entities forcing simultaneous releases, means a **Distributed Monolith**.
2. **Private database per service.** Never share a table. Other services read or change state only through the versioned API or by subscribing to published events.
3. **Eliminate long synchronous call chains** (`A -> B -> C -> D` multiplies latency and erodes uptime). Prefer events, Sagas, or local read replicas (CQRS / API Composition).
4. **Design for failure at every network boundary:** every remote call can time out; clients degrade gracefully (`twelve-factor-cloud-native`).
5. **No distributed 2PC.** Use Sagas with explicit compensations for cross-service writes (`event-driven-architecture`) and API Composition or CQRS views for cross-service queries.
6. **Prerequisites before splitting.** Fowler's three: rapid provisioning, basic monitoring (technical and business signals), and rapid application deployment; add distributed tracing and log aggregation before splitting.

## Building and decomposition order

1. **Verify prerequisites and domain maturity;** confirm whether to start with `monolith-architecture` (plain or modular) first. Decompose only when boundaries are stable and independent delivery or scaling demands it.
2. **Identify subdomains and system operations:** map business capabilities and Bounded Contexts; one subdomain, one service, public API plus private store.
3. **Design distributed operations explicitly:** per cross-service write, Saga steps and compensations; per cross-service read, API Gateway/BFF composition or a local CQRS projection fed by events.
4. **Implement each service with clean boundaries:** `clean-architecture`, plus Transactional Outbox and idempotent consumers (`event-driven-architecture`, `write-integrity-fix`).
5. **Verify contracts in CI:** unit tests, service component tests (real test DB, peer services stubbed), and Consumer-Driven Contract tests; keep end-to-end tests to 1-2 critical journeys (`ci-test-reliability`).

**Worth it:** large business-critical systems with multiple cross-functional teams practicing continuous delivery, where independent release velocity, tech heterogeneity, fault isolation, or asymmetric scaling outweigh the distributed tax. **Not worth it:** 1-2 two-pizza teams, pivoting startups, or tightly coupled domains where most actions span 5 services synchronously.

## Block SOA: enterprise SOA versus microservices

SOA works at **enterprise scope** (reuse, heterogeneous legacy integration, ESB, shared enterprise data, common governance); microservices work at **application scope** (agility, independent deployment, smart endpoints, private data, team-owned contracts).

1. **Never build "microservices" around a smart ESB or Canonical Enterprise Data Model.** Orchestration and a shared `CanonicalCustomer` schema in a central bus couple every team's release cycle.
2. **Choose by need:** bridging mainframes, SAP, and multi-protocol B2B calls for an SOA mediation layer; a cloud-native product with autonomous teams calls for microservices (or a modular monolith).
3. **Avoid the ESB bottleneck:** keep business rules in services, not proprietary ESB scripts or XSLT.
4. **Trade reuse for decoupling consciously:** replicate data each context needs via Event-Carried State Transfer (`event-driven-architecture`) rather than sharing one 15-team entity service.
5. **Migrate incrementally:** use Strangler Fig + Anti-Corruption Layer (`validator-input-parser`); untangle the shared SOA database into per-context schemas before splitting runtime services.
6. **Workflow:** audit against the six comparison dimensions, move workflow state machines out of the bus into domain-owned Saga Orchestrators, and enforce single-service table ownership.

## Mistakes to catch

- **The Distributed Monolith:** 12 repositories on one central database or requiring coordinated multi-service deployments.
- **"SOA in microservice clothing":** services sharing one database, lockstep releases, or blocked on a central integration team.
- **Nano-services / entity services:** one service per table (`UserService`, `AddressService`) causing chatty synchronous calls.
- **Unreliable event publishing:** dual-writing to DB and broker, or non-idempotent consumers (`event-driven-architecture`, `write-integrity-fix`).
- **Domain rules inside the ESB or API gateway** where nobody can unit-test them locally.
- **Serverless DB meltdowns or God Actors:** uncapped FaaS bursts exhausting relational connections, or serializing all requests through one actor mailbox.

## Quick Decision Checklist

- [ ] Stable subdomain boundaries, and was a monolith-first start considered?
- [ ] Prerequisites in place: CI/CD, rapid provisioning, centralized logs, tracing, monitoring?
- [ ] Each service deploys independently and owns its private database with no shared tables?
- [ ] Long synchronous chains avoided; timeouts, retries, and circuit breakers on remote calls?
- [ ] Cross-service writes use Sagas with Outbox + idempotent consumers?
- [ ] Consumer-Driven Contract tests gate every pipeline?
- [ ] Business logic kept out of ESBs/gateways; per-context contracts used instead of a canonical model?
- [ ] If using Serverless or Actors/SBA, are connection limits, DLQs, non-blocking handlers, and state boundaries enforced?

## Deep references

- [Mode: Serverless (FaaS & BaaS) Architecture](references/mode-serverless-architecture.md) — read when designing stateless event-triggered functions, mitigating cold starts, protecting relational DBs, or wiring DLQs and IAM.
- [Mode: Actor Model & Space-Based Architecture](references/mode-actor-model-space-based-architecture.md) — read when scaling millions of stateful entities with Actors/Grains or offloading extreme concurrent spikes to Processing Units and in-memory data grids.
- [Nine characteristics (Fowler and Lewis)](references/fowler-lewis-nine-characteristics.md) — read when judging whether a design is really microservices or a distributed monolith.
- [Microservice premium, monolith first and adoption readiness](references/microservice-premium-and-adoption-readiness.md) — read when deciding whether, when, and how to split.
- [SOA vs microservices comparison dimensions](references/soa-vs-microservices-comparison-dimensions.md) — read when comparing scope, data, communication, and governance.
- [SOA vs microservices rules and migration workflow](references/soa-migration-workflow.md) — read for the full six-dimension contrast, ESB rules, and migration steps.
- [Trigger evals](references/trigger-evals.md) — read when tuning the description or checking which skill owns a request.
- [Sources](references/sources.md) — read for URLs, statuses, reading limits, and claims not adopted.
- [references/akka-supervision-and-failure-model.md](references/akka-supervision-and-failure-model.md) — read when you need Akka Actor Model: Messaging, Supervision and Failure Categories.
- [references/aws-lens-failure-management.md](references/aws-lens-failure-management.md) — read when you need AWS Serverless Lens: Failure Management and Pillar Structure.
- [references/baas-faas-tradeoffs.md](references/baas-faas-tradeoffs.md) — read when you need BaaS, FaaS and the Serverless Trade-off Ledger.
- [references/orleans-virtual-actors-runtime.md](references/orleans-virtual-actors-runtime.md) — read when you need Orleans Virtual Actors: Grains, Silos and Runtime Services.
- [references/space-based-architecture-components.md](references/space-based-architecture-components.md) — read when you need Space-Based Architecture: Components, Origins and Fit.
