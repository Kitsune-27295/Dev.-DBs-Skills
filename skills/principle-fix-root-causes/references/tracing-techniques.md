# Tracing techniques

## Backward trace

1. State the symptom exactly (operation, value, location).
2. Find the line that performs the failing operation.
3. Find its caller and the value passed. Repeat until the value is created or first becomes wrong.
4. Fix there.

Example of the shape: a repository appears inside the source folder. The command ran with an empty working directory, which resolves to the current one. The empty string came from a test that read a temporary path before setup had filled it. The fault is the early read, not the command.

## Instrumentation

- Log before the dangerous operation, not after it fails.
- Include the arguments, working directory, relevant environment and a stack trace.
- In test runs, write to standard error, since the application logger may be silenced.
- Report whether a secret is set or unset; do not print its value.
- Remove temporary logging before you finish.

## Several components

For each boundary (for example client, API, service, database, or pipeline stage to script), record what goes in, what comes out and whether configuration arrived. One run then shows the failing boundary, and only that component needs the deeper look.

## Finding which test leaves state behind

Confirm the unwanted file or state is absent. Run test files one at a time with the project's test command and check after each; stop at the first one that creates it. Halving the file list is faster for large suites. Clean only what the tests created.

## Guards after the source fix

Fix the source first. Add a further check only where bad input can still legitimately arrive (a public boundary) or where the operation is destructive or irreversible (for example refusing to act outside a temporary folder during tests). Repeating the same validation in every layer hides where the contract is and adds code that no test can reach.

## A control does nothing although each call works

For every action the handler runs over shared state (store, context, cache), list what it sets and what it resets. Then trace the calls and effects in order and look for a later one undoing an earlier one. Compare the final state with what the control's label promises.
