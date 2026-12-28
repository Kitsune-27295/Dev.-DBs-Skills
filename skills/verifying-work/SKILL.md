---
name: verifying-work
description: "Use before confirming or doubting that something is done, fixed, passing or faster, even a quick check. Covers claim-to-evidence, trusting measurements, driving an app to prove it. Not for hunting defects."
---

# Verifying Work

One idea: a claim is worth exactly the evidence produced for that claim, on the real artifact, after the last change.

> **Kind:** procedure, model-invoked. **Role:** verifier of one's own and delegated work.

This skill confirms a claim. Looking for unknown defects belongs to `reviewing-changes`, and explaining a failure belongs to `principle-fix-root-causes`.

## 1. Name the claim and what would refute it

Write the sentence you are about to say, then the check that would come out differently if it were false. Softer wording ("should work", "looks good") is still a claim.

| Claim | Evidence that supports it | Not enough |
|---|---|---|
| Tests pass | the full run on the current code, with failure count | an earlier run, a subset |
| Build succeeds | the build exits 0 | a clean linter |
| Bug fixed | the original symptom no longer reproduces | the code changed |
| Regression test works | it failed without the fix and passes with it | it passes once |
| Feature works | the feature exercised as its user would | it compiles, unit tests pass |
| Requirements met | each requirement checked against the result | green tests |
| Delegated work done | the diff and artifacts you inspected | the worker's report |
| Faster, slower, better | repeated measurements with a named limiter | one run |

Done when: every claim has a named check that can fail.

## 2. Run it fresh on the real thing

Run the whole check after the last edit, and read all of the output: exit status, counts, warnings, skipped items. When the claim rests on a build or report file, move the previous one aside first (never snapshots, lockfiles or files holding edits), so a stale artifact cannot pass as this run's. Check the real object (read the stored value, open the page, inspect the diff) rather than a proxy such as a file timestamp or cached output. When a result surprises you, check the way you are observing before concluding the system is wrong: wrong build, stale process, wrong target. After a config, flag or provider change, observe the value that should now differ (the model or account that answered); a successful call is not that proof. After repairing a broken check, rerun everything it had accepted.

Script a comparison you will repeat, and keep its output where the user can see it. Commit it only when the trail has to be auditable and the project's rules allow the commit.

Done when: you have read output produced by the current code from the artifact named in the claim.

## 3. Confirm the check can fail

A check that has never failed may be testing nothing. For a new test or guard, see it fail for the intended reason: before the fix exists, or with the fix removed in a throwaway copy, so the user's working tree is never at risk. When no cheap test path exists, name the substitute check (a probe script, a query, a manual walk) and say what it does not cover.

Done when: you saw the failing result, or the report states why you could not and what stood in.

## 4. Measure or drive, when the claim needs it

- The claim contains a number you measured, or you are about to measure one: read [references/trusting-a-number.md](references/trusting-a-number.md) before the first run. It also covers optimizing toward a metric over many attempts.
- The claim is that an app, CLI or service behaves correctly and there is no scripted way to drive it, or that driver has drifted: read [references/proving-an-app.md](references/proving-an-app.md); also read it before judging timing or animation from screenshots.
- You write or follow the map of features a driver proves: read [references/feature-map.md](references/feature-map.md).
- The claim is that something looks the same as before or as another implementation: read [references/visual-parity.md](references/visual-parity.md) before changing any code.
- The claim is about a web page (looks right, accessible, faster to load or respond): read [references/web-ui-and-web-performance.md](references/web-ui-and-web-performance.md).

Against production, drive read-only by default: journeys that pay, delete, send or change many records need another environment, test accounts and an explicit opt-in.

While setting up a project, check for a way to drive the real app for proof. If there is none, offer once to create a project-local driver, and likewise a formal check (model checker or proof) if the project has none. Drop a declined offer.

Done when: the matching reference was followed, or no case applies.

## 5. Report the status the evidence earns

Use one status, with the checks that actually ran:

- **Verified:** the checks ran and passed.
- **Partially verified:** some of the claim is covered; name the rest.
- **Unverified:** nothing validated it.
- **Blocked:** a check could not run; name what is missing.

Put the evidence next to the claim (command, result, artifact path). State failures with their output. If a stand-in replaced the real target (local stack for a remote one, container for a fresh machine), list what the stand-in did not exercise. Include the setup steps the stand-in did that the target will not; those stay unverified. For a model check or proof, state the bounds, what the model leaves out and any steps the view hid.

Before handing work to other agents, verify the state you are about to describe, so that no brief carries an unproven "done".

Done when: no sentence in the report claims more than its listed evidence shows.

## Gotchas

- "It passed a moment ago" stops counting after any edit, merge or dependency change.
- A dry-run or test mode may still write files or reach the network; observe what it skips instead of trusting its name.
- A worker reporting success is a claim to check, because it can be wrong about what it changed.
- Weakening an assertion or skipping a failing case changes the claim; say so or keep the check. Never weaken a rule, property or model to make a check pass; report the counterexample.
- Fast results are suspicious: rejections, cache hits and work that never ran are all quick.

## Quick Decision Checklist

- [ ] Is the claim written down, with a check that could refute it?
- [ ] Did that check run on the current code, against the real artifact?
- [ ] Has the check been seen to fail, or is the substitute named?
- [ ] For a number: run count, spread and limiter attached?
- [ ] Does the status match what was covered, with gaps named?

## Evidence

Read before changing the description: [references/trigger-evals.md](references/trigger-evals.md) and [references/sources.md](references/sources.md).
