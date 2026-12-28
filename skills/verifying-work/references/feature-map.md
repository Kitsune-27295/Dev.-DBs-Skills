# Feature map for a driver

An index plus one file per user-facing feature, starting with the three to five most used. The index holds baseline preconditions and driving conventions.

## Feature file

It opens with a title and one paragraph describing the behavior the user sees, then four sections:

1. **Sub-features:** short ids, one behavior each.
2. **How to get to it:** every entry point the user has.
3. **Driving it:** preconditions, then each user action with its exact command and observable result.
4. **Gotchas:** traps that waste or invalidate a run.

Keep implementation details out: only user paths, stable handles, required state, commands and proof.

## Driving conventions

- Start every recipe from the baseline state unless its preconditions say otherwise.
- Treat recipe commands as literal; keep quoted names and flags unchanged.
- Restore seeded data after a recipe mutates it, without removing proof artifacts.

## Proof

- UI proof includes an accessibility snapshot and a screenshot in which the app's identity is visible.
- Record the feature id and entry point with every artifact.
- A second view of stored data confirms a change; a success message alone does not.
- A proof that drives one entry point is incomplete when the map lists others. An unreachable path is reported with the command tried and the missing precondition, never passed off through another entry point.
- When seed data lacks a precondition, the journey reports failure and the reason goes in that feature's Gotchas. A journey is not weakened to make it pass.
