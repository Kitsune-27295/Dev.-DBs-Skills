# Click-path audit (behavior of each touchpoint)

Use this when each function seems to work but the screen ends in the wrong state: a button does nothing, a toggle snaps back, a loading flag sticks. It is a read-only trace of every user touchpoint in a bounded area. Report findings; do not apply fixes (same rule as the rest of this skill).

Provenance: the pack's own wording of ideas from the ECC `click-path-audit` skill (MIT mirror, see `fundamentals-sources.md`); no upstream text was copied.

## Contents
1. What it catches that other audits do not
2. Step 1: map what each state action touches
3. Step 2: trace each touchpoint
4. Bug patterns
5. Scope and report

## 1. What it catches that other audits do not

Wiring checks ask "does the handler exist and run". This audit asks "does the final state match what the label promises". A handler can call two correct functions and still fail because the second one resets what the first set.

## 2. Step 1: map what each state action touches

Before any touchpoint, list for each store or context in scope, per action: the fields it sets, and the fields it resets or clears as a side effect. Mark the dangerous ones: actions that clear state they do not own. This map is the reference for every trace; without it the cancel-out bugs are invisible.

## 3. Step 2: trace each touchpoint

For each button, toggle, form submit or change handler in scope:

1. Name the touchpoint (label, component, line).
2. List the calls the handler makes, in order.
3. For each call: state read, state written, shared side effects, anything reset.
4. Check whether a later call or an effect undoes an earlier one.
5. Write what the user expects from the label, then the state the code actually produces.
6. For async calls, decide which resolves last and whether the result depends on that order.

Verdict per touchpoint: correct, or bug with the exact trace.

## 4. Bug patterns

| Pattern | Signal |
|---|---|
| Sequential undo | Call B clears what call A just set |
| Async race | Two requests write the same flag; the last to resolve wins |
| Stale closure | Two updates in one handler both read the old value |
| Missing transition | "Save" only validates, "Delete" only sets a flag, the endpoint is gone |
| Dead path | A condition that is always false at that point guards the real action |
| Effect interference | An effect watches the flag the handler just set and resets it |

Business rules that decide the outcome must live in the backend and arrive as a verdict; if a handler re-derives a rule in the client, report it as a finding of its own.

## 5. Scope and report

- Full audit after a large refactor, one page after a new page or a broken-button report, store-focused after a store change (audit every consumer of the changed actions). The trace is expensive: bound it, and split by page when delegating (fresh context for each reviewer, with the state-action map as shared input).
- Report per bug: id, severity, touchpoint, pattern, the ordered trace with the conflicting call marked, expected versus actual, and a specific fix. Keep only findings a run or a traced line proves; say "no verified findings" when none survive.
