---
name: kiss-yagni-aha
description: "Decide whether to build, defer, or abstract now at both code and architecture scale: KISS construct ordering, small-scale YAGNI for speculative parameters and hooks, duplication triage (Rule of Three as default, AHA differences-become-arguments), Wrong Abstraction recovery by inlining, and Evolutionary Architecture YAGNI (Fowler's 4 costs of presumptive features, Enabling Practices, Design Stamina Hypothesis, Sacrificial Architecture). Not for the SOLID/DRY/SSOT overview (use solid-principles), single-source-of-truth mechanics (use ssot-and-dry), or dependency vetting (use dependency-supply-chain). Use when extracting a helper or base class, adding a flag or extension point for later, recovering from a tangled abstraction, deciding to duplicate vs unify, or weighing upfront future-proofing against evolutionary refactoring."
---

# KISS, YAGNI & AHA (Code-Level Procedure & Evolutionary Architecture Mode)

One idea: every line of shared or speculative code is a bet that future requirements will match your guess; **make that bet only on real evidence** (live callers, observed differences), keep code malleable via tests and refactoring, and undo wrong abstractions cheaply by inlining. Sources and fetch status: [references/sources.md](references/sources.md).

Boundaries: the one-page overview of DRY/SSOT, SOLID, and Rule of Three lives in `solid-principles`; DRY-as-single-source-of-truth mechanics belong to `ssot-and-dry`; dependency vetting lives in `dependency-supply-chain`.

## Modes / Use cases

| Mode / Situation | Go to | Read when |
|---|---|---|
| **Code-Level KISS / YAGNI / AHA (default)** — per-edit construct ordering, duplication triage, flag-parameter smells, inline-and-reduce recovery | Core procedure below | About to extract a helper, add a speculative flag/parameter, recover a wrong abstraction, or decide duplicate vs unify |
| **YAGNI & Evolutionary Architecture** — Fowler's 4 YAGNI costs, Enabling Practices, Design Payoff Line, Sacrificial Architecture, 10x/100x rule | [references/mode-yagni-evolutionary-architecture.md](references/mode-yagni-evolutionary-architecture.md) | Justifying deferral of presumptive architectural capabilities, defending test/refactor investment above the Design Payoff Line, or planning a sacrificial v1 |

## Mode synthesis (architecture-scale YAGNI)

- **YAGNI & Evolutionary Architecture:** Counts all four costs of presumptive features (Build, Delay, Carry, Repair), stresses that tests/CI/refactoring *enable* YAGNI rather than violating it, and distinguishes sustained Design Stamina (above the payoff line) from clean-bounded Sacrificial Architecture (~10x now, rewrite before ~100x); see [references/mode-yagni-evolutionary-architecture.md](references/mode-yagni-evolutionary-architecture.md).

## 1. The three questions before writing anything "for later"

Ask in order; stop at the first "no / not yet":

| # | Question | If the answer is... |
|---|---|---|
| 1 | Is a caller using this capability **today** (merged code, ticket in this iteration)? | No -> do not write it ([small-scale YAGNI](references/small-scale-yagni-procedure.md)) |
| 2 | Would adding it **later** cost much more than now (imagine the refactoring concretely)? | No -> wait; once delay and carry costs are counted, "cheaper now" is usually false |
| 3 | Does the speculative version add **complexity** to today's code (extra parameter, indirection, config, generic)? | No -> cheap zero-complexity prep (lookup table, named constant) is fine |

YAGNI targets **capabilities**, never malleability: tests, refactoring, small functions, clean names, and CI make "later" cheap — never use YAGNI to skip them.

## 2. KISS as a concrete ordering

Pick the first construct that works; move down only with a stated reason:

1. Inline expression / local variable.
2. Plain function with explicit parameters returning a value.
3. Plain data (record / dataclass / object literal) + functions over it.
4. Composition of two or three small functions.
5. A class with state, only if state genuinely must live with behavior.
6. A pattern (strategy, factory, visitor, plugin registry) — only after two real variants exist.
7. Inheritance / metaprogramming / framework hooks — last resort; justify in the PR.

Rejection list: a factory with one product, a strategy with one strategy, an `AbstractFooBase` with one subclass, a config option nobody sets, a generic `<T>` instantiated at one type, an event bus with one subscriber.

## 3. Duplication triage (decide per pair of similar blocks)

| Observation | Verdict | Action |
|---|---|---|
| Two copies, same actor, same reason to change | Tolerate | Copy, add a `// see also` pointer if in different files; do not abstract yet |
| Three copies, same reason to change, differences are **values** | Extract | Differences become arguments ([AHA reference](references/aha-differences-become-arguments.md)) |
| Three copies, differences are **behaviors/branches** | Wait or extract stable core only | Extract only the identical middle; keep varying parts at the call site or pass a function |
| Copies look alike but belong to different actors/contexts | Coincidence | Keep separate (`ssot-and-dry` knowledge-vs-syntax test) |
| Same copy-paste bug fixed in 3+ places | Real pain | Extract now — pain is evidence |
| Existing abstraction needs a new boolean/enum flag for one caller | Wrong abstraction signal | Stop; go to Section 5 |

Rule of Three is a **default waiting period, not a law**: extract at two when variation is fully known (e.g., a protocol spec); wait at five if you still cannot predict how callers diverge.

## 4. Detection heuristics (wrong / premature abstraction smells)

- **Flag parameters:** `fn(x, { skipValidation, isAdmin, legacy })` where callers pass different constants.
- **Single-caller parameters** or parameters always passed together.
- **Conditional ladders keyed on caller identity** (`if (caller === 'invoice') ...`).
- **Speculative generality:** hooks, abstract methods, config keys, or type parameters with no second user.
- **Dead branches** no caller can reach, or **name drift** (`processData`, `handleItem`, `Manager`, `Util`).
- **Fear:** engineers avoid touching the helper, or tests must cover every flag combination.

Three or more smells on one helper -> recover (Section 5); one smell -> watch and do not extend further.

## 5. Recovery recipe: the fastest way forward is back

When a shared abstraction no longer fits a new requirement, do **not** add a flag:

1. **Inline** the abstraction into every caller (mechanical, tests stay green).
2. In each caller, **delete dead branches** and unused parameters revealed by the arguments it passed.
3. Let each caller settle; callers usually differ substantially.
4. **Re-extract** only a genuinely common, clean subset — smaller, better named, with cleaner seams.
5. Ignore sunk cost; convolution is evidence of a wrong abstraction, not importance. Full recipe: [references/wrong-abstraction-recovery.md](references/wrong-abstraction-recovery.md).

## 6. AHA in one table

| Mode | Behavior | Failure if overdone |
|---|---|---|
| Dogmatic DRY | Extract at first repetition | Wrong abstraction, flag soup |
| Dogmatic WET | Never extract after the third | Same bug fixed in eight places |
| **AHA** | **Optimize for ease of change; extract once differences are understood** | None systematic; needs judgment |

## 7. Exceptions and limits

- **Deliberate boundary:** The second-caller rule does not forbid a named architectural seam (e.g., storage repository or external-service wrapper); name the boundary and reason in one line.
- **Reuse before writing:** Check existing repo helpers, platform built-ins, or installed dependencies first (`dependency-supply-chain`; see [reuse ladder](references/reuse-ladder-and-codebase-map.md) and [native catalogue](references/native-over-dependency-catalogue.md)).

## Quick Decision Checklist

- [ ] Is there a real caller for this capability today? If not, delete or defer it.
- [ ] Is the simplest construct (Section 2) enough?
- [ ] Are real copies counted by reason to change, extracting only when differences are understood?
- [ ] Are callers passing mode flags? Inline and reduce instead of adding another flag.
- [ ] Did the same fix land in 3+ places recently? Pain justifies extraction now.
- [ ] Is the extra layer a named deliberate boundary, or speculative future-proofing?
- [ ] Are tests, CI, and refactoring protected as YAGNI's enabling practices (never cut in YAGNI's name)?

## Deep references

- [Mode: YAGNI & Evolutionary Architecture](references/mode-yagni-evolutionary-architecture.md) — read when weighing Fowler's 4 YAGNI costs, defending Enabling Practices above the Design Payoff Line, or planning a Sacrificial Architecture.
- [Small-scale YAGNI procedure](references/small-scale-yagni-procedure.md) — read when about to add a parameter, field, hook, or generic "just in case".
- [Wrong abstraction recovery](references/wrong-abstraction-recovery.md) — read when a shared helper has grown flags/conditionals and needs inline-and-reduce recovery.
- [AHA: differences become arguments](references/aha-differences-become-arguments.md) — read when deciding whether and how to extract from copies.
- [Shortcut debt ledger, pushback levels and never-cut list](references/shortcut-debt-ledger-and-levels.md) — read when marking a deliberate shortcut or checking what must never be cut.
- [Reuse ladder and codebase map](references/reuse-ladder-and-codebase-map.md) — read before writing something the repo, platform, or an installed dependency may already provide.
- [Benchmark method and command map](references/benchmark-method-and-command-map.md) — read when evaluating "saves X% code" claims or write-less rule changes.
- [Native over dependency catalogue](references/native-over-dependency-catalogue.md) — read before adding a package for deep copy, groupBy, modals, formatting, CSV, debounce, or email checks.
- [Trigger evals](references/trigger-evals.md) — read when tuning this skill's description.
- [Sources](references/sources.md) — read for fetch status per URL.
- [references/design-stamina-and-sacrificial-architecture.md](references/design-stamina-and-sacrificial-architecture.md) — read when you need Design Stamina Hypothesis and Sacrificial Architecture.
- [references/evolutionary-design-enabling-practices.md](references/evolutionary-design-enabling-practices.md) — read when you need Evolutionary Design: Enabling Practices, Reversibility and the Will to Design.
- [references/yagni-costs-and-boundaries.md](references/yagni-costs-and-boundaries.md) — read when you need YAGNI: Four Costs, Presumptive Features and Boundaries.
