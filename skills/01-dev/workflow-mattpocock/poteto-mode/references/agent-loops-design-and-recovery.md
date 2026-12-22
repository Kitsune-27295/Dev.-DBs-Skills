# Agent loops: design, review and recovery

Read before handing a repeating task to an agent loop (write, test, fix, verify; a nightly keeper; a watch-until-green), when reviewing an existing loop that spins, games its check or runs a wrong answer to the end, and when an autonomous run is failing in the middle. The **Autonomous run** and **Hillclimb** playbooks own the drive-to-predicate procedure, and `figure-it-out` owns pairing delegated work with a judge inside a larger playbook; this file owns whether to build a loop, how to make its goal and judge safe, and how to recover a run that stalls.

## Contents
- 1. Two levels of feedback
- 2. Gate: does this task deserve a loop?
- 3. A goal a machine can decide
- 4. Loop type
- 5. Skeletons and the judge
- 6. Damping and staged rollout
- 7. Review: five failure modes and three red lines
- 8. Recovering a run that is failing
- 9. Worked example

## 1. Two levels of feedback

The agent is good at execution feedback: measure the distance to a stated target and drive it to zero. It cannot step outside its own loop to ask whether the target is right. That judgment stays with a person. Giving the agent the final sign-off removes the only feedback that questions the goal, and the loop then reaches a wrong goal quickly.

## 2. Gate: does this task deserve a loop?

All four must hold; one miss means do the task by hand or another way:

1. It repeats often (weekly or more).
2. Its verification can be automated.
3. The token and time budget can pay for repeated runs.
4. The agent has tools that run the work and show the real result.

A repository that deserves a loop already has a reconciliation baseline (golden sample, upstream totals), tests and a lint guard. Without them a loop amplifies errors.

## 3. A goal a machine can decide

The loop lives on one question: done yet? Write the exit condition so a script answers yes or no.

- **Done criterion is machine-checkable.** "All 96 unit tests pass and a change list exists", not "make it good".
- **Boundary beside the done criterion.** Say what the loop must not do (delete or weaken tests, lower coverage, touch business logic, change the acceptance check). A done criterion without a boundary invites gaming the check.
- **Failure fallback.** A retry cap and an escalation to a person when it is hit.
- **Layered.** Split a large goal into sub-goals that each have their own check.
- **Reconcile before you assert.** Anchor "done" to an external fact (a golden sample, an upstream total, a diff against a reference under a tolerance) before your own assertions; "all tests pass" can be gamed, a reconciliation diff much less so.

Self-check: read the goal to someone outside the domain. If they cannot run one command and tell whether it is done, the goal is not decidable yet.

## 4. Loop type

| Task | Type | How it stops |
|---|---|---|
| Clear done test (finish a batch, reach green) | servo: closed loop to a target | stops when the target is reached |
| No end, keep a state healthy (alerts, health checks) | regulator: acts only on change, with a dead band against noise | never stops on its own |
| Periodic check with an exit (watch a PR until CI is green) | regulator with an exit condition | stops when the condition holds |
| Must happen on time | either of the above under a scheduler | the scheduler fires it |

## 5. Skeletons and the judge

**Tending something that exists: document-driven dispatch.** The loop reads a tracking document on a schedule and acts only when it changed. People write the problem column, the loop writes only the result column, state moves forward and never back, a script's exit code is final, and the loop moves an item at most to "awaiting verification". Only a person marks it done.

**Building from scratch: plan, build, judge.**

| Role | Does | Must |
|---|---|---|
| Plan | turns the goal into a spec with checkable acceptance conditions | write conditions a script can judge |
| Build | implements against the spec | never edit the acceptance conditions |
| Judge | runs acceptance independently; pass stops, fail returns the reason to Build | be a different agent from Build and be deterministic |

When no deterministic check exists (prose, docs, a published answer), use **two independent reviewers**: same rubric, fresh context each, neither sees the other, and the output ships only if both pass. Merge and deduplicate their flags, fix only the flagged issues, then rerun both with fresh reviewers (a reviewer that remembers the last round anchors on it). After about three rounds, escalate to a person. Use this only where a build, type check, test or diff cannot decide.

## 6. Damping and staged rollout

Retry caps, hard stops and a person flipping the last switch are the damping. Negative feedback without damping oscillates: the loop spins in place and burns budget.

Roll out in three stages: run the loop once by hand (this forces you to state how the judge decides), then encode it as a skill or a supervised subagent chain, then schedule it. Never start at full automation.

## 7. Review: five failure modes and three red lines

Hitting any row means the loop will misfire; send it back.

| # | Failure | Review question | Fix |
|---|---|---|---|
| 1 | A correct platitude as the goal: spins and burns budget | Can a machine judge the exit condition yes or no? | Replace with a decidable result (section 3) |
| 2 | "Check it looks fine" as verification: the agent declares success | Is the judge the builder itself, or a looks-right check? | Independent, deterministic judge; reconciliation; exit codes |
| 3 | Only "all tests pass": the agent deletes the failing test | Is there a boundary beside the done criterion? | Add the must-not list |
| 4 | Counting on the agent to ask mid-run: it guesses and finishes | Does any step rely on clarifying at run time? | Settle every clarification before launch; leave ambiguous items for a person |
| 5 | Stale or bloated instructions and memory: the faster it loops, the more it errs | Who keeps the docs and memory it reads fresh? | Layered memory, periodic lint (`agent-rules-authoring`) |

Red lines (any violation forbids full automation):

- Acceptance stays with a person; the loop is never the acceptance officer.
- Anything whose failure you cannot afford (merging, publishing, moving money) is never handed to the loop.
- The more a loop rewrites its own rules or prompts, the stricter the human gate before its actions, not after.

## 8. Recovering a run that is failing

Signals: the same tool call repeated, retries with no progress, a loop or tool-call limit hit, context swelling with repeated plans or logs, files or branches not where the agent expects, a fix that leaves the test failing.

1. **Capture before retrying.** Goal in progress, the error, the last good step, the last failed command, the repeated pattern, and the environment assumptions to check (working directory, branch, running services, expected files).
2. **Classify.** Logic, state, environment or policy failure? Deterministic or transient? Did the run drift from the real goal to a side task? Typical matches: repeated command with no exit path (loop); degraded reasoning with bulky repeated context (context pressure: `principle-guard-the-context-window`); connection refused or timeout (service or port assumption); `429` or quota (retry storm, missing backoff); missing file after a write (wrong directory, race, branch drift); test still failing after a fix (wrong hypothesis: re-derive it, `why`).
3. **Contained recovery.** The smallest reversible action that tests the diagnosis: stop retrying and restate the hypothesis; trim context to goal, blockers and evidence; re-read the real file, branch and process state; narrow to one command, one file or one test; switch from reasoning to observation; escalate when the risk is high or the block is external. Never claim a recovery step you did not actually run through a tool.
4. **Report.** Failure, root cause, action taken, result (success, partial, blocked), the evidence, and the preventive change worth encoding later (`correct`, `reflect`).

Order of interventions: restate the objective in one sentence, verify the world instead of trusting memory, shrink the failing scope, run one discriminating check, and only then retry. Three retries of the same action with new wording is the pattern to stop.

## 9. Worked example

A nightly loop that "fixes whatever tests fail".

- Naive goal "make all tests pass" fails the self-check and invites failure mode 3.
- Fixed goal: all tests green, no test file deleted or weakened, coverage not lower, a change list produced.
- Type: servo with a retry cap of three. Skeleton: plan, build, judge, with CI run independently as the judge.
- Review catches: mode 3 (boundary added), mode 2 (the fixer no longer judges itself), mode 4 (ambiguous fixes are left for a person instead of guessed), and the red line (the loop opens a pull request and never merges it).
