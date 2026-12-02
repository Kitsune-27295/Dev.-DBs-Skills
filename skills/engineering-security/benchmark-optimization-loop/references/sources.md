# Sources - Benchmark Optimisation Loop

## Origin

- Idea: ticket 32 and the maintainer's clean-room spec sheet entry for `benchmark-optimization-loop` (summarized in own words; the ECC source itself was not read). Ideas used: preconditions before any change, frozen metric/samples/evaluator, one hypothesis per variant, hard-constraint rejection, failures stay in the denominator, per-run record, promote the best admissible variant and re-run baseline and winner, agent self-score is not acceptance, authorise cost and production load. Wording, tables, the noise guidance and the held-out-sample rule are original.
- Neighbors read for boundaries: `application-performance`, `diagnosing-bugs`, `verification-loop`; grader and attempt material lives in the capability-ecosystem repo (packages/eval-bench), not restated.
- No web page was fetched.

## Licence

The source is MIT with no restriction (per the ticket); no text was copied regardless. This skill is covered by this repository's licence.

## Baseline gaps (agent without the skill)

Real requests: (1) "make this 3x faster without losing correctness"; (2) "improve the hit rate of this prompt or pipeline"; (3) "reduce the cost per task". Typical baseline: starts editing before fixing a metric or a baseline, reuses the sample set it tuned on, drops failed samples from the rate, changes the evaluator or samples mid-way, bundles several changes, keeps no run record, declares success from its own estimate, ignores noise, and runs paid or production-touching benchmarks without asking. The skill closes these gaps with preconditions, freezing, a ledger, held-out samples, noise rules and an authorisation rule. Baseline reasoned from request types, not a scored run.

## Claims not adopted

- No numeric speed-up, hit-rate or cost figure is promised.
- Repeat counts (5 to 10 baseline runs) are starting values, not laws.
- Scored trigger and output evals have not been run against a host.

## Reading limits

Own synthesis; nothing verified against an external benchmark.
