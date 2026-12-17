# Clean Code & Everyday Implementation Readability

Read when shaping function boundaries, naming domain concepts, tidying everyday control flow, or keeping unit tests readable alongside `architect` and `principle-minimize-reader-load`. Excludes comment policy (`no-comments`) and structural smell catalogs (`poteto-mode` `references/smell-to-refactoring-catalog.md`).

## Contents
- Intention-revealing naming
- Cohesive functions & control flow
- Boundary errors & CQS
- Readable test hygiene

## Intention-revealing naming

- **Name by domain intent, not mechanics:** pick nouns and verbs readers understand in the problem domain; eliminate filler suffixes (`data`, `info`, `manager`, `helper`, `processor`, `handler`) when a specific concept exists.
- **Avoid disinformation & encoding:** never name a `dict` or `Set` as `userList`, nor add Hungarian/type prefixes to typed variables.
- **One verb per concept:** use one consistent vocabulary across a codebase (`fetch`/`get`/`load` should mean distinct operations if all three appear).
- **Replace magic literals:** promote unexplained thresholds, bitmasks, timeouts, or status codes to named constants whose name explains their role (`principle-explain-the-number`).

## Cohesive functions & control flow

- **Single level of abstraction:** keep orchestration at the caller level and parsing/formatting details inside focused helpers instead of interleaving raw string slicing with high-level business steps.
- **Shallow nesting via guard clauses:** return or raise early on invalid preconditions at the top of the function so the primary happy path stays unindented.
- **No tiny-wrapper fragmentation:** keep each function focused on one coherent responsibility, **not** sliced arbitrarily to 4-line fragments; creating pass-through wrappers with a single caller increases hop count and violates `principle-minimize-reader-load`.

## Boundary errors & CQS

- **Command-Query Separation (CQS):** functions that answer a question (queries) must not mutate observable state; state-changing commands return status or void clearly.
- **Parse once, fail explicitly:** validate untrusted inputs at system boundaries (`principle-boundary-discipline`) and raise domain-meaningful errors rather than catching and returning silent `None`/`null` sentinels that force every caller to re-check.
- **Try/catch framing:** isolate error-handling blocks cleanly around external I/O so business logic reads linearly without interleaved `try` scaffolding.

## Readable test hygiene

- Tests document behavior cleanly (`principle-test-behavior-not-implementation`): follow one Arrange–Act–Assert rhythm, keep assertion helpers expressive, avoid shared mutable state between cases, and test boundary/edge cases explicitly (`tdd`).
