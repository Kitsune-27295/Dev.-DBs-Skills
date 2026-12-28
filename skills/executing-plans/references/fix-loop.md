# The fix loop

Read before every round, in delegated mode, when a review reports a spec gap, a serious finding or a confirmed unverifiable item.

## Before the loop

- Minor findings go to the ledger as `Task <N>: minor (deferred): <one line>` and stay out of the loop.
- A finding that contradicts what the plan requires needs a ruling before anyone fixes it; the plan asking for it does not dismiss it.

## Each round

1. Start a new implementer in a fresh context with the brief, the report file (which records what was tried) and the open findings verbatim.
2. From round 4, use a model at least one tier above the one that got stuck and tell it: a prior implementer tried this task N times, you own it now, read what was tried.
3. Name the covering test files in the fix message; a small fix does not need the whole suite.
4. The fixer re-runs them and appends command and output to the report file. It also appends what it changed, and returns under the same status contract as the first attempt. Before the re-review, confirm the fix report names the covering tests, the command and its output.
5. **Run** `scripts/review-package <plan> <head the last review saw> HEAD`. A re-reviewer in a fresh context judges each finding and checks only that diff ([worker-contract.md](worker-contract.md)). Every round ends with this re-review, however small the fix. New serious breakage in the fix diff joins the open findings.
6. Append `Task <N>: fix round <R> (<x> addressed, <y> open: <one line each>; <range>)`.

## Limits

The same finding failing twice means testing the premise behind both attempts; failing three times means stopping and escalating it. The loop has at most 5 rounds in total.

At the cap, and only then, rule on each open finding: the reviewer is wrong (record why), it is real but nothing builds on it (park it), or later tasks depend on it (escalate, or make the smallest change that unblocks them and record it). Every ruling is a ledger line; never drop a finding silently because it looks wrong.
