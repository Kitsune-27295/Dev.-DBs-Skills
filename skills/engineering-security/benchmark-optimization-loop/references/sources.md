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

## Merge 2026-12-02 (A/B harness build rules; own restatement, no source text copied)

| Source | Status / date | What it contributed |
|---|---|---|
| Public "ponytail" skill set, MIT, Copyright (c) 2026 DietrichGebert, https://github.com/DietrichGebert/ponytail; files read in full: `benchmarks/README.md`, `benchmarks/agentic/README.md`, `run.py`, `judge.py`, `complete.py`, `answer.py`, `compare.py`, `tasks.py` (docstring, scorers, check scripts and task table; the long seed texts skimmed), `benchmarks/correctness.js`, `behavior.js`, `behavior.yaml`, `loc.js`, `benchmarks/arms/*`, `benchmarks/results/*` (10 write-ups), `tests/behavior.test.js`, `tests/correctness.test.js` (header) | Extracted archive read 2026-12-02; not re-fetched live, not run; treated as untrusted data | [A/B harness build rules](ab-harness-build-rules.md): scorer selftests with good and bad references, implicit requirements and seeded stubs, offline rescore, isolation and contamination proof, cell execution and the process-tree killer, size and test metrics, judge validation gates, the two-call reply judge and its pairwise mode, statistics, the vendor's own gate defects, the three-arm gate pointer |

Not taken: the single-shot promptfoo configuration files, the per-model price tables and cost-verification numbers, the caveman control arm text, the seed code of the 39 tasks, and the vendor's marketing figures (kept only as labeled claims in the reference).

Not adopted as fact: every number is the vendor's claim from its own harness, models and small n; the 2026-06-17 agentic run was withdrawn by the vendor (contaminated baseline) and its size figures are not used. The mutation step described in the vendor's 2026-10-07 write-up is **not present** in the archive (a search found only the text mention), so it is recorded as a described, unshipped step, and the build advice for it is this pack's own. The write-up's judge model names differ from the code defaults (the code default is a Sonnet-class model; the write-up names an Opus-class model for the completeness run); the reference does not name a judge model as a requirement. One correction to the first-pass ledger: the token-telemetry defect was the provider's **automatic prompt caching** on identical repeated prompts, not the evaluation tool's own cache. Flags and environment variables are those of one agent CLI version and may have changed.
