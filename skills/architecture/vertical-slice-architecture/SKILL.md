---
name: vertical-slice-architecture
description: "Organize codebases along the axis of change across three granularities: Vertical Slice Architecture (per-request slices holding endpoint, validation, handler, and data access with per-slice domain patterns and pipeline behaviors), Package by Feature / Component & Screaming Architecture (feature folders vs encapsulated capability components with domain-revealing top-level names instead of controllers/services/repositories), and Repository Root & Monorepo Architecture (flat roots, internal/ and cmd/ conventions, monorepo vs polyrepo, apps/ and packages/ boundaries, affected-only CI, CODEOWNERS). Not for inward dependency rings or ports (use clean-architecture) or event-sourced/CQRS messaging (use event-driven-architecture). Use when changes touch multiple layer folders at once, when choosing feature vs component packaging, when naming top-level folders, or when structuring a repository root or monorepo."
---

# Vertical Slice Architecture (Feature/Component Packaging & Repo Topology Modes)

One idea (Bogard): **couple along the axis of change** — group everything one request or capability needs together ("minimize coupling between slices, maximize coupling in a slice"), announce the domain in top-level folders, and add repo/monorepo structure only where real ownership or release boundaries exist. Sources and what was not adopted: [references/sources.md](references/sources.md).

## Modes / Use cases

| Mode / Situation | Go to | Read when |
|---|---|---|
| **Vertical Slice Architecture (default)** — per-request slices, per-slice domain patterns, pipeline behaviors | Core procedure below | Refactoring layered controllers/services/repositories into per-request slices or deciding where shared logic lives |
| **Package by Feature / Component & Screaming Architecture** — feature folders vs encapsulated components, domain-revealing names | [references/mode-package-by-feature-component.md](references/mode-package-by-feature-component.md) | Choosing between layer, feature, and component packaging, enforcing internal visibility, or auditing framework-named `src/` trees |
| **Repository Root & Monorepo Architecture** — flat root, `internal/`/`cmd/`, monorepo vs polyrepo, `apps/`/`packages/`, affected CI, `CODEOWNERS` | [references/mode-repository-root-monorepo-architecture.md](references/mode-repository-root-monorepo-architecture.md) | Laying out a new repository root, escalating to a workspace monorepo, or enforcing cross-package boundaries and ownership |

## Mode synthesis (coarser structural scales)

- **Package by Feature / Component & Screaming Architecture:** Replaces horizontal `controllers/`/`services/`/`repositories/` folders with feature folders or capability components (one public interface, hidden internals) whose top-level names reveal the business domain; see [references/mode-package-by-feature-component.md](references/mode-package-by-feature-component.md).
- **Repository Root & Monorepo Architecture:** Starts flat, introduces `internal/` and `cmd/` only as binaries/packages grow, and adopts a monorepo (`apps/*` -> `packages/*`, never reverse) only with a dependency graph, boundary checks, affected-only CI, and `CODEOWNERS`; see [references/mode-repository-root-monorepo-architecture.md](references/mode-repository-root-monorepo-architecture.md).

## 1. Vocabulary

| Term | Meaning |
|---|---|
| Vertical slice | one use case (command or query) with all its concerns in one place |
| Axis of change | things that change together live together |
| Per-slice pattern freedom | each slice picks its own domain-logic approach; start with Transaction Script and refactor as smells appear |
| Cross-cutting behavior | policy shared by slices (validation execution, logging, authorization, transactions) in pipeline behaviors, decorators, or middleware |
| REPR (request, endpoint, response) | common endpoint shape pairing request model, handler/endpoint, and response model |

## 2. Core rules

1. **Organize by request, not by layer.** Endpoint, request/response types, validation, handler, and data access sit together; adding a feature adds a slice without disturbing unrelated features.
2. **Keep slices loosely coupled.** A slice does not call another slice's handler or reuse its private request/response types; if two slices need the same behavior, extract a domain method or publish an in-process event.
3. **Drop pass-through abstractions.** Layered designs force "controller calls service calls repository". A handler may use the data context directly unless a real external boundary needs substitution.
4. **Choose the domain pattern per slice.** Queries: project straight into the response type (`event-driven-architecture`). Simple commands: Transaction Script in the handler. When rules tangle or recur, move behavior into a domain entity or value object. Complex domains may keep a shared Domain core under feature slices (`clean-architecture` governs dependency direction; slices organize behavior).
5. **Share only the same domain concept.** Similar-looking validators or DTOs that can diverge stay separate; shared code is a coupling point. Answer duplication with rule 6 rather than a shared service layer.
6. **Put cross-cutting policy in pipeline or middleware;** feature-specific validation and decisions stay in the slice.
7. **Test through the public boundary against a real database** (usually HTTP); unit-test extracted domain logic when decision complexity justifies it, and consider an architecture test forbidding slice-to-slice imports.

## 3. Building order

1. Create the feature folder and put the endpoint, request, validator, handler, and response in one file or folder.
2. Implement the simplest thing against the data context.
3. Write a slice test through the real pipeline and database.
4. When a handler grows tangled rules or a rule repeats, extract a domain method and add fast unit tests for it.

## 4. Testing strategy

| Target | Test |
|---|---|
| Extracted domain methods | fast unit tests, no mocks |
| Slice validator | unit test with valid and invalid requests |
| Slice end to end | integration test through the real pipeline and a real database (the bulk of the suite) |
| Slice boundaries | optional architecture test on folder or namespace references |

## 5. When it earns its keep

- **Worth it:** Feature-driven web apps, APIs, and modular monoliths where most changes add or alter discrete requests.
- **Not worth it:** A team without refactoring discipline to move tangled rules into the domain (handlers bloat into God scripts), or tiny 2-3 file libraries with no request boundary.

## 6. Mistakes to catch

- **Slice calls slice:** One handler invoking another; use a domain method or an in-process event.
- **Layers rebuilt inside slices:** Adding `IUserRepository` and `IUserService` beneath handlers keeps the old ceremony.
- **One DTO for several slices:** A field added for one screen leaks into or breaks another (`never-trust-the-client`).
- **God handler:** Procedural handlers that never push recurring rules into the domain.
- **Shared base service** for plumbing instead of pipeline behaviors.
- **Monorepo without guardrails:** Putting 10 folders in one repo without a dependency graph, boundary rules, or affected-only CI.

## Quick Decision Checklist

- [ ] Does each feature live in one slice, with slices loosely coupled and no pass-through layer interfaces?
- [ ] Is the domain pattern chosen per slice (projection, Transaction Script, domain entity)?
- [ ] Is shared code limited to the same domain concept, with cross-cutting policy in pipeline/middleware?
- [ ] Do slice tests run against a real database, and are tangled rules refactored into the domain?
- [ ] Do top-level folders reveal the business domain (components/features) rather than framework layers?
- [ ] If structuring a repo or monorepo, is the layout as flat as today's boundaries allow, with `CODEOWNERS` and affected CI?

## Deep references

- [Mode: Package by Feature / Component & Screaming Architecture](references/mode-package-by-feature-component.md) — read when choosing between layer, feature, and component packaging, enforcing encapsulation, or auditing top-level names.
- [Mode: Repository Root Conventions & Monorepo Architecture](references/mode-repository-root-monorepo-architecture.md) — read when laying out a repo root (`internal/`, `cmd/`), deciding monorepo vs polyrepo, or setting `apps/`/`packages/` and CI rules.
- [Bogard's slice principles and trade-offs](references/bogard-slice-principles-and-tradeoffs.md) — read when justifying slices over layers or checking team fit.
- [Slice practice: cross-cutting, testing, literature](references/slice-practice-cross-cutting-testing-and-literature.md) — read when placing shared logic, plumbing, and tests.
- [Trigger evals](references/trigger-evals.md) — read when tuning the description.
- [Sources](references/sources.md) — read for verification status and claims not adopted.
- [references/enforcing-component-encapsulation.md](references/enforcing-component-encapsulation.md) — read when you need Enforcing Component Encapsulation: Visibility, Assemblies and Architecture Tests.
- [references/go-layout-start-flat.md](references/go-layout-start-flat.md) — read when you need Go Project Layout: Start Flat, Grow on Evidence.
- [references/layer-feature-component-trade-offs.md](references/layer-feature-component-trade-offs.md) — read when you need Package by Layer vs Feature vs Component: Trade-offs.
- [references/monorepo-tooling-and-strategy.md](references/monorepo-tooling-and-strategy.md) — read when you need Monorepo Tooling Landscape and Strategy Notes.
- [references/screaming-architecture-argument.md](references/screaming-architecture-argument.md) — read when you need Screaming Architecture: The Argument in Detail.
- [references/screaming-architecture-audit-and-fixes.md](references/screaming-architecture-audit-and-fixes.md) — read when you need Screaming Architecture: Claims, Audit and Fixes (full text).
