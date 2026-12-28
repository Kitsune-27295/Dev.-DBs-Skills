---
name: test-driven-development
description: "Use before writing the code for a behavior change or bug fix. Covers the failing test first, tests that assert behavior, and the substitute check when a test is impractical. Not for finding an unknown cause."
---

# Test-Driven Development

One idea: a test proves something only after you have watched it fail for the intended reason.

> **Kind:** procedure, model-invoked. **Role:** implementer; it shows failing and passing output as evidence.

If you do not yet know why something is broken, find the cause first (`principle-fix-root-causes`), then return here to pin it.

## 1. State the behavior and pick the check

Write the intended behavior as a concrete input and the expected result, taken from the requirement rather than from the current code. Then pick the narrowest check the project already uses for that code path. For a bug, also write the current behavior, the affected path and the smallest reproduction.

Write the test first when a cheap path exists. A test is impractical when it needs broad harness setup, brittle mocks, slow end-to-end infrastructure, production-only state or large unrelated fixtures, or when the reproduction is still vague. Throwaway prototypes, generated code and plain configuration usually fall here too. Then use the closest executable check (targeted script, command with expected output, browser run, log assertion, focused integration check) and say why there is no test. No new test is better than one that mostly tests mocks, implementation details, timing or global state, or one you would delete as soon as it proved the fix.

Skipping test-first for a prototype, generated code or configuration is the user's call: ask, or, when nobody can answer, name the exception as your own decision in the report. If you still cannot work out how to test a behavior that matters, ask the user. When the excuse for skipping is pressure (too simple, later, already tried by hand), read [references/skipping-excuses.md](references/skipping-excuses.md) before deciding.

Done when: the behavior, the check, and (if it is not a test) the reason are written down.

## 2. Red: watch it fail

Write one small test for one behavior, with a name that says what should happen; an "and" in the name means two behaviors, so split it. Drive the public interface with real code. Before writing the body, name the production change that would make it fail. Run it.

It must fail because the behavior is missing or wrong. A setup error, typo or import failure is not red: fix it and run again. If it passes, it tests something that already works or nothing at all, so fix the test. A failure you cannot explain does not count as red.

For a flaky bug, make the test deterministic where you can and write down which signal it locks down.

Run a substitute check before the change too, so you have the "before" output.

Done when: you have the failing output and it shows the missing behavior.

## 3. Green: make the smallest change

Write the least code that satisfies the test while keeping nearby contracts. No extra options, features or unrelated cleanup. If the test still fails, fix the code; change the test only when the requirement shows the expectation was wrong, and say so.

Test output stays clean: a new error, warning or stray log line is a failure to fix. A test elsewhere that your change broke is fixed now, before the next step.

Done when: the new test passes with clean output and no assertion was weakened to get there.

## 4. Refactor on green

Remove duplication, extract helpers and improve names with the tests still passing and no new behavior. Skip this step when there is nothing to improve.

For a pure refactor there is no new behavior to fail: confirm existing tests cover what you touch, add characterization tests where they do not, and prove those by breaking the code once on purpose.

Then take the next behavior and repeat from step 1 with its own failing test.

Done when: tests pass after the last edit.

## 5. Run the wider suite and report

Run the project's test command, not only your file: the scope of a task limits the change, not the verification. List any failure by name, including one you did not cause. Report the failing-before and passing-after output, each with the command that produced it and why the failure was the expected one, and, when there was no red, say why and what stood in. Where the project's rules allow commits, placing the failing test before the fix in history lets a reviewer replay the proof.

Before calling the work done, check coverage of what you added: each new function or method has a test where one is practical, and edge cases and error paths are covered.

Done when: the suite result and both outputs are in the report, and untested functions or paths are named.

## Code that already exists

When production code was written before its test, do not delete it on your own, especially code that belongs to the user. Write the test from the requirement alone, without consulting or adapting the code you wrote first, then show it can fail in a throwaway copy of the tree (see `verifying-work`): remove your change there, or break the behavior on purpose, and run. Undo only the lines you added, never with a checkout, restore or stash of files that may hold the user's edits. Say in the report that the test came after the code, because such a test is shaped by what was built and may miss cases the requirement has.

The same holds for a skill or instruction edit made before its baseline: keep the edit, run the baseline in a throwaway copy with the change absent, and say the test came after (`skill-creation-workflow`).

## Judging a test

Imagine two edits. Break the behavior (wrong value, skipped or doubled effect): the test must fail. Change the internals and keep every observable result: it must keep passing. Observable means return values, errors, state read back through the interface and effects on outside systems; private helpers and internal call order are not. Keep tests that pass both judgments; rewrite or delete the rest that you own, and report others.

Read [references/test-quality.md](references/test-quality.md) when you write or change a test, add a mock or fixture, or a test is hard to set up.

## Gotchas

- An expected value computed with the code under test, or a copy of its logic, passes whatever the code does.
- "Manually tested" leaves nothing to rerun after the next change.
- A test that is hard to write often means the interface is hard to use: consider the design before adding mocks.
- "This never happens" assertions need a paired case where it does happen, or they pass on a dead path.
- A green single file is not a green suite.

## Quick Decision Checklist

- [ ] Expected result derived from the requirement
- [ ] Failed first for the intended reason, or the substitute check and reason stated
- [ ] Smallest change; no weakened assertion
- [ ] Test would fail on broken behavior and survive an internal rewrite
- [ ] Project suite run; output clean; failures named
- [ ] New functions, edge cases and error paths covered, or named as not covered
- [ ] No user code deleted to restage the cycle

## Evidence

Read before changing the description: [references/trigger-evals.md](references/trigger-evals.md) and [references/sources.md](references/sources.md).
