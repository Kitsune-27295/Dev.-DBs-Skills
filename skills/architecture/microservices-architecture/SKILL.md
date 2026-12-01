---
name: microservices-architecture
description: "Decide whether and how to build a system as independently deployable services organized around business capabilities, each owning its private database: Fowler and Lewis nine characteristics, Richardson pattern language, the microservice premium, adoption prerequisites, cross-service writes and reads, the distributed-monolith failure, and the contrast with enterprise SOA / ESB (shared data, canonical models, logic in the bus) plus incremental migration off an ESB estate. Not for a single-deployable design (monolith-architecture), event patterns (event-driven-architecture) or function-level compute (serverless-architecture). Use when designing, reviewing or splitting toward microservices, judging whether a design is really microservices, comparing SOA and microservices, or auditing or leaving an ESB estate."
---

# Microservices Architecture (and SOA contrast)

One idea: structure an application as a suite of **independently deployable, loosely coupled services**, each organized around a **business capability (DDD subdomain)**, in its own process, owned by a small cross-functional team, **owning its private database**, trading in-process simplicity for independent deployability and team autonomy. SOA is the enterprise-scope cousin (reuse and legacy integration via a bus); the two optimize opposite forces. Sources and their claims: [references/sources.md](references/sources.md).

## Use-case table

| Task or symptom | Go to |
|---|---|
| "Are these really microservices?" / services share a database or deploy together | Invariants 1-2, Mistakes, [nine characteristics](references/fowler-lewis-nine-characteristics.md) |
| Should we split, and what must exist first? | Invariant 6, [premium and readiness](references/microservice-premium-and-adoption-readiness.md) |
| Cross-service writes or reads | Invariants 3 and 5, decomposition steps 3-4 |
| Comparing SOA with microservices, ESB with business rules | Block SOA, [comparison dimensions](references/soa-vs-microservices-comparison-dimensions.md) |
| Leaving a SOA/ESB estate, canonical data model | Block SOA, [full SOA rules and migration workflow](references/soa-migration-workflow.md) |

## Vocabulary (Fowler, Lewis & Richardson)

| Term | Meaning (test sentence) |
|---|---|
| Service | out-of-process component with network communication that deploys independently ("can I deploy it on Tuesday without redeploying any other?") |
| Business Capability / Subdomain | slice of what the business does (`Order Management`, `Catalog`) that sets a boundary, not a technical layer like "UI service" |
| Database per Service | persistent data private, reachable only through the published API ("no other service holds credentials or writes SQL against my tables") |
| Smart Endpoints, Dumb Pipes | services own domain logic; the fabric only routes (no ESB holding orchestration rules) |
| Saga | local transactions coordinated by asynchronous messages, compensating on failure (consistency without 2PC) |
| Transactional Outbox | atomically persist state change and outbound event locally before relaying (prevents dual-write bugs) |
| Consumer-Driven Contract | client-authored test suite verifying the provider still satisfies the client (catches breaks without 20 live services) |
| ESB / canonical model | SOA's central bus and company-wide data schema; the failure mode when it holds business logic |

## Non-negotiable invariants

1. **Independent deployability is the litmus test.** Lockstep deployment, or a shared mutable library of domain entities forcing simultaneous releases, means a **Distributed Monolith**.
2. **Private database per service.** Never share a table. Other services read or change state only through the versioned API or by subscribing to published events.
3. **Eliminate long synchronous call chains** (`A -> B -> C -> D` multiplies latency and multiplies away uptime). Prefer events, Saga choreography/orchestration, or local read replicas (CQRS / API Composition).
4. **Design for failure at every network boundary:** every remote call can time out; clients degrade gracefully. Mechanics: `circuit-breaker-retry-telemetry`.
5. **No distributed 2PC.** Sagas with explicit compensations for cross-service writes; API Composition or CQRS views for cross-service queries.
6. **Prerequisites before splitting.** Fowler's three: rapid provisioning, basic monitoring (technical and business signals), rapid application deployment; without them do not adopt the style. Distributed tracing and log aggregation are Richardson's observability patterns, a sensible addition (agent inference).

## Building and decomposition order

1. **Verify prerequisites and domain maturity;** confirm whether to start with `monolith-architecture` (plain or modular) first. Decompose only when boundaries are stable and independent delivery or scaling demands it.
2. **Identify subdomains and system operations:** map business capabilities and Bounded Contexts; one subdomain, one service, public API plus private store.
3. **Design distributed operations explicitly:** per cross-service write, Saga steps and compensations; per cross-service read, API Gateway/BFF composition or a local CQRS projection fed by events.
4. **Implement each service with clean boundaries:** `hexagonal-architecture` or `clean-architecture`, plus Transactional Outbox and idempotent consumers (`saga-transactional-outbox-pattern`, `write-integrity-fix`).
5. **Verify contracts in CI:** unit tests, service component tests, Consumer-Driven Contract tests.

Tests: shapes owned by `testing-pyramid-and-shapes`. Specific here: a component test boots the service against its real test database with other services stubbed; contract tests let a provider learn it broke a client without both live; keep end-to-end tests to one or two critical journeys.

**Worth it:** large business-critical systems with multiple cross-functional (stream-aligned) teams practicing continuous delivery, where independent release velocity, technology heterogeneity, fault isolation or asymmetric scaling outweigh the distributed tax. **Not worth it:** 1-2 two-pizza teams, startups still pivoting on the domain, tightly coupled domains where most actions span 5 services synchronously.

## Block SOA: enterprise SOA versus microservices

SOA works at **enterprise scope** (reuse, heterogeneous legacy integration, an ESB, shared enterprise data, common governance); microservices at **application scope** (agility, independent deployment, smart endpoints, private data, team-owned contracts). Six-dimension table and sources in the references.

1. **Never build "microservices" around a smart ESB or Canonical Enterprise Data Model.** Business orchestration, transformation and a shared `CanonicalCustomer` schema in a central bus couple every team's release cycle: the worst failure of heavyweight SOA.
2. **Choose by need:** bridging a mainframe, SAP, Salesforce and legacy SQL over SOAP, MQ, files and REST calls for an SOA integration/mediation layer; a cloud-native product with autonomous teams deploying many times a day calls for microservices (or start with a modular monolith).
3. **Avoid the ESB single point of failure and bottleneck:** keep business rules in services, not proprietary ESB scripts or XSLT; an ESB with logic becomes an untestable, vendor-locked monolith in the network.
4. **Trade reuse for decoupling consciously:** one `CustomerEntityService` shared by 15 apps saves code but needs a 15-team committee and synchronous calls; in microservices replicate the data each context needs via Event-Carried State Transfer (`event-driven-architecture`).
5. **Migrate incrementally** (Strangler Fig plus Anti-Corruption Layer, `dto-mapper-anti-corruption-layer`): no big-bang rewrite; wrap legacy endpoints behind an ACL so new contexts avoid canonical schemas; untangle the shared SOA database first (schemas per Bounded Context) before splitting runtime services. Strangler and ACL are Richardson's patterns; applying them to an ESB estate is agent inference (IBM and AWS give no migration path).
6. **Workflow:** audit the estate against the six dimensions (are "microservices" coarse SOA services on one database or blocked on a central team?); move workflow state machines out of the bus into domain-owned Saga Orchestrators (`saga-transactional-outbox-pattern`); enforce single-service table ownership with cross-boundary data via versioned APIs or events. SOA estate tests: protocol mediation, schema validation, ACL translation, ESB fault isolation so one slow legacy backend does not stall the rest (agent inference).

SOA earns its keep in large enterprises integrating COTS packages, mainframes and multi-protocol B2B where mediation and enterprise-wide cataloging are the problem.

## Mistakes to catch

- **The Distributed Monolith:** 12 repositories on one central database or needing coordinated multi-service deployments.
- **"SOA in microservice clothing":** services sharing one database or locked-step releases, or blocked on a central integration team.
- **Nano-services / entity services:** a service per table (`UserService`, `AddressService`) instead of a cohesive capability or aggregate lifecycle; chatty synchronous calls.
- **Unreliable event publishing:** dual-writing to DB and broker, or non-idempotent consumers (`saga-transactional-outbox-pattern`, `write-integrity-fix`).
- **Breaking API changes without versioning or contract tests.**
- **Domain rules inside the ESB or API gateway** (pricing, eligibility, branching in MuleSoft/BizTalk/Camel/Kong routing) where nobody can unit-test them locally.
- **Canonical data model bottleneck:** forcing Billing, Shipping, Marketing and Support to agree on one 300-field `EnterpriseOrder` instead of per-context models.
- **Synchronous chaining across enterprise services:** 5 chained calls over an ESB so one slow legacy system exhausts thread pools enterprise-wide.

## Quick Decision Checklist

- [ ] Stable subdomain boundaries, and was a monolith-first start considered?
- [ ] Prerequisites in place: CI/CD, provisioning, centralized logs, tracing, monitoring?
- [ ] Each service deploys independently and owns its private database, no shared tables?
- [ ] Long synchronous chains avoided; timeouts, retries, circuit breakers on remote calls?
- [ ] Cross-service writes use Sagas with an Outbox and idempotent consumers?
- [ ] Consumer-Driven Contract tests gate every pipeline?
- [ ] Is the need heterogeneous enterprise integration (SOA) or an agile product (microservices)?
- [ ] Business logic out of the ESB, gateway rules and transformation scripts; per-context contracts instead of a canonical model?
- [ ] Legacy endpoints wrapped in an ACL, migrating incrementally, shared databases untangled first?

## Deep references

- [Nine characteristics (Fowler and Lewis)](references/fowler-lewis-nine-characteristics.md): read when judging whether a design is really microservices or a distributed monolith (a shared database or central rule engine is evidence of SOA-style coupling).
- [Microservice premium, monolith first and adoption readiness](references/microservice-premium-and-adoption-readiness.md): read when deciding whether, when and how to split.
- [SOA vs microservices comparison dimensions](references/soa-vs-microservices-comparison-dimensions.md): read when comparing scope, data, communication and governance (IBM and AWS).
- [SOA vs microservices rules and migration workflow](references/soa-migration-workflow.md): read for the full six-dimension contrast, ESB rules, migration steps and SOA-specific mistakes.
- [Trigger evals](references/trigger-evals.md): read when tuning the description or checking which skill owns a request.
- [Sources](references/sources.md): read for URLs, statuses, reading limits, claims not adopted.
