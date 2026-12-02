---
name: benchmark-optimization-loop
description: "Run a bounded, reproducible optimisation loop against a measured target (speed, hit rate, cost per task) without letting the agent grade itself: preconditions fixed first (objective, primary metric and direction, hard constraints, samples with independently known answers, re-runnable baseline, budget), frozen metric, samples and evaluator, one hypothesis per variant, a run ledger, promotion of the best admissible variant and a final re-run of baseline and winner. Not for diagnosing why one thing is slow (`application-performance`) or finding the cause of a bug (`diagnosing-bugs`). Use when asked to make something several times faster without losing correctness, to improve the hit rate of a prompt or pipeline, to reduce cost per task, or to build an A/B harness that measures whether a rule, skill or prompt really changes agent behaviour."
---

# Benchmark Optimisation Loop

One idea: **an optimisation is accepted by a frozen, independent measurement, never by the agent's opinion of its own work.** Fix the target, the samples and the judge before the first change; then iterate with one hypothesis per variant, keep a record of every run, and promote only what beats the baseline inside the limits. Origin and baseline gaps: [references/sources.md](references/sources.md).

## 1. Boundaries (link, do not repeat)

| Question | Owner |
|---|---|
| Why is this one screen, endpoint or job slow; measurement layers, dominant cost, triage order, CI budgets | `application-performance` (this skill is the iteration loop on top of its method) |
| Something is broken or regressed with an unknown cause | `diagnosing-bugs` |
| Design of eval suites, graders, pass@k versus pass^k, isolation, release gates | the capability-ecosystem repo, packages/eval-bench (use it for the evaluator when the target is an agent, prompt or model; do not restate its material here) |
| Is the finished change proven | `verification-loop` |
| **Repeat measure, vary, accept or reject until the budget is spent or the target is met** | this skill |

If you do not yet know where the time or cost goes, run `application-performance` first; this loop assumes a known target and a trusted measurement.

## 2. Preconditions: nothing changes until all exist

Write them down (a short file in the repo is enough) and get a yes from the owner if cost or load is involved.

| Item | Must state |
|---|---|
| **Objective** | One sentence in the user's terms ("p95 of the import under 20 s") |
| **Primary metric and direction** | One number, lower or higher is better, how it is computed |
| **Hard constraints** | Limits that no gain may break: correctness, memory ceiling, cost ceiling, API compatibility, latency of another path |
| **Samples** | Inputs with expected results known **independently** of the thing being optimised (a trusted older output, a specification, a human label); not produced by the variant |
| **Baseline** | A command that reruns the current state and prints the metric; run it now and store the result |
| **Budget** | Maximum variants, wall time and money; what happens at the limit (stop and report) |

If a precondition cannot be met, say which one and stop; an unmeasured loop is guessing with extra steps. Noise: re-run the baseline several times to learn its spread; an improvement smaller than the spread is not an improvement.

## 3. Freeze what judges the result

Before variant 1, freeze and version: the metric computation, the sample set (and a small held-out part not used while tuning), the evaluator command and the environment (machine class, data size, model and tool versions, seed). Never edit the evaluator or the samples to make a variant pass. If the measurement itself is wrong, stop the loop, fix it, and **restart from a new baseline**; old numbers no longer compare.

## 4. The loop

1. **Hypothesis.** One sentence: "the cost is the repeated parse, so caching the parse tree cuts p95". One change per variant; bundled changes cannot be attributed.
2. **Variant.** Implement it on a branch or copy; leave the baseline untouched.
3. **Measure.** Run the frozen evaluator on the frozen samples, same environment. Several runs for noisy metrics. Failures, timeouts and crashes **stay in the denominator** (a variant that fails 10% of samples does not get a hit rate over the 90% it passed).
4. **Check constraints.** Any hard-constraint violation rejects the variant, whatever the gain.
5. **Record** one ledger row (section 5) and decide: reject, keep as a candidate, or stop.
6. **Next hypothesis** from the evidence, not from the last idea you liked. Stop at the budget, at the target, or when several variants in a row gain nothing (report that the loop is exhausted).

## 5. Ledger: one record per run

```
run | hypothesis | command | versions (code ref, data, model/tool) | result (metric, failures, constraint checks) | decision + reason
```

Keep it append-only, in the repo or the task folder, never edited after the fact. A variant that was rejected stays in the ledger with its reason; that is the evidence the loop was honest and it stops repeated dead ends.

## 6. Promote, encode, confirm

1. Choose the **best admissible** variant: best primary metric among those that met every hard constraint, and whose gain exceeds the measured noise.
2. Encode it: merge it as a normal change with its own tests; keep the benchmark command and samples in the repo so it can be re-run (the CI gate idea lives in `application-performance`).
3. Re-run the **baseline and the winner** together, same session, same environment, on the held-out samples too. Report both numbers.
4. Hand the change to `verification-loop` for evidence of correctness. The gain report is not the completion report.

## 7. Who accepts

The agent's own score, its confidence, or a rerun it configured itself is never acceptance. Acceptance is the frozen evaluator's output, produced by a command the owner can rerun, against samples whose expected results were not produced by the variant. When the evaluator is itself a model judge, use the eval-bench material in the capability-ecosystem repo for pinning, rubric and calibration, and have a human spot-check.

## 8. Money, load and production

Spending money (paid APIs, large model runs, cloud capacity) or touching production data, traffic or databases needs **explicit authorisation from the owner before the first run**, naming the cap. Prefer a local copy, a small sample or a replayed log; never benchmark against live production by default. Stop at the cap and report, do not ask for more mid-loop without a ledger summary.

## Gotchas

- Optimising the sample set instead of the problem (overfitting); keep a held-out part.
- Gaining speed by returning wrong or cached stale answers; correctness is a hard constraint with its own check.
- Dropping failed samples from the metric.
- Changing the metric, sample or evaluator mid-loop and comparing across the change.
- Several ideas bundled into one variant.
- A baseline measured on a warm machine and variants on a cold one (or the reverse).
- Reporting a gain inside the noise.
- Leaving the best variant only as an uncommitted experiment.

## Quick Decision Checklist

- [ ] Objective, metric and direction, hard constraints, independent samples, re-runnable baseline and budget written before any change
- [ ] Baseline run, noise spread known
- [ ] Metric, samples, evaluator and environment frozen; held-out samples set aside
- [ ] One hypothesis per variant; failures stay in the denominator
- [ ] Ledger row for every run, rejected ones included
- [ ] Winner is the best admissible variant with a gain above noise
- [ ] Baseline and winner re-run together; correctness handed to `verification-loop`
- [ ] Money or production use explicitly authorised, with a cap; nothing run beyond it

## Deep references

- [references/ledger-and-noise.md](references/ledger-and-noise.md) - read when setting up the ledger, judging noise or choosing the number of repeats.
- [references/ab-harness-build-rules.md](references/ab-harness-build-rules.md) - read when the target is an agent configuration measured by real agent sessions: scorer selftests, offline rescore, isolation proof, judge validation, reply judge, statistics, vendor gate defects.
- [references/trigger-evals.md](references/trigger-evals.md) - read when editing this skill's description.
- [references/sources.md](references/sources.md) - read for origin, baseline gaps, licence and claims not adopted.
