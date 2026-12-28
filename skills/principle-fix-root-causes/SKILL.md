---
name: principle-fix-root-causes
description: "Use when a bug, test failure or odd behavior appears, before proposing any fix. Covers reproducing, tracing to the first wrong point, testing premises and closing the class. Not for new features."
---

# Fix Root Causes

One idea: fix the first place where the system went wrong, not the place where the error surfaced.

> **Kind:** procedure, model-invoked. **Role:** investigator; it proves a cause with runtime evidence before it changes production code.

The root cause is the first point where the system did something it should not do, or failed to handle a state it should handle. Time pressure and an "obvious" one-line fix are when this is skipped, and when a wrong guess costs most. An urgent incident may need a rollback or a disabled feature first; label that as containment and keep the investigation open. Meet each step's "Done when" before starting the next.

## 1. Reproduce the failure

Read the whole error, stack trace and warnings, and note paths, lines and codes. Strip secrets and private data before pasting an error into a search or outside service. Trigger the failure on the same surface where it was seen (the real app, command or endpoint). Reproduce it yourself even when instructions say to ask the user; ask them only after driving as far as you can, naming why you cannot reach the target. If it does not reproduce, build the trigger, tighten conditions or add logging until it fires. Check what changed: recent commits, dependencies, configuration, environment.

Read [references/feedback-loop.md](references/feedback-loop.md) when the failure is hard to trigger or intermittent, you are about to theorise or add logs without a command that fails, or no test can reach the fault.

Done when: you have steps or a command that show the failure, with its output saved, or a written list of what you tried and what data is still missing.

## 2. Trace back to the first wrong point

Start at the error and ask what supplied the bad value or state, one level at a time, until the answer is a wrong decision in the code or configuration. When the program state is unclear, read it instead of inferring it: log what enters and leaves each component boundary and run once. Keep two or three candidate causes and take the check that eliminates the most. Seed the candidates with a trace of the affected subsystem and its regression history. Propose or list no fix until the trace is done. Compare with similar code that works and list every difference, then list what the working one depends on (components, settings, environment, assumptions) and check that each holds in the broken case.

A user redirection such as "is that not happening?", "stop guessing" or "are we stuck?" means you are guessing: stop and go back to the reproduction and the evidence.

Read [references/diagnosing-from-artifacts.md](references/diagnosing-from-artifacts.md) when the subject is a running process (spinning, leaking, visual glitch), a captured trace, profile, heap snapshot or hang dump, or the request is for a diagnosis only. A diagnosis-only request ends with a cited diagnosis and no fix.

Read [references/tracing-techniques.md](references/tracing-techniques.md) when the error is deep in a call chain, crosses several components, a control has no effect, a test leaves files or state behind, or you are about to add a guard.

Done when: you can name the file and decision where it first goes wrong, and cite the runtime output that shows the mechanism.

## 3. Judge whether the state is legitimate

If the state that triggered the symptom can happen in correct operation, handle it where the code broke. If it should never exist, a check at that point hides the bug, so change what produced it. Guards, retries, sleeps, swallowed errors, clamped values, weaker assertions, discarded state and loosened lint, type or test configuration (or a new suppression) are the usual disguises; a configuration change that silences a finding is called out and reviewed on its own. A brief that hands the failure to another agent asks for the real cause and forbids masking it, such as by raising a timeout.

For a test that passes or fails with timing, read [references/waiting-on-conditions.md](references/waiting-on-conditions.md). Read it too when a test sleeps a fixed time, times out under load or parallel runs, or waits on asynchronous work.

Done when: one sentence says "I think X causes this because Y", and says whether the triggering state is legitimate.

## 4. Fix one cause and check it

A fix that crosses a function boundary gets its shape designed before implementation (`designing-changes`). Confirm the mechanism (step 2) before any design or review fan-out. Write the reproduction as a failing test first when a cheap path exists (`test-driven-development`); otherwise name the substitute check. Change one thing, with no nearby refactoring or extra "while here" edits, so the result can be attributed. When evidence refutes a hypothesis, revert the change that it motivated (only your own change), because leftovers look like fixes. Ship only lines the evidence justifies; a "might help" change stays out. After a failed attempt, return to step 2 with what it showed. Then run the original reproduction and the project's tests. "Inconclusive", or a pass on a different surface, is not a pass.

Report what was broken, the root cause, the fix and how it was verified.

Done when: the reproduction that failed now passes, the output of both runs is recorded, and no refuted change remains in the diff.

## 5. When fixes keep failing

After 2 failed fixes, stop and write down the one sentence that every attempt assumed. Find an observation that would come out differently if that sentence were false, and make it. Look at how the failures are distributed, not only how large they are: if one component always ends up on the losing side, change what puts it there instead of adding cleanup after it. When the evidence contradicts the sentence, look for what the failures share that it did not predict.

After 3 failed fixes, stop and escalate. Each fix exposing a new problem elsewhere points to a wrong design, and another patch will not settle it. Report the attempts, the evidence and the options.

Done when: the premise is written and tested, or the escalation is delivered.

## 6. Close the class

Search for every other place with the same fault and fix those within your scope; report the rest. After the focused regression test, consider tests for the sibling cases. Then make the mistake hard to repeat with the strongest enforcer that fits, in this order:

1. Design: one owner for the state, one supported way to do the task, the old way removed.
2. Type or database constraint that rejects the bad state.
3. Lint or CI check whose error names what to use instead. If the pattern is already widespread, fail only new cases.
4. Test of the behavior.
5. Written guidance, only for judgment calls, since nothing fails when it is skipped.

Show that the new check fails on the real past mistake. A comment such as "do not remove" or "do not change" marks a constraint nothing enforces: offer the cheapest level above that would hold it and wait for approval (an unattended run needs it given in advance). The comment stays until the enforcer exists or the user approves deleting it. Once the enforcer exists, delete the comment. If the enforcer widens the task, propose it instead of adding it. If finding the deciding fact took a long dig, also propose the cheap, always-on signal (a log field, metric or assertion) that would have shown it at once.

Read [references/closing-the-class.md](references/closing-the-class.md) when asked to stop mistakes agents keep repeating in a repository, or after a user correction about a mistake seen before.

Done when: sibling instances are fixed or listed, and an enforcer is proven to fail on the old fault, proposed, or ruled out with a reason.

## When the cause is external

If the evidence shows a real external or timing cause, handle it deliberately (explicit timeout, bounded retry, clear error), add logging for the next occurrence and write down what you ruled out. Treat this as rare: most "no root cause" results are an unfinished trace.

## Gotchas

- An error message often states the cause; read it fully before forming a theory.
- Several edits at once make a pass uninformative and can add new bugs.
- A passing unit test shows one branch behaves, not that the bug is gone from the running system.
- Copying a working pattern after reading only part of it keeps the assumption you missed.
- Saying "I do not understand X yet" is a valid result of a step; a confident guess is not. Then research it or ask.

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
