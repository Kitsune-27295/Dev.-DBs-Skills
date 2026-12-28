# Verdicts, rebases and gates

Read when deciding whether a request is proven enough to merge, after any new head, and when trunk moved.

## Who gives a verdict

- A non-trivial change merges only after someone who did not write the code proved the code that lands. The author
  checks what it meant to build.
- The verifier records an explicit `PASS`, `PASS+NOTES` or `FAIL` per request; posting it on the forge needs
  authorization.
- Green CI or an approving bot review is not a verdict: neither runs the change as a user would.
- A verdict is not clean without the live-run lane (the change exercised on the real surface).
- A verifier at the code-ready head reruns the gates, exercises the load-bearing behavior live and audits the diff.

## How much re-verification a new head needs

- Run the full multi-verifier review once, when the code is ready. Repeat it only for new behavior, a redesign or a
  large new diff.
- A rebase, a conflict resolution or a minor fix gets one verifier at the new head; a wording-only change gets none.
- An equal `git patch-id` carries the verdict over. If the patches differ only in tests, docs or lint config, a lane
  result stands when what it ran builds identically at both SHAs apart from noise; the changed lines still get fresh
  checks and a review.
- Noise is a difference also seen between two builds of the verdict SHA, or an embedded commit SHA. Report each kind
  with its files.
- A lane with no build output (a dev server) cannot show this: rerun it.

## Trunk moved before the merge

Fetch trunk right before merging and ask whether its changes can affect the patch. Do not rebase for every trunk move,
and every rewrite here needs authorization.

| Trunk changed | Do |
|---|---|
| Nothing that touches the patch | merge |
| A conflict, a file both sides changed, or which checks run for the request | rebase and wait for CI: that code was never tested |
| A lockfile both sides changed | no rebase if a frozen install passes on the merge result and the request's packages resolve as on head; otherwise rebase to repair |
| A caller or dependency of the patch | run the patch's checks on the merge result; merge on a pass |

If trunk would force a third rebase after merge preparation, hold and report, so the colliding work gets sequenced.

## Gates

- Anything that loosens a gate (a raised budget, an allowlist entry) needs a non-author's proof and then a fresh
  countersign from whoever coordinates, because the author wants green.
- A disabled or soft-failed check is always removed from the change: it stops guarding every case.
- Never give or bypass an approval the forge enforces.
