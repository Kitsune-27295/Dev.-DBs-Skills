# Deep modules vocabulary and the architecture review

Ideas from `mattpocock/skills` `codebase-design` and `improve-codebase-architecture` (MIT License, Copyright (c) 2026 Matt Pocock), restated in this pack's own words. Read the vocabulary when sketching or comparing shapes; read the review when the user asks where the codebase should be deepened.

## Contents
- Vocabulary
- Principles
- Deepening by dependency category
- Tests after deepening
- Design it twice
- Architecture review (find deepening candidates)

## Vocabulary

Use these terms exactly, and not component, service, unit, boundary, layer or wrapper when you mean a module.

- **Module:** anything with an interface and an implementation (function, class, package, slice).
- **Interface:** everything a caller must know: types, invariants, ordering, error modes, config, performance; not only the signature.
- **Implementation:** the code inside. **Adapter:** a concrete thing that satisfies an interface at a seam, named by role.
- **Depth:** leverage at the interface. Deep means much behavior behind a small interface; shallow means the interface is nearly as complex as what it hides.
- **Seam:** where behavior can change without editing in place; where an interface sits. **Leverage** is what callers gain; **locality** is what maintainers gain (change, bugs and verification concentrate in one place).

## Principles

- Depth belongs to the interface, not to the line count. A deep module may have private internal seams used by its own tests.
- Deletion test: if deleting a module makes complexity vanish, it was a pass-through; if the complexity reappears across its callers, it earns its keep.
- The interface is the test surface; needing to test past it means the module has the wrong shape.
- One adapter is a hypothetical seam, two make a real one: add a port only when at least two adapters are justified (usually production and test).
- Accept dependencies instead of creating them, return results instead of mutating, keep the surface small; when designing, ask which methods or parameters could go.

## Deepening by dependency category

- **In-process:** merge and test directly.
- **Local and substitutable** (an in-memory database or filesystem): test with the stand-in; the seam stays internal.
- **Remote but owned:** a port at the seam, a network adapter in production and an in-memory adapter in tests.
- **Truly external** (a payment or messaging provider): an injected port with a fake adapter in tests.

## Tests after deepening

Replace, do not layer: once tests exist at the deepened interface, delete the old tests of the shallow parts. Assert observable outcomes, not internal state; a test that must change with the implementation is testing past the interface (`principle-test-behavior-not-implementation`).

## Design it twice

1. Show the user the problem space (constraints, dependency categories, a rough sketch) and continue without waiting.
2. Start three or more subagents in parallel, each with a fresh context window and a different constraint: the fewest entry points, maximum flexibility, the common caller first, ports and adapters across seams. Each returns the interface, a usage example, what it hides, its dependency strategy and its trade-offs. For a large or contested design, `arena` runs this.
3. Compare on depth, locality and seam placement, then recommend one shape or a hybrid.

## Architecture review (find deepening candidates)

This reports candidates; it does not design their interfaces yet.

1. **Explore:** take the direction the user names; otherwise start from `git log --oneline` hot spots and weight recently changed areas. Read the glossary and the area's ADRs first. Have a subagent with a fresh context walk the code and note friction: a concept that needs many small modules to understand, shallow modules, pure functions extracted only for testability while the bugs live in their callers, modules leaking across seams, code that is hard to test. Apply the deletion test to each suspect.
2. **Present:** one card per candidate with its files, the problem and the solution in one sentence each, the wins in glossary terms (locality, leverage; never "cleaner code"), a before/after diagram (`mermaid-diagram`), a strength label (strong, worth exploring, speculative), its dependency category, and any ADR it would reopen (only when the friction justifies it). End with a top recommendation and ask which candidate to explore. A self-contained HTML report written to the OS temp folder works well for this.
3. **Grill the chosen candidate** with `sharpen`: constraints, dependencies, the deepened module's shape, what sits behind the seam, which tests survive. Add new or sharpened terms to the glossary as they appear, and offer an ADR only when a rejected option's reason will matter to future reviewers (`principle-model-the-domain`).
