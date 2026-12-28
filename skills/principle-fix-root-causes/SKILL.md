---
name: principle-fix-root-causes
description: "Use when a bug, test failure or odd behavior appears, before proposing any fix. Covers reproducing, tracing to the first wrong point, testing premises and closing the class. Not for new features."
---

# Fix Root Causes

One idea: fix the first place where the system went wrong, not the place where the error surfaced.

> **Kind:** procedure, model-invoked. **Role:** investigator; it proves a cause with runtime evidence before it changes production code.

The root cause is the first point where the system did something it should not do, or failed to handle a state it should handle. Time pressure and an "obvious" one-line fix are when this is skipped, and when a wrong guess costs most. An urgent incident may need a rollback or a disabled feature first; label that as containment and keep the investigation open.

## 1. Reproduce the failure

Read the whole error, stack trace and warnings, and note paths, lines and codes. Strip secrets and private data before pasting an error into a search or outside service. Trigger the failure on the same surface where it was seen (the real app, command or endpoint). If it does not reproduce, build the trigger, tighten conditions or add logging until it fires. Check what changed: recent commits, dependencies, configuration, environment.

Read [references/feedback-loop.md](references/feedback-loop.md) when the failure is hard to trigger or intermittent, you are about to theorise or add logs without a command that fails, or no test can reach the fault.

Done when: you have steps or a command that show the failure, with its output saved, or a written list of what you tried and what data is still missing.

## 2. Trace back to the first wrong point

Start at the error and ask what supplied the bad value or state, one level at a time, until the answer is a wrong decision in the code or configuration. When the program state is unclear, read it instead of inferring it: log what enters and leaves each component boundary and run once. Keep two or three candidate causes and take the check that eliminates the most. Compare with similar code that works and list every difference.

Read [references/tracing-techniques.md](references/tracing-techniques.md) when the error is deep in a call chain, crosses several components, a control has no effect, or a test leaves files or state behind.

Done when: you can name the file and decision where it first goes wrong, and cite the runtime output that shows the mechanism.

## 3. Judge whether the state is legitimate

If the state that triggered the symptom can happen in correct operation, handle it where the code broke. If it should never exist, a check at that point hides the bug, so change what produced it. Guards, retries, sleeps, swallowed errors, clamped values, weaker assertions, discarded state and loosened lint, type or test configuration (or a new suppression) are the usual disguises; a configuration change that silences a finding is called out and reviewed on its own.

For a test that passes or fails with timing, read [references/waiting-on-conditions.md](references/waiting-on-conditions.md).

Done when: one sentence says "I think X causes this because Y", and says whether the triggering state is legitimate.

## 4. Fix one cause and check it

Write the reproduction as a failing test first when a cheap path exists (`test-driven-development`); otherwise name the substitute check. Change one thing, with no nearby refactoring or extra "while here" edits, so the result can be attributed. When evidence refutes a hypothesis, revert the change that it motivated (only your own change), because leftovers look like fixes. Then run the original reproduction and the project's tests. "Inconclusive", or a pass on a different surface, is not a pass.

Done when: the reproduction that failed now passes, the output of both runs is recorded, and no refuted change remains in the diff.

## 5. When fixes keep failing

After 2 failed fixes, stop and write down the one sentence that every attempt assumed. Find an observation that would come out differently if that sentence were false, and make it. Look at how the failures are distributed, not only how large they are: if one component always ends up on the losing side, change what puts it there instead of adding cleanup after it.

After 3 failed fixes, stop and escalate. Each fix exposing a new problem elsewhere points to a wrong design, and another patch will not settle it. Report the attempts, the evidence and the options.

Done when: the premise is written and tested, or the escalation is delivered.

## 6. Close the class

Search for every other place with the same fault and fix those within your scope; report the rest. Then make the mistake hard to repeat with the strongest enforcer that fits, in this order:

1. Design: one owner for the state, one supported way to do the task, the old way removed.
2. Type or database constraint that rejects the bad state.
3. Lint or CI check whose error names what to use instead. If the pattern is already widespread, fail only new cases.
4. Test of the behavior.
5. Written guidance, only for judgment calls, since nothing fails when it is skipped.

Show that the new check fails on the real past mistake. A comment such as "do not remove" or "do not change" marks a constraint nothing enforces: replace it with one of the levels above and then delete the comment. Keep comments that describe something outside your control. If the enforcer widens the task, propose it instead of adding it. If finding the deciding fact took a long dig, also propose the cheap, always-on signal (a log field, metric or assertion) that would have shown it at once.

Done when: sibling instances are fixed or listed, and an enforcer is proven to fail on the old fault, proposed, or ruled out with a reason.

## When the cause is external

If the evidence shows a real external or timing cause, handle it deliberately (explicit timeout, bounded retry, clear error), add logging for the next occurrence and write down what you ruled out. Treat this as rare: most "no root cause" results are an unfinished trace.

## Gotchas

- An error message often states the cause; read it fully before forming a theory.
- Several edits at once make a pass uninformative and can add new bugs.
- A passing unit test shows one branch behaves, not that the bug is gone from the running system.
- Copying a working pattern after reading only part of it keeps the assumption you missed.
- Saying "I do not understand X yet" is a valid result of a step; a confident guess is not.

## Quick Decision Checklist

- [ ] Failure reproduced, or the missing data named
- [ ] First wrong point identified with runtime evidence
- [ ] State judged legitimate or not before adding any guard
- [ ] One change per attempt; refuted changes reverted
- [ ] Premise tested after 2 failures; escalated after 3
- [ ] Original reproduction passes on the original surface
- [ ] Siblings and recurrence handled

## Evidence

Read before changing the description: [references/trigger-evals.md](references/trigger-evals.md) and [references/sources.md](references/sources.md).
