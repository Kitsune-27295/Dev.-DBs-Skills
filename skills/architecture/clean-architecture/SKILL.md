---
name: clean-architecture
description: "Keep business rules independent of frameworks, UI, and databases across four classic boundary styles: Clean Architecture concentric circles (Dependency Rule, entities, use cases, output ports, presenters, DTOs), Hexagonal / Ports & Adapters (driver and driven ports, adapters, technology-free hexagon), Layered & N-Tier (downward-only logical layers vs physical tiers, strict vs relaxed layers), and MVC (Separated Presentation, thin controllers, ViewModels, Humble Views). Not for DI mechanics and the composition root (use solid-principles) or feature-folder organization (use vertical-slice-architecture). Use when designing, reviewing, or refactoring a codebase for inward dependencies, ports and adapters, N-tier separation, or MVC presentation boundaries."
---

# Clean Architecture (and Boundary-Style Modes)

One idea: protect business policy from frameworks, UI, and storage by enforcing strict dependency direction — **inward** in Clean/Hexagonal, **downward** in Layered/N-Tier, and **Model-ignorant-of-UI** in MVC — so external tools remain replaceable details. Sources and their claims: [references/sources.md](references/sources.md).

## Modes / Use cases

| Mode / Situation | Go to | Read when |
|---|---|---|
| **Clean Architecture (default)** — concentric circles, Entities, Use Cases, Presenters, DTOs | Core procedure below | Designing or auditing a layered domain core with explicit Use Cases and Output Ports |
| **Hexagonal (Ports & Adapters)** — driver/driven ports, technology-free hexagon without forced internal rings | [references/mode-hexagonal-architecture.md](references/mode-hexagonal-architecture.md) | Modeling primary/secondary actors, naming `For...` ports, or isolating adapters without prescribing inner layers |
| **Layered & N-Tier** — horizontal logical layers vs physical network tiers, strict vs relaxed layers | [references/mode-layered-n-tier-architecture.md](references/mode-layered-n-tier-architecture.md) | Organizing Presentation/Business/Data layers, deciding physical tier splits, or avoiding layer sinkholes |
| **MVC (Separated Presentation)** — Domain Model, ViewModel/Presenter, thin Controller, Humble View | [references/mode-mvc-architecture.md](references/mode-mvc-architecture.md) | Separating UI rendering and input handling from domain state in web or rich-client apps |

## Mode synthesis (when to switch out of default circles)

- **Hexagonal (Ports & Adapters):** Treats the application as a single technology-free hexagon talking to primary (driver) and secondary (driven) actors through purpose-named ports, without prescribing concentric layers inside; see [references/mode-hexagonal-architecture.md](references/mode-hexagonal-architecture.md).
- **Layered & N-Tier:** Enforces downward-only calls across Presentation, Business, and Data Access, keeping logical layers in one process until security perimeters or scaling justify physical network tiers; see [references/mode-layered-n-tier-architecture.md](references/mode-layered-n-tier-architecture.md).
- **MVC:** Applies Separated Presentation so the Domain Model knows neither View nor Controller, pushing screen state into ViewModels and keeping Views humble; see [references/mode-mvc-architecture.md](references/mode-mvc-architecture.md).

## Vocabulary (the four concentric circles)

| Circle (inner -> outer) | Meaning | Test sentence |
|---|---|---|
| 1. Entities (Domain) | enterprise-wide business objects and invariants; least likely to change when external details change | "would this rule still exist if we did the business with paper and pencil?" |
| 2. Use Cases (Application) | application-specific business rules that orchestrate data flow to and from Entities | "describes one automated operation of this specific application" |
| 3. Interface Adapters | converts data between Use Cases/Entities and DB, Web, or UI (Controllers, Presenters, Gateways) | "translates between the inner circles and external technology" |
| 4. Frameworks & Drivers | outermost details: web framework, database engine, ORM, UI, external APIs, wiring/bootstrap | "glue code and external tools kept at arm's length" |
| Output Port | interface declared in the Use Case circle, called by the use case and implemented by an outer Adapter (e.g., Presenter) | "how control crosses a circle boundary against the flow of execution" |

## The Dependency Rule (check on every change)

1. **Inward-only source dependencies:** Nothing in an inner circle can mention any name declared in an outer circle (functions, classes, ORM annotations, framework types).
2. **Invert control across boundaries:** When a Use Case (inner) needs a Presenter or Database Gateway (outer), the Use Case defines the **Output Port** interface inside the Use Case circle, and the outer Adapter implements it (DI mechanics live in `solid-principles`).
3. **Pass simple, isolated data structures across boundaries:** Never pass ORM rows, database records, or raw HTTP request objects inward. Crossing data must be simple DTOs or value structs shaped for the **inner** circle.
4. **Frameworks are details, not the architecture:** Keep web frameworks, ORMs, and vendor SDKs in the outermost ring; do not let framework base classes infect Entities or Use Cases.
5. **Four circles are a schematic, not a hard limit:** Add or simplify rings as needed, provided dependencies always point toward higher-level policy.

## Building order

1. **Entities first:** Model core domain entities, value objects, and enterprise invariants with zero external dependencies and pure unit tests.
2. **Use Cases and Ports second:** Write each Use Case (Interactor) with its Request/Response DTOs and required Gateway/Presenter interfaces inside the Application circle; test against in-memory fakes.
3. **Interface Adapters third:** Implement Controllers, Presenters, and persistence Gateways/Repositories adapting external requests and storage to Use Case interfaces.
4. **Frameworks, Drivers, and Composition Root last:** Wire dependency injection, web routes, and database connections in the outermost startup ring.

## Tests per circle

| Circle | Test | Uses |
|---|---|---|
| Entities (Domain) | unit test | nothing external; pure language runtime |
| Use Cases (Application) | unit / acceptance test | in-memory fakes for Gateways/Output Ports; no DB, no web server |
| Interface Adapters (Controllers, Gateways) | integration test | real test DB for Gateways; fake Use Cases for Controllers/Presenters |
| Frameworks & Drivers (Web/App Host) | end-to-end / functional test | full wired application on critical user journeys |

Automate the Dependency Rule with an architecture test (e.g., `NetArchTest` or `ArchUnit`) that fails CI if `Domain` imports `Application`/`Infrastructure` or `Application` imports `Infrastructure`/`Web`.

## When it earns its keep

- **Worth it:** Medium-to-large systems with rich domain rules, long lifespan, multiple delivery mechanisms (Web, CLI, jobs, mobile API), or storage/framework choices likely to evolve.
- **Not worth it:** Simple CRUD utilities, throwaway prototypes, or thin data-proxy services where mapping across 3-4 circles adds boilerplate with zero business policy to protect.

## Mistakes to catch

- **Violating the Dependency Rule for convenience:** Importing an ORM `DbContext`, Prisma client, or HTTP exception directly inside a Use Case or Entity.
- **Passing outer data structures inward:** Returning database entity rows or taking framework `HttpRequest` objects as Use Case arguments.
- **Leaking Entity internals to the external API:** Returning rich domain Entities directly as JSON without a Presenter or Response DTO.
- **Anemic Use Cases + Smart Controllers:** Putting orchestration and business validation inside the Controller while the Use Case only forwards to a Repository.
- **Over-abstracting trivial internal helpers:** Creating a Port/Adapter boundary for deterministic in-memory helpers (date math, string formatting) that are not external agencies.
- **Conflating layers with physical tiers or fat Views:** Adding network hops between layers without a perimeter/scaling need, or putting business branching in Views.

## Quick Decision Checklist

- [ ] Did I pick the right boundary mode (Clean circles, Hexagonal ports, Layered/N-Tier, or MVC) for the problem?
- [ ] Do all source dependencies point inward (or downward in Layered), with no outer name used in an inner circle?
- [ ] Does the Use Case / hexagon own the port interface that the outer adapter implements?
- [ ] Do only simple DTOs cross boundaries, never ORM rows or raw HTTP request objects?
- [ ] Are web frameworks, ORMs, and vendor SDKs confined to the outermost ring?
- [ ] Is business validation in the Use Case / Model, not in the Controller or View?
- [ ] Does an architecture test fail CI when an inner circle imports an outer one?
- [ ] Does this system have enough business policy to be worth the extra boundaries?

## Deep references

- [Mode: Hexagonal Architecture (Ports & Adapters)](references/mode-hexagonal-architecture.md) — read when modeling driver/driven ports, naming `For...` interfaces, or structuring a technology-free hexagon without internal layers.
- [Mode: Layered & N-Tier Architecture](references/mode-layered-n-tier-architecture.md) — read when separating logical layers from physical tiers, choosing strict vs relaxed layers, or avoiding layer sinkholes.
- [Mode: Model-View-Controller (MVC)](references/mode-mvc-architecture.md) — read when applying Separated Presentation, thin Controllers, ViewModels, and Humble Views.
- [The Dependency Rule and Boundary Crossing](references/dependency-rule-and-boundary-crossing.md) — read when enforcing the Dependency Rule or designing ports and presenters.
- [Layers, Stability and Inversion of Control](references/layers-and-inversion-of-control.md) — read for the layer-by-layer rationale and how to place port interfaces.
- [.NET Project Layout and the Composition Root](references/dotnet-layout-and-composition-root.md) — read when mapping the circles to .NET projects and wiring DI.
- [Trigger evals](references/trigger-evals.md) — read when tuning or checking this skill's description.
- [references/implementation-order-and-testing-strategy.md](references/implementation-order-and-testing-strategy.md) — read when you need Implementation Order and Testing Strategy.
- [references/layered-vs-clean-dependency-direction.md](references/layered-vs-clean-dependency-direction.md) — read when you need Traditional N-Layer vs Clean Architecture (.NET guide).
- [references/layers-tiers-and-communication-models.md](references/layers-tiers-and-communication-models.md) — read when you need Layers, Tiers, and Communication Models (Azure N-tier guide).
- [references/mvc-lineage-and-separated-presentation.md](references/mvc-lineage-and-separated-presentation.md) — read when you need MVC Lineage and Separated Presentation.
- [references/mvp-humble-view-and-testability.md](references/mvp-humble-view-and-testability.md) — read when you need MVP, Humble View and Testability of the Presentation Layer.
- [references/ports-and-adapters-conceptual-model.md](references/ports-and-adapters-conceptual-model.md) — read when you need Ports and Adapters: Conceptual Model.
- [references/style-fit-topologies-and-erosion.md](references/style-fit-topologies-and-erosion.md) — read when you need Choosing a Style, Deployment Topologies, and Architecture Erosion.
- [references/use-cases-ports-and-dependency-inversion.md](references/use-cases-ports-and-dependency-inversion.md) — read when you need Use Cases, Command Objects and Dependency Inversion.
- [references/web-mvc-spas-and-two-strands.md](references/web-mvc-spas-and-two-strands.md) — read when you need Web MVC, SPAs and the Two Strands of MVC.
- [references/when-hexagonal-pays-off-costs-and-tradeoffs.md](references/when-hexagonal-pays-off-costs-and-tradeoffs.md) — read when you need When Hexagonal Architecture Pays Off: Costs and Trade-offs.
