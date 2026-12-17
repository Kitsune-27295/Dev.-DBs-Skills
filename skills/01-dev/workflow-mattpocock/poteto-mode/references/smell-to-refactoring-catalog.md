# Code Smells to Targeted Refactorings

Read alongside `playbooks/refactoring.md` when diagnosing why code resists change, picking the safest minimal refactoring move, and knowing when to halt before an uncontrolled redesign. Diff-time smell review remains in `interrogate`; structural deepening and module boundaries live in `architect`.

## Contents
- Smell-to-treatment catalog
- Balancing cleanups against indirection
- Hard stop gate before redesign

## Smell-to-treatment catalog

Pin observable behavior with characterization tests **before** applying any treatment below (`playbooks/refactoring.md`):

| Family | Smell | Targeted treatment | Watch out for |
|---|---|---|---|
| **Bloaters** | Long Method / Function | Extract cohesive sub-steps by domain responsibility; decompose complex conditionals | Splitting into 3-line single-caller wrappers that scatter control flow |
| **Bloaters** | Large Class / God Module | Extract cohesive class or module; separate state from orchestration (`architect`) | Moving fields without separating ownership |
| **Bloaters** | Long Parameter List | Preserve whole object; introduce parameter object / typed options dict | Creating an unvalidated optional-field bag |
| **Bloaters** | Primitive Obsession | Replace raw primitives (`str`, `int`, money, IDs) with branded/value types (`principle-model-the-domain`) | Deferring validation past system boundaries |
| **Bloaters** | Data Clumps | Group co-occurring fields into one cohesive value object or parameter object | Leaving stale parallel tuples behind |
| **OO Abusers** | Repeated Switch / `if-elif` | Replace type switch with mapping table or polymorphic interface | Abstracting before 2–3 real variants exist (`principle-laziness-protocol`) |
| **OO Abusers** | Temporary Field / Refused Bequest | Extract class for optional state; replace inheritance with composition/delegation | Forcing base-class hierarchy onto unrelated types |
| **Change Preventers** | Divergent Change | Split module cleanly along independent axes of change (`Extract Class/Module`) | Sharing mutable globals between split halves |
| **Change Preventers** | Shotgun Surgery | Inline fragmented callers back together (`Inline Function/Class`, `Move Method`) | Increasing module surface area further |
| **Dispensables** | Dead Code / Speculative Generality | Verify zero static/dynamic callers, delete outright (`principle-subtract-before-you-add`) | Keeping compatibility shims (`principle-migrate-callers-then-delete-legacy-apis`) |
| **Dispensables** | Duplicate Code / Lazy Class | Consolidate shared invariant once; inline single-purpose wrappers (`principle-minimize-reader-load`) | Merging superficially similar code with different domains |
| **Couplers** | Feature Envy / Inappropriate Intimacy | Move behavior to the module holding the data it reads (`Move Method`), hide internals | Creating circular imports across layers |
| **Couplers** | Message Chains / Middle Man | Encapsulate chain with one domain method (`Hide Delegate`), or inline pass-throughs (`Remove Middle Man`) | Re-introducing shallow forwarders |

## Balancing cleanups against indirection

Never trade one smell for its opposite: removing a Long Method by spawning five single-caller helpers manufactures **Shotgun Surgery** and raises reader load (`principle-minimize-reader-load`). Prefer deep cohesive helpers over mechanical line-count slicing.

## Hard stop gate before redesign

Stop the incremental refactoring pass and escalate to `architect` (`references/deep-modules-and-architecture-review.md`) or `figure-it-out` if any trigger fires:
- More than 3 modules or external boundaries require coordinated signature rewrites.
- Cleanup exposes broken invariants, missing domain types, or cyclic dependencies.
- The requested change turns out to alter external behavior rather than structure (split the behavioral feature/bugfix from the refactor commit).
