---
name: agent-eval-harness
description: "Design capability and regression eval suites for an agent, prompt, model or tool change: what each suite answers, case format, grader choice (code, model, human), pass@k versus pass^k and when each applies, attempt counts, isolation and determinism, thresholds fixed before the run, and release gating on the result. Not for proving one change is done (`verification-loop`), trigger or output evals of a single skill (`skill-creation-workflow`), measuring rule adherence over tool-call traces (`rule-compliance-measurement`) or an optimisation loop on a metric (`benchmark-optimization-loop`). Use when asked to define pass/fail criteria for an agent before changing it, to check that a prompt or model swap did not regress, to compare models on the same tasks, to choose between pass@k and pass^k, or to gate a release on eval results."
---

# Agent Eval Harness

One idea: **an eval is a repeatable experiment: a frozen task set, a grader that can fail, several attempts per task, and a release rule written before the first run.** Build it before changing the agent, so the change is judged by evidence nobody tuned to it. Origin and baseline gaps: [references/sources.md](references/sources.md).

## 1. Boundaries (one owner each)

| Question | Owner |
|---|---|
| Is this one change finished? Evidence per criterion, independent checker, retry caps | `verification-loop` |
| Does one skill's description fire, and does its output beat no skill? Blind judge, pinned model, isolation for that comparison | `skill-creation-workflow` ([isolation checklist](../skill-creation-workflow/references/eval-isolation-checklist.md)) |
| Did the agent follow a given rule, measured from tool-call traces? | `rule-compliance-measurement` |
| Iterate on a speed, hit-rate or cost number with a bounded loop | `benchmark-optimization-loop` |
| **How to design the suite, graders, attempts and gate for an agent** | this skill |

If the question is about one change, stop here and use `verification-loop`; its criteria can later become cases of a suite.

## 2. Decide what the suite answers

| Suite | Question | Case source | Pass bar |
|---|---|---|---|
| **Capability** | Can the agent now do something it could not? | New tasks, hard on purpose | Lenient: low starting rate is normal, aim to climb |
| **Regression** | Did a change break something that worked? | Capability cases that became stable, plus past real failures | Strict: every attempt passes |

Keep them in separate files with separate reports. A case moves capability to regression only after it passes reliably over many attempts; never the other way to hide a failure. One suite may serve many changes; the case list is versioned like code.

## 3. Write cases

Each case holds: an id, the task input exactly as the agent sees it, the starting state (fixtures), the **expected outcome stated as final state or observable result** (not the path taken, unless the path is the point), the grader, a tag (capability or regression, domain) and its origin (real failure, real request, invented).

- Prefer cases from real traffic and real failures. Invented cases measure your imagination.
- One behaviour per case; a failing case should point at one cause.
- Include negatives: tasks where the right answer is to refuse, ask or do nothing.
- Never let the expected answer appear in the task text, the fixtures or the agent's tools.

## 4. Choose graders

Prefer the cheapest grader that cannot be fooled. Order: **code**, then **model**, then **human**.

| Grader | Use when | Watch for |
|---|---|---|
| Code (test, diff, schema check, exact match, state query) | Outcome is checkable by a program | A check that passes vacuously; show it red on a known-bad output first |
| Model (rubric-based judge) | Quality is graded by reading (summary, plan, tone) | Judge drift and bias: fix the judge model and prompt, give a written rubric with anchors, calibrate against a human-labelled sample, never let the agent under test or its own family judge alone |
| Human | Rubric is unclear, stakes are high, or you are calibrating the model grader | Cost and inconsistency; sample, double-label a subset, record disagreement |

A grader is part of the suite and is versioned with it. Changing a grader invalidates old numbers: re-run the baseline. Judge injection, rubric shape and calibration steps: [references/graders-and-attempt-math.md](references/graders-and-attempt-math.md).

## 5. Attempts: pass@k versus pass^k

Agents are stochastic, so one run per case proves little. Run each case **n** times (at least 3 for a gate, more for a decision between close variants) and report per-case attempts, not only the mean.

| Metric | Reads as | Use for |
|---|---|---|
| **pass@k** | At least one of k attempts passes | Capability: "can it ever do this", retry is cheap and a checker picks the winner |
| **pass^k** | All k attempts pass | Regression and anything a user runs once and trusts: reliability |

With per-attempt success rate p: pass@k grows toward 1 as k rises, pass^k falls toward 0 (p^k at independence). Quoting pass@3 for a task users run once overstates reliability; quoting pass^3 for a best-of-n tool understates it. State k and n with every number. Unbiased estimators from n samples, and small-sample caution: [references/graders-and-attempt-math.md](references/graders-and-attempt-math.md).

## 6. Isolation and determinism

- Fresh workspace per attempt from the same fixture snapshot; no shared state, caches or leftover files between attempts or cases.
- Pin what you can: model id, prompt, tool set, temperature, seed, time, locale; stub the network and the clock or record and replay them. Record what you cannot pin (provider version, date).
- No answer leakage: the agent cannot read the suite, the graders or earlier results.
- Capture the full trace per attempt (messages, tool calls, final state) so a failure can be read and the grader audited.
- Separate harness failures (timeout, crash, tool outage) from agent failures; count both, report them apart; re-run harness failures only by a stated rule.
- Cap turns, time and spend per attempt and per suite before starting.

## 7. Gate the release

Write the rule before the run:

1. Regression suite: pass^k at the agreed k must meet the bar (often all pass). One failing case blocks until explained and fixed or the case is retired with a recorded reason.
2. Capability suite: reported against the previous baseline, not gated unless a minimum was agreed.
3. Baseline and candidate run through the same harness, same cases, same graders, same session window.
4. With small n, a one-case swing is noise: report counts (7 of 8), not only percentages, and re-run close calls.
5. Cost and latency are reported next to the pass rates; a win that doubles cost is a trade, not a win.
6. A failing gate is overridden only by a named human decision recorded with the reason.

Report shape: one row per case (attempts passed of n, grader, trace link), suite totals, the baseline delta, harness failures, and the gate verdict.

## Gotchas

- Designing cases after seeing the candidate's output; the suite then measures what it already does.
- Tuning the prompt on the suite and reporting the same suite as proof; keep a held-out set.
- Treating the model grader as ground truth with no human calibration.
- A 100% suite: it measures nothing new; add harder capability cases.
- Mixing capability and regression cases in one percentage.
- Comparing runs from different days, graders or tool versions.
- Counting a timeout as a skipped case instead of a failed attempt.

## Quick Decision Checklist

- [ ] Suite type named (capability or regression) and its pass bar written first
- [ ] Cases come from real tasks, state the expected outcome, include negatives
- [ ] Grader per case is code where possible; model graders pinned, rubric-based, human-calibrated
- [ ] Each grader shown to fail on a known-bad output
- [ ] n and k stated; pass@k or pass^k chosen by how the result is used
- [ ] Fresh isolated workspace, pinned model and tools, no answer leakage, traces saved
- [ ] Baseline and candidate run through the same harness; release rule fixed before the run
- [ ] Report has per-case attempts, harness failures, cost and the verdict

## Deep references

- [references/graders-and-attempt-math.md](references/graders-and-attempt-math.md) - read when building a model grader, computing pass@k or pass^k from n samples, or deciding n.
- [references/trigger-evals.md](references/trigger-evals.md) - read when editing this skill's description.
- [references/sources.md](references/sources.md) - read for origin, baseline gaps, licence and claims not adopted.
