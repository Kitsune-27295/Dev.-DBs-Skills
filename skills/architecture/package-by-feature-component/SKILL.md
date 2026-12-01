---
name: package-by-feature-component
description: "Organize, name or refactor folder, package and module structure so a change opens one place and the top level announces the domain: replace horizontal Package by Layer (controllers/, services/, repositories/) with Package by Feature or Package by Component (one public interface per capability, implementation hidden), enforce visibility with architecture tests, and audit whether top-level folders and use-case names show the business (screaming architecture) instead of the framework (controllers/, models/, prisma/). Not for per-request slices with CQRS (vertical-slice-architecture), repository root layout (repository-root-monorepo-architecture), dependency direction (clean-architecture) or the Common Closure Principle itself (solid-principles). Use when a folder tree is grouped by technical layer and changes touch many folders, when choosing feature folders vs components, or when asked what a codebase communicates at first glance."
---

# Package by Feature / Component, and Screaming Architecture

One idea: stop grouping files by technical stereotype (`controllers/`, `services/`, `repositories/`, `models/`), where every business change touches every folder and every type must be `public`; group by what changes together, as **Package by Feature** (one folder per feature) or **Package by Component** (one business capability, one public interface, hidden internals), and make the top level **announce the domain** (a clinic, a ledger), not the framework. Sources and what was read: [references/sources.md](references/sources.md).

> **Scope boundary:** the Common Closure Principle (why co-changing code belongs together) is owned by `solid-principles`. Per-request slices and CQRS: `vertical-slice-architecture`. Root layout and catch-all folders at repo level: `repository-root-monorepo-architecture`. Dependency direction and the Dependency Rule: `clean-architecture`; ports and adapters: `hexagonal-architecture`. This skill owns the choice between layer, feature and component, how to enforce the boundary, and what top-level names communicate.

## Use-case table

| Task or symptom | Go to |
|---|---|
| Every ticket touches controllers, services and repositories | Sections 2 and 5 |
| Feature folders or components? | Section 3, [trade-offs](references/layer-feature-component-trade-offs.md) |
| Other modules bypass the service and hit the repository | Section 4, [enforcement ladder](references/enforcing-component-encapsulation.md) |
| `src/` says "Next.js" or "Rails", not what the product does | Section 6 (audit), [the argument](references/screaming-architecture-argument.md) |
| Generic `UserService.update` / `OrderManager` names | Section 6 step 3 |

## 1. The three packaging styles

| Style | Top-level structure | Visibility of internals | Best fit |
|---|---|---|---|
| **Package by Layer** | `Web`, `Business`, `Data` (projects or folders) | Types must be `public` so layers can call each other | Avoid as the top-level split |
| **Package by Feature** | `orders/place-order/`, `policies/renew-policy/`, each holding command, handler, validator, repository, view model | Mostly feature-local; share little across features | Many small, independent features with little shared code |
| **Package by Component** | `orders/` exposes one public interface; services, repositories and entities stay internal; delivery (web, CLI) is separate and calls only the interface | Only the component interface is public | Clear business capabilities needing encapsulation or later extraction |

The author this skill builds on (Jovanovic) recommends: start with components, organize features inside each. A component resembles a module in a modular monolith (`monolith-architecture`).

## 2. Why Package by Layer fails

1. One feature spans several projects, so a change touches all of them (the co-change problem: `solid-principles`).
2. `public` types let any class bypass a layer (a controller calling a repository directly), hiding dependencies.
3. The folder tree shows plumbing, not what the application does.
4. Layers are a dependency-direction idea (`clean-architecture`), not a mandate to scatter one feature across projects.

## 3. Choose feature or component

- **Feature** folders when an endpoint maps almost 1:1 to a use case and features rarely share code.
- **Component** when a capability has several entry points or needs a hard boundary; other code reaches its data only through the component interface.
- Default for a new codebase: components with feature folders inside (the article's recommendation, a judgment, not a rule).
- A tiny tool with 2 or 3 files stays flat (`repository-root-monorepo-architecture`).

## 4. Enforce the boundary (escalate only on failure)

1. **Visibility first:** implementations `internal`/package-private/unexported (`sealed` in C#), expose only the component interface. C# `internal` is scoped to an assembly, so inside one project it cannot stop every violation; Java package-private works per package.
2. **Architecture tests:** fail the build on a forbidden dependency (controllers depend only on component interfaces). Tools live with `clean-architecture` and `layered-n-tier-architecture`; add the test in the same change that introduces the component.
3. **Separate assembly/module per component:** strongest, but adds build complexity, slower IDE navigation and more deployables; use only after a violation steps 1-2 could not stop.

Never widen visibility to make a test compile; test through the public interface. Mantra: pragmatism beats purism.

## 5. Refactoring order

1. Inventory the domain nouns and use-case verbs hidden in the layer folders.
2. One folder per capability, named for the business, not a framework.
3. Move one vertical slice at a time with its tests (`layered-refactor`): endpoint, handler, validator, DTOs, queries.
4. Tighten visibility right after each move.
5. Add the architecture test, then repeat.

Tests: **component** black-box through the public interface (test database or in-memory adapter); **feature** a slice test (request to response plus state) co-located with the folder.

## 6. Screaming architecture: what the top level announces

Source claims (Martin, 2011): a system should reveal its business domain, not its technologies; architecture supports use cases (Jacobson); frameworks are tools to be used, not architectures to be conformed to; the web is a delivery detail; use cases unit-test without a web server or database.

Audit (about 15 minutes):
1. **First-impression test:** list the top two levels of the source tree with package manifests hidden. Can a stranger name the industry and the product? (heuristic, not a quote)
2. **Count names:** domain nouns and use-case verbs versus technical stereotypes (`controllers`, `services`, `utils`, `dto`).
3. **Use-case names:** replace `UserService.update(id, data)` or `OrderManager` with business verbs (`ApproveLoanApplication`, `DischargePatient`).
4. **Framework imports:** grep use-case and entity files for framework or ORM types; they should be plain objects.
5. **Test without infrastructure:** run one use case in a unit test with no HTTP and no database.

Fixing: name top-level folders after capabilities (`scheduling/`, `billing/`; grouping inside is sections 1-4); framework-required directories (routes, `app/`) stay thin drivers that parse and call the core; in a single-context service `domain/` and `application/` with capability folders inside is acceptable, in a multi-context system the top level names the contexts (`monolith-architecture`), both pass if the business shows first (inference). Do not just rename `controllers/` without moving logic: cosmetic. Does not apply to a library whose domain is the technical mechanism itself (an HTTP router). Full claims, audit and fixes: [screaming architecture audit and fixes](references/screaming-architecture-audit-and-fixes.md).

## Mistakes to catch

- **Fake package by feature:** `controllers/orders/` on top while `services/` and `models/` stay shared and public.
- **Everything still exported:** files moved into `orders/` but the repository re-exported so `shipping/` calls it directly.
- **Cross-feature imports:** `checkout/` importing private types from `cart/`; go through the owner's interface.
- **A catch-all folder reborn:** `common/` or `shared/` refilled; one-feature types belong in it, truly shared ones get a specific name.
- Generator trees holding all business rules, vague nouns, framework types in domain folders, or the slogan read as license to mix SQL and HTML into features: see the audit reference.

## Quick Decision Checklist

- [ ] Code grouped by what changes together, and a typical change opens one folder?
- [ ] Feature or component chosen on purpose (section 3)?
- [ ] Implementations hidden, only the component interface public, a build-failing check guarding it?
- [ ] Features reach each other only through a public interface?
- [ ] Would a stranger guess the domain from the top two levels; use cases named in business verbs?
- [ ] Entities and use cases free of framework types; one use case testable without server or database; framework directories thin?

## Deep references

- [Layer vs feature vs component trade-offs](references/layer-feature-component-trade-offs.md): read when choosing the top-level packaging scheme.
- [Enforcing component encapsulation](references/enforcing-component-encapsulation.md): read for the visibility, assemblies and architecture-test ladder.
- [Screaming architecture argument](references/screaming-architecture-argument.md): read when judging what a repo layout communicates.
- [Screaming architecture audit and fixes](references/screaming-architecture-audit-and-fixes.md): read for the original claims table, full audit and "when it does not apply".
- [Trigger evals](references/trigger-evals.md): read when tuning the description.
- [Sources](references/sources.md): read for retrieved statuses, reading limits, claims not adopted.
