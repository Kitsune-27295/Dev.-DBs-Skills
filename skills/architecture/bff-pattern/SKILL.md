---
name: bff-pattern
description: "Design client-aligned frontend and edge architectures: Backend for Frontend (BFF) — one team-owned edge backend per user experience (web, mobile, third party) doing screen-shaped aggregation and payload narrowing with no domain rules, weighing BFF vs GraphQL vs plain gateway — and Micro-Frontends Architecture — slicing a web UI vertically by business domain so autonomous teams deploy independently at runtime via a thin App Shell, isolated CSS/state, and narrow URL/DOM contracts. Not for shared edge TLS/throttling/routing (use api-design) or backend service decomposition (use microservices-architecture). Use when distinct client experiences need tailored APIs, a shared backend or frontend monolith blocks UI teams, a BFF route must narrow a response, or multiple teams need independently deployable web UI slices."
---

# BFF (Backend for Frontend) & Micro-Frontends Architecture

One idea: eliminate shared edge and UI release bottlenecks by giving each user experience or vertical domain team its own **client-aligned edge service (BFF)** — and, when multiple autonomous teams collide in a frontend monolith, its own **independently deployable UI slice (Micro-Frontend)**. Sources, retrieved statuses and unconfirmed claims: [references/sources.md](references/sources.md).

Boundaries: shared edge TLS/auth/throttling/routing is `api-design`; retries/breakers/bulkheads are `twelve-factor-cloud-native`; authorization decisions are `authn-authz-guard`; backend service decomposition is `microservices-architecture`.

## Modes / Use cases

| Mode / Situation | Go to | Read when |
|---|---|---|
| **BFF Pattern (default)** — one edge backend per user experience, screen-shaped aggregation, payload narrowing | Core procedure below | Distinct clients (web, mobile, 3rd party) need different API shapes, a shared API blocks UI teams, or a BFF route narrows responses |
| **Micro-Frontends Architecture** — vertical UI slices, thin App Shell, runtime integration, CSS/state isolation | [references/mode-micro-frontends-architecture.md](references/mode-micro-frontends-architecture.md) | Splitting a Frontend Monolith across autonomous vertical teams for independent UI deployments |

## Mode synthesis (vertical UI decomposition)

- **Micro-Frontends Architecture:** Extends vertical domain ownership into the browser via a thin Container/App Shell and runtime integration (SSR, runtime JS, or Web Components — not build-time npm packages), enforcing zero shared global store, strict CSS isolation, and narrow URL/attribute/`CustomEvent` contracts; see [references/mode-micro-frontends-architecture.md](references/mode-micro-frontends-architecture.md).

## 1. Vocabulary

| Term | Meaning |
|---|---|
| BFF | single-purpose server-side service for one user experience, maintained by the same team as that UI (Newman) |
| General-purpose API backend | shared backend accumulating features for every client until it becomes a multi-app release bottleneck |
| API gateway | one shared entry point that proxies or fans out to services; BFF is the per-client-kind specialization |
| Aggregation (API Composition) | BFF calls several downstream services in parallel and returns one screen-shaped payload to cut client round trips |

## 2. Rules

1. **One BFF per user experience, owned by the UI team.** The UI team controls language, release cadence, and prioritization. Count BFFs by experience and team divergence, not device count (similar iOS/Android apps can share one BFF).
2. **Presentation adaptation and aggregation only.** A BFF holds client-specific shaping for one experience. Business rules, authoritative state, and pricing stay in domain services; a rule both clients need lives there once.
3. **Cross-cutting concerns are a placement decision, not a given.** Decide once (and record in an ADR) whether token validation, rate limiting, and routing live in an upstream API gateway or inside each BFF; keep per-client authorization in the BFF.
4. **Aggregate in parallel and decide partial failure per screen.** Fan out independent downstream calls concurrently with explicit timeouts and a per-screen partial-failure policy (e.g., drop a stock badge rather than failing the whole page), ensuring the client renders partial payloads (`api-design`, `twelve-factor-cloud-native`).
5. **Accept some duplication across BFFs.** Tolerate small cross-BFF duplication ("third time" before abstracting) rather than coupling UI teams through a shared BFF or bloated library.

## 3. Decide whether you need a BFF

1. **Count experiences.** One UI against one backend (or interfaces making identical requests): no BFF. Desktop web often needs none unless SSR or aggregated response caching demands it.
2. **Check alternatives first.** GraphQL with frontend-specific resolvers or a plain API gateway may already solve the problem.
3. **Price it.** More BFFs add deployment lifecycles, security surface, and an extra network hop to verify against SLOs.
4. **Third parties.** A dedicated third-party BFF avoids freezing a general API for slow-moving integrators.
5. **Ownership.** Strongest when UI and backend service teams are separate and deploying extra services is cheap.

## 4. Building order

1. Draw one boundary per autonomous UI team or experience.
2. Let the UI team define the screen-shaped contract (REST endpoints or a scoped GraphQL schema).
3. Fan out to downstream services concurrently with explicit timeouts and a written partial-versus-fail rule per endpoint.
4. Deploy on the paired client's release cadence.
5. Narrow every backend payload to what the screen renders; see [references/route-handler-narrowing-example.md](references/route-handler-narrowing-example.md).

## 5. Mistakes to catch

- **One giant "smart gateway" doing per-client shaping for every client** under a central team: the bottleneck BFF exists to remove.
- **Domain rules or a primary database in a BFF,** causing web and mobile to diverge on business behavior.
- **Merging BFFs back into one shared BFF** over tiny duplication.
- **Sequential downstream calls** where calls are independent, or **one secondary failure failing the whole screen**.
- **Treating an upstream failure as an empty 200** in a route handler.
- **Build-time micro-frontends or shared global Redux stores:** Coupling UI deploys through npm packages or cross-team state destroys independent deployability.

## Quick Decision Checklist

- [ ] More than one distinct client experience, or a shared backend/frontend monolith blocking UI teams?
- [ ] GraphQL resolvers or a plain gateway ruled out for a stated reason?
- [ ] One BFF per experience owned by the UI team, with no domain rules or primary database inside?
- [ ] Perimeter placement (gateway vs in-BFF) decided and recorded?
- [ ] Parallel downstream calls with timeouts, payload narrowing, and a per-screen partial-failure rule?
- [ ] Extra hop and operating cost checked against SLOs?
- [ ] If using Micro-Frontends, are deployments runtime-independent with isolated CSS and no shared global store?

## Deep references

- [Mode: Micro-Frontends Architecture](references/mode-micro-frontends-architecture.md) — read when splitting a web UI into vertically owned, runtime-composed micro-frontends with isolated CSS, state, and App Shell routing.
- [Newman on BFF ownership and aggregation](references/newman-bff-ownership-and-aggregation.md) — read when deciding how many BFFs, who owns them, and how to handle aggregation and duplication.
- [Azure and microservices.io considerations](references/azure-and-microservices-io-considerations.md) — read when weighing BFF vs gateway vs GraphQL, or sizing the cost.
- [Route handler narrowing example](references/route-handler-narrowing-example.md) — read when writing a BFF route that validates input and narrows a backend response.
- [Trigger evals](references/trigger-evals.md) — read when tuning this skill's description.
- [Sources](references/sources.md) — read for every URL with retrieved status, reading limits, and claims not adopted.
- [references/contracts-styling-sharing-and-testing.md](references/contracts-styling-sharing-and-testing.md) — read when you need Micro Frontends: Styling, Shared Libraries, Communication, Backend and Testing.
- [references/custom-elements-ssi-and-composite-ui.md](references/custom-elements-ssi-and-composite-ui.md) — read when you need Custom Elements, Server-Side Includes and Service-Shaped UI.
- [references/integration-approaches-trade-offs.md](references/integration-approaches-trade-offs.md) — read when you need Micro Frontends: Integration Approaches and Trade-offs.
