# Test quality

## Name the break

Each test should catch a specific bug: a wrong branch, a missing side effect, a wrong argument, a boundary case, a broken contract.

Before writing it, ask whether the change that would fail it is a bug or a decision. Only bugs should fail it.

- A regression test covers only its bug: no unrelated coverage and no fixture churn.
- Expected values are literals or hand-checked fixtures. Table cases with literal expected values work well.
- Avoid change detectors, which fail only on a deliberate decision. Instead of asserting that a retry constant equals 5, assert that a failing call is attempted the allowed number of times and no more.
- Assert the error type or code that callers branch on, not message wording.
- Do not assert that a source file, script or config contains a line. Run it and check outputs, effects or exit code. Instructions for agents are tested by how an agent behaves with them (`skill-creation-workflow`). Prose written for people gets no test.
- Do not write a test asserting that a removed symbol stays removed.
- Tests ship with the implementation, only those the behavior needs; a test written to satisfy process is not written.
- Test your own boundary (the query you send, the payload you produce), not the framework's mechanics. If an external behavior surprised you, one narrow test that records the assumption is worth keeping.
- Constructors, getters and plain forwarding need a test only when they validate, default, derive, enforce or cause an effect. The same holds for constants, and normalizing input earns a test too.

## Use the real thing

- Never assert on the mock itself: it passes when the mock is present and says nothing about the component.
- Before replacing a method, learn its side effects. Keep the ones the test relies on and mock below them, at the slow or external edge. When unsure, run once against the real implementation.
- Mock data mirrors the whole real structure, not only the fields this test reads.
- When arguments, call counts or order are part of the contract, assert them. Give success, error and malformed cases their own fixtures.
- Before adding a method to a production class, check that the class owns that resource's lifecycle. A method only tests call, or one on a class that does not own the resource, goes in test utilities.
- When mock setup is longer than the test, or breaks as the mock changes, use an integration test with real components.

## Warning signs

A test with one of these is rewritten:

- Setup and assertion share the same object, so equality is guaranteed.
- It exists for coverage and checks no side effect or outcome.
- It can fail only through a crash or a missing selector.
- The assertion is loose, or reads data the test built itself, so broken behavior still passes.

## Hard to test

| Problem | Try |
|---|---|
| Unsure how to test | Write the call you wish existed and its assertion first |
| Setup is huge | Extract helpers; if still large, simplify the interface |
| Everything must be mocked | Pass dependencies in at the input/output boundary |
| Flaky result | Control time, randomness and order; wait on conditions, not delays |

## Mutation check

Before finishing, change the production code in your head, or for real and then restore: wrong constant, wrong branch, missing write, empty or default return, missing handling of zero, empty, null, unauthorized or malformed input. At least one test should fail for each realistic one. A change that nothing catches marks an unprotected behavior or a test that cannot fail.

## One contract, several implementations

When a boundary has more than one implementation, including an in-memory fake, run one shared set of contract tests against each. Prevents: a fake that drifts, so tests pass against behavior the real implementation does not have.

## A test that cannot lie to you

- Run fixture tests with a throwaway `HOME` (and `USERPROFILE` on Windows), `XDG_CONFIG_HOME` pointed inside it, and with `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE` and `GIT_CONFIG_*` unset: a git hook exports them, and a fixture repository would then act on the real one.
- To show something did not happen in asynchronous code, send a later event through the same ordered channel, wait for it, then assert. A sleep proves nothing.
- A scripted mutation first asserts that the text changed; a target that is absent passes falsely.
- Derive a mock from the interface it stands for, not from how the calling code happens to use it.
- To test the "tool is missing" path, simulate its absence.
