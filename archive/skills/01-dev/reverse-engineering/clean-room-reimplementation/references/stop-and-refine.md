# Stop conditions, refinement and divergences

Read in steps 8 and 9 of `SKILL.md`. A rebuild loop without measurable stops either quits too early or never ends. This file gives starting values you can change, the counters that must survive restarts, the refinement loop and the divergence record.

## Contents
- 1. Limits to declare before the first build
- 2. Counters that survive restarts
- 3. What one product chose (observed values)
- 4. The refinement loop
- 5. Deciding what to refine
- 6. Divergence record
- 7. Stop report

## 1. Limits to declare before the first build

Write these in the ledger header. The values below are starting points, not rules; pick values for the task and the budget, and record why.

| Limit | Starting value | Trips when |
|---|---|---|
| Refinement rounds | 3 after the first build | The count of refinements in this task reaches it |
| Turns without a changed file | 2 in a row | The builder claims progress but no file in the builder's tree changed |
| Consecutive failing checks | 5 in a row | The same class of check fails after each change |
| Empty builder turn | 1 resend, then stop | A turn produced no text, no tool use and no file change |
| Budget | declared in money, tokens or wall-clock time | Spent reaches the limit, or the cost is unknown |
| Step timeout | declared per step | A single command or turn runs longer |

Rules:

- **Unknown cost counts as the limit reached.** "I could not read the usage" is a reason to stop and ask, not to continue.
- **Declared before, recorded after.** Raising any limit is a decision with a reason, a date and a person, written in the ledger. A quiet raise defeats the limit.
- Prefer the smallest bound that lets a real fix happen; a retry loop around a failing step needs a bound too (the migration protocol skill caps self-healing iterations per milestone).
- Distinguish transient failures (network, rate limit: bounded retry with backoff) from failures that retrying cannot fix (authentication, billing, plan limits, bad configuration: stop and report).

## 2. Counters that survive restarts

A limit that resets on every re-run is not a limit. Keep each counter in a file in the ledger folder and reset it only on a new request from the person or a recorded decision.

Reason, from a real case: in one rebuild tool a "try again" button restarted the round counter each time, and one project reached 40 and 49 failing checks before anyone noticed (issue number cited in that project's own notes). The fix was a persisted limit of consecutive failing checks that only a new request or a new user note resets.

Counters to persist: refinements used, consecutive no-change turns, consecutive failing checks, spend, and the round number as a label that keeps growing across runs (so evidence from different runs is never confused).

## 3. What one product chose (observed values)

For calibration only. Source: Craft Anything's code and docs as read for this skill (MIT OR Apache-2.0), values not confirmed on a live run.

| Setting | Observed value |
|---|---|
| Refinement rounds | 6 in the desktop UI defaults, 2 as the default of the command line and the MCP tool: the same product has two defaults by entry point |
| Good-enough score | 90 percent in the UI; the MCP tool ignores the user's setting and always uses 90 |
| Consecutive "build does not work" checks | 10, then an error |
| Turns without a changed file | 2, then stop |
| Empty builder turn | resent once; a second empty turn ends the run with an error |
| Transient failure retries | 3; rate limits up to 15 attempts |
| Usable result | the last check passed; a score below target is still usable, a build that does not work is not |
| Spending | only key-billed builders are counted; unknown price or usage blocks the next turn |

Lessons: the same word "round" meant three things there (a refinement count, a running label, and round 0 for the builder's own check), so define each counter once; and a default that differs by entry point is a bug waiting for a user to hit.

## 4. The refinement loop

1. Run all checks. Record per check: pass, fail or unknown, with the compared count.
2. If a required check is unknown because a tool was missing, stop the loop: the rebuild "finished but could not be checked". Do not blame the build and do not refine.
3. If everything required passes, stop: done.
4. Choose the target (section 5), make **one** change, rerun the **whole** set (the sealed held-out set only at acceptance), record.
5. Update the counters. If a limit tripped, go to section 7.
6. If the change made another check fail that used to pass, undo or fix that regression before choosing the next target.

First diverging step, not end totals: when a long output differs, locate where it first differs. For seeded A/B runs, use `codebase-migration-protocol`.

## 5. Deciding what to refine

Pick the first check that fails and is **refinable**: a change to the builder's tree can fix it. Not refinable: the oracle is unavailable, the original cannot be observed for that surface, the contract surface is out of scope. Mark those `unknown` or `blocked` and move on. Prefer failures of required claims over low scores of informational ones.

## 6. Divergence record

When the original has a bug and the rebuild should not copy it, that is a deliberate divergence. Default is bug-compatible. Keep `ledger/divergences.md` with one entry per divergence:

| Field | Content |
|---|---|
| `id` | `div-001` |
| `original behaviour` | What the original does, with the baseline evidence id or hash |
| `why it is a defect` | The reason, and who decided (the owner) |
| `new behaviour` | What the rebuild does instead |
| `regression test` | A test that pins the **new** behaviour and fails if someone restores the old one |
| `oracle exemption` | The exact case ids or outputs where the comparison is expected to differ. Everything outside this list must still match exactly |
| `date` | When recorded |

Check that the exemption is narrow: after adding it, run the oracle and confirm the only differences are the exempted ones. A divergence record without a regression test is a note, not a record.

## 7. Stop report

When a limit trips: stop, do not raise it, and report the best state: what is verified, what failed, what is unknown, which limit tripped with its counter value, what the next decision is and who has to take it.
