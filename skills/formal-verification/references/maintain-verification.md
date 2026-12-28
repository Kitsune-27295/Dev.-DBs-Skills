# Keep a verification true to the code

A passing model check or proof that describes code which has since changed is not evidence. Re-sync after merges, refactors and edits made without the verify skill.

## Outcomes, one per check

- **in sync**: nothing since the last sync changes what the check describes, and it passes.
- **updated**: the code changed, the verification now describes it, and it passes.
- **bug**: the verification describes the current code and the code breaks the property. A finding, not drift.
- **blocked**: it could not be re-aligned or run; say exactly why.
- A check can be both updated and bug.

## Edit scope

Edit only models, harnesses, property files and the verify instructions, never product code unless asked. Never weaken a property or model to make a failing check pass; report the failure.

## The pass

1. **Find the checks** by what they do (a project skill that runs a checker or prover on named code), since names vary. Record property, covered code, bounds and assumptions, run command, last-confirmed commit. No verify skill: stop and offer to create one. No sync commit: use the last commit that changed the verification files and say so.
2. **Run each as it is** before changing anything. A baseline pass shows only that the old description holds; a baseline failure is not yet drift or bug.
3. **Read every change to covered code** from the sync commit, with commit messages. Include renamed, split or moved code and new writers of the guarded state. Classify each change:
   - no effect: judge it against the model or harness, not against the commit message;
   - the verification no longer describes the code (a step split, a branch or check added or moved, a new path, a new value range): change the model;
   - the promise changed on purpose, with evidence (doc comment, tests, changelog, message): change the property and cite it;
   - the promise may be broken (no such evidence): a failure is a bug candidate.
4. **Update from the code, not from the result**, before rerunning. Each changed part again points to code a reviewer can open, and one indivisible code step stays one model step. Change a property only for an intended promise change, recording old wording, new wording and evidence. Keep the bounds, and report any bound reduced.
5. **Rerun and judge.**
   - Pass: inject a break of the guarded property, confirm the check catches it, then remove the break.
   - Fail: replay the counterexample step by step against real code. An impossible step means the model is wrong; all steps possible means a code bug.
   - Report a bug with the introducing commit, the steps in the code's terms and the harm in one sentence. Add a cheap reproduction as evidence without committing it to product code.
6. **Update the verify skill**: covered code, commands, bounds, assumptions, sync commit. Never advance the sync commit of a blocked check, and say so. Then follow the skill once to confirm its steps still run.

## Report, per check

- Outcome and commits read.
- Each verification change and why (the code changed shape, or the promise changed, with evidence).
- Rerun result and the break used to show it can still fail.
- Each bug in plain words, and what is still not covered, including new code that should be.
- Say which failures were drift and which were bugs; a pass that turns into a failure after the update was on a stale description.
- Keep verification updates in a change separate from any product fix.
