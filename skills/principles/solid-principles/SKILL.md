---
name: solid-principles
description: "Apply SOLID without ceremony: the no-ceremony test (no IFoo for a single implementation behind no I/O or test seam), Liskov and Interface Segregation checks, pure core with thin I/O wrappers; Single Responsibility as cohesion by reason to change (actor, change-axis map, git co-change, Common Closure Principle); Open-Closed as a seam with Strategy and the conditional-to-Strategy refactoring; Dependency Inversion with constructor/setter injection, the Composition Root and why Service Locator hides dependencies. Not for sharing vs duplicating code (ssot-and-dry), when to abstract (kiss-yagni-aha), layer dependency direction (clean-architecture, hexagonal-architecture) or folder layout (package-by-feature-component). Use when reviewing code for SOLID or interface overuse, splitting a god class edited for unrelated requests, replacing a growing switch with a strategy, removing new or container.resolve from business code, or deciding where wiring belongs."
---

# SOLID Principles (pragmatic, one router)

One idea: treat every abstraction (helper, base class, `IFoo`) as carrying real coupling cost, and let each principle guide module-level structure instead of adding ceremony. Martin's *SOLID Relevance* (2020): the principles still guide structure at module and component level; they are not a license for mechanical ceremony. Sources, fetch outcomes and unadopted claims: [references/sources.md](references/sources.md).

Neighbors (owners, not repeated here): DRY, SSOT and Bounded Context limits `ssot-and-dry`; Rule of Three, Wrong Abstraction, AHA `kiss-yagni-aha`; four costs of building ahead `yagni-evolutionary-architecture`; architecture-level dependency direction `clean-architecture`, `hexagonal-architecture`; whole-system plugins `microkernel-plugin-architecture`; folder layout `package-by-feature-component`; bounded-context splits `ddd-domain-heuristics-debiasing`.

## Use-case table

| Task or symptom | Go to |
|---|---|
| `IFoo` with one implementation, Liskov or ISP doubt | Overview table and no-ceremony rule |
| Pure logic mixed with I/O, hard to test | Overview, pure core |
| Class edited for unrelated tickets, god class, "SRP = one method" | Block SRP, [SRP actors](references/srp-actors-and-reasons-to-change.md), [recipes](references/srp-refactoring-recipes.md) |
| Packages that always change together | Block SRP (CCP), [cohesion and CCP](references/cohesion-and-common-closure.md) |
| Every new variant edits the same `switch` | Block OCP, [conditional-to-strategy recipes](references/ocp-refactoring-recipes.md) |
| `new Adapter()` or `container.resolve` in business code | Block DIP, [DI forms](references/di-forms-and-tradeoffs.md), [service locator](references/service-locator-anti-pattern.md) |
| Where to put the wiring or the container | Block DIP, [composition root](references/composition-root.md) |

## Overview: SOLID pragmatically

| Principle | Core rule | Misreading to reject |
|---|---|---|
| **S** Single Responsibility | group code that changes for the same reason, separate what changes for different reasons; the reason traces to one stakeholder group | "a class or function must do one tiny thing": over-fragmented pass-through helpers (`codebase-design`) |
| **O** Open-Closed | change behavior by adding code behind a stable boundary instead of editing tested core policy | speculative plugin factories for one hard-coded implementation |
| **L** Liskov Substitution | callers must not be confused by any implementation of an interface; it concerns subtyping including duck-typed implied interfaces, not only inheritance. Smell: `instanceof` at call sites, `NotImplementedError` in an interface method, a no-op override (Refused Bequest) | treating a shared base class as proof of substitutability |
| **I** Interface Segregation | keep interfaces small so clients do not depend on what they do not use; cost is highest in statically typed, separately built code (an unused change can force rebuild and redeploy), lower but not zero in dynamic languages | wrapping every concrete `UserService` in a 1-to-1 `IUserService` "for SOLID" |
| **D** Dependency Inversion | source dependencies point at abstractions the policy owns, especially across boundaries such as database or HTTP | inverting stable standard-library or pure value helpers |

**No-ceremony rule (this skill's own guidance; Martin's *Interface Considered Harmful* is a language-design dialogue about the Java/C# `interface` keyword and says nothing about single-implementation interfaces or test seams):** do not create an `IFoo` for a concrete `Foo` with one implementation behind no I/O boundary or test seam. `codebase-design`: one adapter is a hypothetical seam, two adapters a real one. With structural or dynamic typing (TypeScript, Go, Python) a boundary can be a type alias, protocol or function type declared by the consumer when the second implementation appears. Read before citing the article against `IFoo` boilerplate: [careful reading](references/interface-considered-harmful-reading.md).

**Abstraction timing:** do not extract on the second occurrence; check the copies share an actor and a reason to change, and re-inline a shared helper that grew mode flags (`kiss-yagni-aha`).

**KISS, pure core, thin shell** (Harvard Kempner handbook, plus this skill's wording where marked): simplest construct that works, plain functions and data containers, deep inheritance avoided ("composition over inheritance" is this skill's wording). Keep calculation pure (deterministic, no I/O, no hidden global state), push file, network, logging and retries to a thin outer wrapper, inject dependencies so tests substitute doubles (`tdd`, `codebase-design`). Specific errors (skill wording; the page asks for clear specific messages, not "fail fast"): validate external input at the boundary (`defensive-domain-modeling`) and raise errors naming the offending value, never swallow exceptions or return ambiguous defaults. Notes: [Kempner notes](references/harvard-kempner-design-principles-notes.md), [Martin primary-source notes](references/martin-solid-primary-source-notes.md).

## Block SRP: cohesion by change axis

**Gather what changes for the same reason; separate what changes for different reasons.** A "reason" is a person or group who asks for the change (the later label is "actor", from *Clean Architecture*; the 2014 post speaks of people and business functions), not a method count. Parnas (1972) hide decisions likely to change; Dijkstra, separation of concerns. Bug fixes and refactorings do not count as reasons.

Canonical example: `Employee` with `calculatePay()` (CFO), `reportHours()` (COO), `save()` (CTO): three stakeholders edit one file, and a change for one silently breaks another.

| Misreading | Correction |
|---|---|
| "A class should do one thing" | a module answers to one actor; it may do many things for that actor |
| One method per class | over-fragmentation, pass-through helpers |
| Split by technical layer only | layers are actors only if different people ask for changes there |
| Split because the file is long | length is not a reason to change; cohesion is |
| Split before a second actor exists | speculative; wait for the second axis (`kiss-yagni-aha`) |

Procedure: (1) list actors who request changes (finance, ops, security, product, compliance, DBA, vendor APIs); (2) tag each public method or field with its actor, clusters are responsibilities; (3) check git history: different commits for different tickets confirm axes, always-together things belong together; (4) choose a cut: shared data structure plus one class per actor, or a facade over per-actor classes; (5) move behavior, keep tests green, delete old entry points; (6) the actors' modules must not import each other, shared data flows by value. **Hazard:** shared helper code between actors (`regular_hours()` used by pay and reports): duplicate per actor or give an explicit owner and contract (`ssot-and-dry` coincidence test). Mixed concerns (SQL in a view, HTML in calculation): move I/O to the edge (pure core, thin shell above).

**Package scale, Common Closure Principle:** classes that change together for the same reasons belong in one package, so a typical change touches one package. Background knowledge, not read from a primary source (the Fowler bliki URL is a 404). This skill owns CCP; `package-by-feature-component` points here.

Detection: merge conflicts in one file from unrelated teams; commit messages for one file naming several features; imports of both persistence/HTTP and pricing in one module; `Manager`/`Handler`/`Util`/`Service` classes doing everything; many unrelated fakes to instantiate one object; method clusters sharing disjoint fields; a change for one stakeholder regressing another. Anti-patterns: god class serving several actors (split by actor); shotgun-split into 15 one-method classes (merge back); facade that re-couples (keep pure delegation).

## Block OCP: add behavior by adding code

A **seam**: stable policy talks to a small abstraction, variants live behind it, arrows point from variants toward the core. Two readings: **Meyer (1988)** open = extendable, closed = stable and usable (Martin calls the wording dated); **Martin (2014)** extend behavior without modifying: new feature, new code, no recompile or redeploy of old modules (IDEs accept plugins unmodified). A later "polymorphic OCP" comes from a secondary source, not Martin's page. "Closed" means closed against a **specific, expected axis of change** (inference: nothing is closed against all change). Plugin depends on core; core does not know plugins exist: [OCP and plugin boundaries](references/ocp-and-plugin-boundaries.md).

**Strategy** is the workhorse: Context (holds a reference, talks only through the interface), Strategy interface, Concrete Strategies, Client (chooses, may swap at run time). The context never changes when a strategy is added. **Selection happens outside the context**, at a composition point, by configuration or registry; a `switch` inside the context only relocates the modification. Mechanics and relations to State, Template Method, Decorator, Command: [Strategy mechanics](references/strategy-pattern-mechanics.md).

| Signal | Action |
|---|---|
| Third variant arrives, each editing one `if/switch` | extract Strategy now |
| Same `switch(type)` in several files | polymorphism/strategy per type |
| Variants differ in data only (rates, labels) | table or config, not classes |
| Variant is one line and functions are first-class | pass a function |
| One implementation, no I/O, none planned | no seam (`kiss-yagni-aha`) |
| Variants chosen at run time by user/config | Strategy, selection in one factory/registry |
| Fixed sequence, varying steps | Template Method or strategy-per-step; prefer composition |
| Variants have transitions between them | State, not Strategy |

Refactoring recipe: (1) pin behavior with characterization tests (`tdd`); (2) name the axis and the interface by role (`ShippingRate`, not `FedexShipping`); (3) smallest signature, data as parameters so strategies stay stateless; (4) move each branch behind the interface, tests green; (5) give the context a field or parameter of that type, delete the conditional; (6) move selection to a registry or factory built at the composition root; (7) add the new variant as new code only and confirm no existing file changed. Review checklist: [recipes](references/ocp-refactoring-recipes.md).

Seams that fail: leaky interface (a new variant adds a method to every implementer: wrong axis); `isinstance` after the seam (Liskov issue); strategy needing the context's internals (pass arguments instead); registry edited in a core file; speculative seam (extra classes, clients must choose). Detection: shotgun surgery; parallel `switch` on an enum in 3+ places; one function edited for every new customer/provider/format; mode parameters; core importing concrete provider SDKs.

## Block DIP: injection, Composition Root, Service Locator

**Business code declares what it needs (an abstraction it owns) and receives it; exactly one place near the entry point builds and connects concretes.** Naive: `MovieLister` constructs `ColonDelimitedMovieFinder("movies1.txt")`; fix: depend on a `MovieFinder` interface, something else supplies it. Fowler named the technique Dependency Injection ("Inversion of Control" is too generic); the two families are injection (provided) and service locator (asked). The bigger principle is separating configuration from use.

| Form | Choose when | Watch out |
|---|---|---|
| **Constructor** (default) | always first; valid from birth | many params (an SRP smell), positional primitives, inheritance chains |
| **Setter** | optional deps, many params | half-configured objects; name init-only setters clearly |
| **Interface** | rarely, framework-driven | invasive marker interfaces |

**Composition Root** (Seemann): a preferably unique place where modules are composed, as close to the entry point as possible. (1) Only applications have one; libraries expose DI-friendly constructors. (2) Pure DI or a container, the container referenced only from the root, Register-Resolve-Release entirely there. (3) One root per process (composing "no later than the first request" is inference). (4) Application classes never see the container. (5) Modules do not self-register with a container; configure or discover them from the root. Configuration: programmatic API first, files an optional layer (files suit many environments, code suits conditional assembly); keep which-implementation choices apart from the code that uses services. Layout and per-framework entry points: [composition root](references/composition-root.md), forms: [DI forms](references/di-forms-and-tradeoffs.md).

```python
# main.py -- the only file that knows concrete types
def build_app(cfg):
    db = PostgresRepo(cfg.dsn)
    billing = BillingService(repo=db, notifier=SmtpMailer(cfg.smtp))  # constructor injection
    return Api(billing)
```

**Service Locator** hides dependencies: the constructor says nothing, missing registrations fail at run time, a new call can break production without a compile error. Fowler: roughly equivalent to injection for application classes, injection better for reusable components; Seemann: an anti-pattern, acceptable only inside the Composition Root; string-keyed locators are worst. Rule for agents: reject `Locator.get(...)`, `container.resolve(...)`, `ServiceProvider` parameters and static singletons in business code; allowed in the root, framework-owned factories at true entry points, and a temporary ambient context in legacy. Full comparison: [service locator](references/service-locator-anti-pattern.md).

**Who owns the abstraction:** policy owns the interface (`PaymentGateway` in the domain, implemented in infrastructure); an interface next to its implementation mirroring its API inverts nothing. Do not invert stable pure things.

| Signal | Verdict |
|---|---|
| `new SomeAdapter()` in domain/service code | move to root; inject |
| container type imported outside the root | leak; confine it |
| constructor with 7+ params | mixed responsibilities, not a DI problem |
| interface per class, one implementation, no seam | ceremony |
| domain package imports ORM/HTTP SDK | arrow the wrong way |
| tests need a global reset between cases | hidden static state |
| dependency registered in two places | SSOT breach |

## Quick Decision Checklist

1. Do these two blocks answer to the same rule and actor, or only look alike? Alike only, or in different contexts: keep separate (`ssot-and-dry`).
2. Fewer than three real callers, or callers passing mode flags? Duplicate cleanly or re-inline (`kiss-yagni-aha`).
3. Does this interface separate policy from a varying I/O dependency or test seam with two or more implementations? A 1-to-1 wrapper around pure code: delete it.
4. Does any implementation make callers branch on type or throw "not supported"? Fix the contract (Liskov).
5. Can logic move into a pure function with a thin I/O caller?
6. Who asks for changes to this module, and do git history and tickets show different reasons? Is the split justified by a second actor today?
7. Real recurring axis of variation (2-3 instances)? Function parameter enough? A new variant arrives without editing existing files, and selection sits outside the context?
8. Does the class receive collaborators through its constructor, with one Composition Root and the container referenced only there? Can the graph be built in a test without a container?

## Deep references

- [Martin SOLID primary-source notes](references/martin-solid-primary-source-notes.md): read to cite SRP, OCP, LSP, ISP or DIP accurately.
- [Interface Considered Harmful: careful reading](references/interface-considered-harmful-reading.md): read before citing the article against `IFoo` boilerplate.
- [Harvard Kempner design principles notes](references/harvard-kempner-design-principles-notes.md): read for pure-core, thin-adapter and layering guidance.
- [SRP: actors and reasons to change](references/srp-actors-and-reasons-to-change.md): read for the Employee walkthrough and lineage.
- [Cohesion and the Common Closure Principle](references/cohesion-and-common-closure.md): read when deciding package or module boundaries.
- [SRP refactoring recipes](references/srp-refactoring-recipes.md): read when splitting a god class step by step.
- [OCP and plugin boundaries](references/ocp-and-plugin-boundaries.md): read when judging if a seam is warranted.
- [Strategy pattern mechanics](references/strategy-pattern-mechanics.md): read when implementing a Strategy or choosing among Strategy, State, Template Method, Decorator.
- [OCP refactoring recipes](references/ocp-refactoring-recipes.md): read when refactoring a live `switch` or reviewing a diff for OCP.
- [DI forms and trade-offs](references/di-forms-and-tradeoffs.md): read when choosing constructor vs setter vs interface injection.
- [Composition root](references/composition-root.md): read when placing wiring code or using a container.
- [Service locator anti-pattern](references/service-locator-anti-pattern.md): read when reviewing locator use or migrating lookups to injection.
- [Trigger evals](references/trigger-evals.md): read when tuning the description.
- [Sources](references/sources.md): read for retrieved statuses, reading limits, claims not adopted.
