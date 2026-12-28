# Tracing techniques

## Backward trace

1. State the symptom exactly (operation, value, location).
2. Find the line that performs the failing operation.
3. Find its caller and the value passed. Repeat until the value is created or first becomes wrong.
4. Fix there.

Example of the shape: a repository appears inside the source folder. The command ran with an empty working directory, which resolves to the current one. The empty string came from a test that read a temporary path before setup had filled it. The fault is the early read, not the command.

## Instrumentation

- Log before the dangerous operation, not after it fails.
- Include the arguments, working directory, relevant environment, a stack trace and a timestamp, so that order across components and runs can be read.
- Compare the captured traces for a shared pattern: the same caller, test or parameter.
- In test runs, write to standard error, since the application logger may be silenced.
- Report whether a secret is set or unset; do not print its value.
- Remove temporary logging before you finish.

## Several components

For each boundary (for example client, API, service, database, or pipeline stage to script), record what goes in, what comes out and whether configuration arrived. One run then shows the failing boundary, and only that component needs the deeper look.

## Finding which test leaves state behind

Run `bash scripts/find-polluter.sh <path-that-should-not-exist> '<test file glob>'` from the project root (set `TEST_CMD` when the runner is not `npm test`). It refuses to start when the state already exists, prints the matched files and their count before running any, runs them one at a time and stops at the first that creates it.

- Check the matched list: a `**/` glob handed to `find` can silently skip files directly under the base directory.
- A failing test does not stop the search; only the unwanted state is checked.
- Report the polluting test, what it created (the listing) and the command that reruns it alone, or say that no polluter was found.

Halving the file list by hand is faster for large suites. Clean only what the tests created.

## Guards after the source fix

Fix the source first. Add a further check only where bad input can still legitimately arrive (a public boundary) or where the operation is destructive or irreversible (for example refusing to act outside a temporary folder during tests). Repeating the same validation in every layer hides where the contract is and adds code that no test can reach.

Before placing one, map every checkpoint the bad value passes through, including paths that skip the entry point (other callers, test doubles, other platforms). Test each guard you keep by bypassing the outer one and showing that the inner one still catches the value.

At a guarded or destructive operation, keep one lasting log of its arguments, working directory and stack trace, without secret values, so that a recurrence shows its caller at once.

## A control does nothing although each call works

For every action the handler runs over shared state (store, context, cache), list what it sets and what it resets. Then trace the calls and effects in order and look for a later one undoing an earlier one. Compare the final state with what the control's label promises.
