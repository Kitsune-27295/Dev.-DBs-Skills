---
name: architecture-decision-trees-tradeoffs
description: "Choose an architecture style, hosting model, or technology by ranking driving -ilities, counting architectural quanta, and naming trade-offs: Richards and Ford worksheets, fitness functions, katas, Azure architecture styles and compute decision tree (IaaS, PaaS, FaaS, containers), plus two specialized structural styles — Microkernel / Plug-in Architecture (minimal core, versioned extension points, registry, isolation dial) and Pipes and Filters (stateless composable filters, pipes, backpressure, claim check). Not for recording ADRs (use arc42-api-contracts-architecture), deep microservice decomposition (use microservices-architecture), or independent second opinions (use multi-agent-coordination). Use when comparing architecture styles, choosing hosting or compute tiers, designing a plug-in/extensible core, or structuring a staged processing pipeline."
---

# Architecture Decision Trees & Trade-Off Analysis (Microkernel & Pipes-and-Filters Modes)

One idea: **there is no universally "best" architecture or technology — there is only the least-worst combination of trade-offs** for a specific **domain topology**, **Architecture Quantum**, and prioritized set of **Architectural Characteristics (`-ilities`)**. Select candidate topologies systematically rather than by hype or familiarity. Sources and their claims: [references/sources.md](references/sources.md).

## Modes / Use cases

| Mode / Situation | Go to | Read when |
|---|---|---|
| **Style & Compute Selection (default)** — `-ilities`, quanta, cross-style matrix, Azure compute tree, katas | Core procedure below | Comparing monolith vs microservices, picking hosting (IaaS/PaaS/FaaS/K8s), or running a trade-off review |
| **Microkernel / Plug-in Architecture** — minimal stable Core System, standard versioned Extension Points, Registry, Isolation Dial | [references/mode-microkernel-plugin-architecture.md](references/mode-microkernel-plugin-architecture.md) | Designing an extensible host (IDE, CLI/agent harness, tax/rule engine, third-party plug-in ecosystem) |
| **Pipes and Filters (Pipeline)** — stateless single-responsibility filters, pipes, backpressure, ordering, claim check | [references/mode-pipes-and-filters-pattern.md](references/mode-pipes-and-filters-pattern.md) | Designing ETL, stream/batch transformations, or multi-stage message processing pipelines |

## Mode synthesis (specialized structural styles)

- **Microkernel / Plug-in Architecture:** Keeps a minimal Core System ignorant of concrete plug-ins, enforces mutually independent plug-ins behind one versioned Extension-Point contract, and sets the Isolation Dial (in-process vs sandbox/WASM/container) to match trust — see [references/mode-microkernel-plugin-architecture.md](references/mode-microkernel-plugin-architecture.md).
- **Pipes and Filters:** Composes stateless, neighbor-ignorant filters over in-process streams first and promotes pipes to queues only when measured bottlenecks or isolation justify it, with explicit backpressure, idempotency, and claim checks for large payloads — see [references/mode-pipes-and-filters-pattern.md](references/mode-pipes-and-filters-pattern.md).

## Vocabulary (Richards, Ford & Azure Architecture Center)

| Term | Meaning | Test sentence |
|---|---|---|
| First Law of Software Architecture | *"Everything in software architecture is a trade-off"* (Richards & Ford) | "if you think an option has zero downsides, you haven't found its trade-off yet" |
| Why over how | rationale outlives mechanics | "document why an option won and why alternatives lost (`arc42-api-contracts-architecture`)" |
| Architecture Characteristics (`-ilities`) | non-domain design consideration that influences structure and is critical to success (**Operational**, **Structural**, **Cross-Cutting**) | "pick the top 3-5 driving `-ilities` rather than over-specifying all 20" |
| Architectural Quantum | independently deployable artifact with **high functional cohesion** and **synchronous connascence** | "services sharing one database are hard to treat as separate quanta" |
| Domain vs. Technical Partitioning | grouping top-level modules by **business subdomain** vs **technical layer** | "match codebase partitioning to the axis along which changes actually occur" |
| Architecture Styles Worksheet | Richards and Ford comparison chart rating styles per characteristic | "match prioritized `-ilities` against documented style trade-offs before picking frameworks" |
| Architectural Kata | Ted Neward's design workshop for practicing style selection under explicit business constraints | "practice articulating trade-offs before making irreversible bets" |

## Step-by-Step Style & Trade-Off Selection Heuristic

1. **Discover and constrain Driving Architecture Characteristics (Target 3-5):**
   - Separate **Explicit** requirements (SLAs, compliance, latency targets) from **Implicit** requirements (availability, data integrity, security).
   - Classify along **Operational** (scalability, elasticity, availability, recoverability, performance), **Structural** (modularity, testability, deployability, maintainability, extensibility), and **Cross-Cutting** (security, privacy, legal, accessibility).
   - *Rule against over-specification:* Avoid the Vasa warship trap — limit stakeholders to 3-5 driving `-ilities` and name the exact requirement behind each.
2. **Determine Architecture Quanta and Partitioning Axis:**
   - Count distinct **Architectural Quanta** (e.g., an admin catalog back-office vs a sub-second peak-elastic checkout path = 2 candidate quanta).
   - Decide **Monolith vs. Distributed** (`monolith-architecture` vs `microservices-architecture`) accounting for the **8 Fallacies of Distributed Computing** and **Stamp Coupling**.
   - Choose **Domain Partitioning** (`monolith-architecture`, `vertical-slice-architecture`) when business workflows change independently; choose **Technical Partitioning** (`clean-architecture`) only for smaller systems organized around technical tiers.
3. **Map Styles to Domain Topology & Forces (Cross-Style Decision Matrix):**

| Candidate Style / Skill | Partitioning & Dependency Shape | Strong `-ilities` (When to Pick) | Core Trade-Offs (Cost Paid) |
|---|---|---|---|
| `clean-architecture` | Technical layers / concentric circles; inward or downward calls | Low upfront cost, familiarity, strong boundary discipline, legacy migration | Layer boilerplate; **Architecture Sinkhole** pass-through overhead |
| `monolith-architecture` | Single deployable quantum partitioned internally by Bounded Contexts | Simplicity, strong ACID consistency, in-process speed, low ops overhead (*Monolith First*) | Shared runtime/release blast radius unless strict module + schema boundaries hold |
| **Pipes and Filters** ([mode](references/mode-pipes-and-filters-pattern.md)) | Stateless filters connected by unidirectional pipes | Extensibility, batch/stream ETL, composable transformations | Poor interactive request/response ergonomics; serialization and ordering overhead |
| **Microkernel / Plug-in** ([mode](references/mode-microkernel-plugin-architecture.md)) | Minimal core + isolated versioned plug-ins | Customizability, third-party extensions, product variants | Plug-in compatibility governance, versioning matrix, fault isolation if in-process |
| `event-driven-architecture` | Decoupled producers & consumers via broker/stream (`Pub/Sub` or log) | Asynchronous scalability, fault isolation, near-real-time IoT/streaming | Eventual consistency, idempotency (`write-integrity-fix`), tracing complexity |
| **Web-Queue-Worker** (Azure) | Stateless web front-end + async queue + background worker pool | Simple domains with heavy async jobs; independent worker scaling | Front-end and workers can degrade into tangled monoliths without discipline |
| `microservices-architecture` | Domain-partitioned autonomous services + private data per service | Independent deployability, polyglot tech, selective scaling & team autonomy | Distributed transactions (`event-driven-architecture`), network latency, DevOps cost |
| **Actor / Space-Based** (`microservices-architecture`) | Partitioned in-memory Processing Units or Actors + async write-behind | Extreme, unpredictable concurrent load (bidding, ticketing, trading, IoT) | Eventual DB consistency, rebalancing, complex distributed state debugging |
| **Big Data / Big Compute** (Azure) | Partitioned data lakes/streams or parallel batch pools | Massive analytics/ML or CPU/GPU-heavy scientific simulations | Batch latency, cluster scheduling overhead, specialized storage pipelines |

4. **Match Compute Hosting Model (Azure Compute Decision Tree: IaaS vs. PaaS vs. FaaS):**
   - **Migration vs. Greenfield:** For **Lift-and-Shift**, start with **IaaS VMs**; refactor to **Cloud-Optimized** containers or serverless only when timeline/budget justify redesign.
   - **Control vs. Operational Overhead:**
     - **Full OS / Custom Kernel:** **IaaS VMs** (highest patching/network burden).
     - **Managed Web / API (Low Ops):** **PaaS Web App** or simple **Single Container Execution**.
     - **Event-Driven, Short-Lived, Scale-to-Zero Bursts:** **FaaS** (watch cold starts and DB connections; see `microservices-architecture`).
     - **Serverless Containers vs. Full Kubernetes:** Pick **Managed Serverless Containers** (e.g., Container Apps) for event-driven microservices without managing K8s APIs; pick **Managed Kubernetes (AKS)** only when teams have cluster ops skills and explicitly need K8s APIs/CRDs/service mesh.
     - **Parallel HPC / Batch:** Dedicated **Managed Batch Compute** scaling to zero.
   - **Polyglot Workload Rule:** Evaluate each component separately — combining PaaS APIs, FaaS triggers, and Batch jobs is normal.
5. **Re-Verify Data Stores & Multi-Region Topology Before Recording an ADR:**
   - Separate **OLTP** operational stores from **OLAP**/analytical stores (`technology-choices-overview`).
   - Check multi-region failover early (most managed compute is single-region by default).
   - Record the winning style, compute choice, driving `-ilities`, and rejected options in `arc42-api-contracts-architecture` with Fitness Functions (`ArchUnit`/CI checks) to prevent drift.

## Architectural Katas & Review Checklist

- **Justify via Concrete Drivers:** Name the 3-5 driving `-ilities` *and* the exact requirement forcing each (e.g., "flash sale spikes" -> Elasticity, not "good performance").
- **Prefer Synchronous by Default, Asynchronous When Needed:** Justify paying the eventual-consistency and tracing tax.
- **Avoid Decision Anti-Patterns (Richards & Ford):** **Covering Your Assets** (deferring out of fear), **Groundhog Day** (re-debating undocumented choices), and **Email-Driven Architecture** (decisions buried in email instead of a shared log).
- **Map Multi-Cloud by Workload Pattern:** Compare PaaS, FaaS, managed K8s, and pub/sub capabilities before matching vendor SKU names.

## Mistakes to Catch

- **Chasing star ratings without domain context:** Picking Microservices or EDA while ignoring team size (e.g., 4 engineers) and ACID needs.
- **Confusing shared-DB services with multiple quanta:** Splitting compute into 5 deployables over one shared schema adds distributed pain without decoupling the quantum.
- **Treating Kubernetes as the greenfield default:** Paying cluster ops overhead when PaaS or serverless containers meet every SLA.
- **Evaluating only happy-path functional requirements:** Ignoring failure modes, regional SLA limits, or team operational skills.
- **Unbounded pipelines or leaky plug-in cores:** Putting `if (plugin.name === ...)` in a microkernel core or promoting in-process filters to queues without backpressure.

## Quick Decision Checklist

- [ ] Did I name the top 3-5 driving `-ilities` and the exact requirement that forces each?
- [ ] Did I count architectural quanta before choosing monolith vs distributed?
- [ ] Does the partitioning axis match the axis along which changes actually occur?
- [ ] Did I weigh team size and ACID needs instead of picking a style by star rating alone?
- [ ] Is Kubernetes justified, or would PaaS or serverless containers meet every SLA?
- [ ] If using Microkernel or Pipes-and-Filters, are standard contracts, isolation/backpressure, and failure handling explicit?

## Deep references

- [Mode: Microkernel / Plug-in Architecture](references/mode-microkernel-plugin-architecture.md) — read when designing a minimal core with versioned extension points, plug-in registry, compliance tests, and isolation dial.
- [Mode: Pipes and Filters (Pipeline) Pattern](references/mode-pipes-and-filters-pattern.md) — read when structuring stateless processing stages, in-process vs queue pipes, backpressure, ordering, and claim checks.
- [Architecture styles as constraints](references/architecture-styles-as-constraints.md) — read when comparing N-tier, queue-worker, microservices, event-driven, and big data/compute.
- [Azure compute decision tree and technology-choice guides](references/azure-compute-and-technology-choice-guides.md) — read when choosing a hosting model or covering all decision categories.
- [Characteristics, quanta and fitness functions](references/characteristics-quanta-and-fitness-functions.md) — read when ranking `-ilities`, counting quanta, or defining measurable checks.
- [Style trade-offs, selection, ADRs and risk storming](references/style-tradeoffs-and-decision-making.md) — read when picking among Richards/Ford styles and recording the decision.
- [Worksheets and katas](references/worksheets-and-katas-practice.md) — read when running a style-selection exercise.
- [Trigger evals](references/trigger-evals.md) — read when tuning or checking this skill's description.
- [references/distributed-pipeline-design-issues.md](references/distributed-pipeline-design-issues.md) — read when you need Pipes and Filters: Design Issues When Filters Are Hosted Separately.
- [references/microkernel-principles-and-partitioning.md](references/microkernel-principles-and-partitioning.md) — read when you need Microkernel Principles, Partitioning and Extensions.
- [references/pipeline-style-and-reliability-companions.md](references/pipeline-style-and-reliability-companions.md) — read when you need Pipeline Style Taxonomy and Reliability Companion Patterns.
- [references/plugin-isolation-failure-modes-and-verification.md](references/plugin-isolation-failure-modes-and-verification.md) — read when you need Plugin Isolation, Failure Modes and Verification.
