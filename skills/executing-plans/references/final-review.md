# Final review and close

Read when the last task is complete, in either mode.

## Before the review

- Run every check in the plan's sections after its last task: they are in no task brief. Fix any failure before building the package. The author's notes on writing or handing off the plan are not execution steps.
- **Run** `scripts/review-package <plan> <where the work started> HEAD` (or `WORKTREE`).

## The reviewer

Start it in a fresh context with the package, the plan and spec, the ledger's `Ruling:`, deferred-minor and parked lines (to triage what must be fixed before merge), and the plan's Review Focus section verbatim, each item checked deliberately. When subagents exist, your own read of the diff does not replace this reviewer. Name its model explicitly, the most capable available: an omitted model inherits the session's.

With no subagent tool, review it yourself as a separate pass, record `Final review: self-review, no subagent tool` in the ledger, and let the user decide whether that suffices before merge.

## Sorting the findings

- Grade by what a user would experience, not by whether the spec names the input.
- Each "declined to judge" line of the reviewer is a ruling to ledger: what a reasonable user gets, why it stands or is a finding, and the cost if wrong.
- Minor ones are `Final: minor (deferred): <one line>`: notes, never written as rulings, and never part of the fix pass.

## One fix pass

Fix the serious findings in one pass: inline, you do it; delegated, one fixer gets the whole list, not one per finding. Each fix has a test that failed first (or the substitute check), then the whole suite runs. Ledger each as `Final: fixed <finding> - <test> RED->GREEN, suite N/N`.

- Inline: no re-review; the covering tests and the green suite answer it.
- Delegated: exactly one scoped re-review over the fix range, then rule on residuals.

There is no second fix pass in either mode. A finding left unfixed is a ruling.

## The report

- Under the heading "Rulings I made": every `Ruling:` line of the ledger, in the order made, each with its cost if wrong.
- Under "Deferred minors": every deferred line.
- Both lists are exhaustive. Name the branch the work is on.

Keep the plan's scratch folder until the work has landed; it was never committed, so removing it cannot be undone, and it happens only with the user shown the files.
