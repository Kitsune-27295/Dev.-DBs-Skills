---
name: ai-evals
description: "Use before answering any question about how well an AI feature, chatbot, assistant or RAG pipeline answers, even a short one: how often it is wrong and why, whether a prompt or model change made it better or worse, stopping a release when its answers regress, people disagreeing when they rate answers, or trusting a model that grades them. Builds the evaluation loop: traces, error analysis, rubric and agreement, eval suite, component checks, calibrated judge, CI and production gates. Not for performance benchmarking, or evals of a skill (`skill-creation-workflow`)."
---

# AI Evals

One idea: **an eval is a measurement of your own app's failures, so start by reading real traces, turn what you find into a rubric, automate only what a person can already apply consistently, and prove each automated judge against human labels before you trust its score.**

> **Kind:** procedure, model-invoked. **Role:** investigator, then verifier of the app's real output; a judge runs in a fresh context.
> **Not here:** measuring speed or throughput; whether a skill triggers or beats no skill (`skill-creation-workflow`).

## Use cases

| Task or symptom | Go to |
|---|---|
| "How do I evaluate this bot / RAG / agent?" | Steps 1 to 4 |
| "Why is it giving wrong answers?" | Step 2 (error analysis) |
| "Fine in the playground, wrong inside our app" / "tools are skipped" | Step 2, then the agent stack layer audit |
| "Write a rubric / do two reviewers agree?" | Step 3 and the rubrics reference |
| "Build or trust an LLM judge" | Step 6 and the judges reference |
| "Is retrieval or the prompt at fault?" / "check the tool calls" | Step 5 and the components reference |
| "Did my prompt change help? Gate the release" | Steps 4, 7 and 8 |

## Shared rules (stated once)

- A number needs its interval: a small sample makes a change look more certain than it is. Compute it with `python <skill-dir>/scripts/eval_stats.py` (`<skill-dir>` is this folder; run `--selftest` first), never by eye.
- Run each case more than once (3 to 5 runs is a starting point): outputs vary even at temperature zero.
- Humans own the definition of good; code and judges apply it at scale; a person keeps reading traces.
- Every number comes with what produced it: prompt version, model snapshot, rubric version, judge version, commit.

## 1. Decide what to measure and with what

1. Name the hard limits before building (latency, cost, output format) and what success means for the business.
2. Pick the **simplest evaluator that can apply the requirement reliably**: code check, then reference-based comparison, then a judge calibrated on your rubric, then people. A clear right answer (a SQL result, a label) is code; subjective quality needs people or a judge proven against people; an agent is judged on the end state first, then on efficiency.
3. Default to binary pass or fail per failure mode, not a 1-to-5 score.

Done when: each requirement has its evaluator type and its pass or fail definition.

## 2. Collect traces and do error analysis

1. Get realistic questions: real logs first, then other channels, then synthetic ones built from a few dimensions (topic, persona), some deliberately hard and written the way people type.
2. Run them and **save the full trace** (question, everything the model saw including system prompt and retrieved chunks, tool calls, answer). Without the trace you cannot tell retrieval from prompt from model.
3. **Open coding:** read one trace at a time and write a short plain note, or PASS. Do not fix anything yet; mark "unresolved" rather than guess. Separate the failure (what went wrong) from the cause (check the trace first).
4. **Axial coding:** group the notes into failure modes and count them. Check the list against the generic categories (judgment, groundedness, execution, completion, propagation) without forcing a fit.
5. Rank by frequency over all traces (passes included) and by harm. About 100 traces is a good start; work in rounds of 50 until new traces stop adding new failure kinds.

Schemas, sampling and worked notes: [references/error-analysis-and-rubrics.md](references/error-analysis-and-rubrics.md) (read in steps 2 and 3). When the traces show the bare model answering correctly but the app failing (wrapper layers, memory, tool enforcement, hidden repair passes, transport): [references/agent-stack-layer-audit.md](references/agent-stack-layer-audit.md) (read before blaming the model).

Done when: the read traces each carry a note or PASS, and the failure modes are counted.

## 3. Write the rubric and test it

One entry per failure mode: name, a one-sentence definition observable in the trace, pass and fail conditions, edge cases, at least two examples per label including borderline ones, an ignore list, a version and a changelog. Have two people label the same 10 to 20 traces independently, then compute raw agreement **and** kappa (`eval_stats.py kappa`): above 0.6 is usually acceptable, above 0.8 strong. Low agreement means the rubric is unclear: read every disagreement, add the rule or example, bump the version, relabel on a fresh batch. If people cannot agree, a judge will only automate the confusion.

Done when: two people labeled the same traces and the agreement, kappa and rubric version are recorded.

## 4. Build the eval suite

A case is a request, the context it depends on, the expected outcome and where it came from; a case whose expected outcome you cannot write exposes an undecided requirement. Keep a case only if it covers a meaningful situation, guards a regression or clarifies a boundary, and never delete one because you fixed it. Start as a spreadsheet: one pass or fail column per failure mode, saved as the baseline. Compare versions on **the exact same cases**; count only the items that flipped (`eval_stats.py mcnemar`). Report easy and hard cases separately. For repeated runs use pass@k (at least one of k passes) when one success is enough and pass^k (all k pass) when every user needs it to work.

Done when: the baseline results for every case are saved with the prompt and model versions.

## 5. Evaluate the pieces

Check the pipeline stage by stage so a failure points at a component: retrieval (hit rate, recall, precision, MRR on questions labeled with their right chunks), groundedness (split the answer into claims, check each against the retrieved text), tool calls (right tool, right arguments, no invented tool, end state in the system of record, no false success claim) and trajectory (required steps happened, in order, with data carried correctly). Keep the **outcome check and the process check separate**: a run can get the right end state by breaking the policy. Give each evaluator only the slice of the trace it needs. Details: [references/components-and-agents.md](references/components-and-agents.md) (read in step 5 and for multi-turn or multi-agent systems).

Done when: each failure is attributed to a component, with outcome and process scored apart.

## 6. Build a judge you can trust

A judge is a separate model call that checks **one failure mode** on the smallest slice of the trace, writes its reasoning before a binary verdict, and is built from your rubric. Label 100 to 200 traces by hand with both labels well represented, split them into train, dev and test, iterate on dev, run test **once**, and report TPR and TNR (both; either near 50 percent is a coin flip). Read every disagreement: sometimes the judge is right and the label is wrong. Pin the judge's model and prompt version and store them beside every score. Guard against position bias (judge pairs in both orders), length bias and same-family favoritism. Prompt skeleton, verdict contract, parsing, correction formula and biases: [references/judges-and-calibration.md](references/judges-and-calibration.md) (read in step 6).

Done when: TPR and TNR on the unseen test split, with intervals and judge version, are recorded.

## 7. Production and CI

- After release, label real traces with the same failure modes and track the rates; sample 1 to 10 percent of high-volume traffic (more until the judge is validated) and always read judge-flagged, thumbs-down, outlier and random traces. Track escalation to a human, error rate, cost, tokens and latency.
- Record with each result the hashes of the prompt and eval set and the model id, and fail the release gate (or whatever check relies on that run) when the current ones differ, so a change cannot ship on an old run.
- A guardrail runs on every live request; measure it as a classifier (bad let through, good blocked) and put adversarial inputs in the suite.
- In CI run a small purpose-built set (about 100 cases: core features, past bugs, edge cases) with code checks; run the judge suite nightly or before release. **Gate each important check on its own** (`eval_stats.py gate`): a suite average can pass while a check keeps failing.

Done when: the CI gate was seen to fail on a case that should fail it.

## 8. Improve one change at a time

Find the pattern in the reviewers' and judges' explanations, state the change as a hypothesis, test it on the same cases with the same evaluators and models, include **capability cases** (what you want to fix) and **known-good cases** (what must not break), and fix the pass bar before looking at results. Read the answers that changed. Choose the fix by layer: data and retrieval first, then prompt, then tools and workflow, then model, last sampling settings. Cases that start as capability evals become regression evals. Procedure and production detail: [references/production-ci-and-improvement.md](references/production-ci-and-improvement.md) (read in steps 7 and 8).

Done when: fixed, broken and unchanged cases are counted against the bar set beforehand.

## Gotchas

- Raw agreement looks high when most traces pass; kappa corrects for chance.
- A judge that says PASS to everything has a perfect TPR and a TNR of zero.
- A test set with many failures overstates a judge's precision for production: recompute it at the real failure rate (judges reference, section 7).
- Reusing the traces you tuned the judge on as the test set measures nothing.
- Metric names are not standard (faithfulness differs between tools): name metrics after your own rubric.
- Synthetic questions are cleaner and more polite than real ones: steer them with real examples.
- A change to the judge model or prompt makes scores incomparable: 90 then 92 percent may only mean the judge changed.

## Quick Decision Checklist

- [ ] Are full traces saved, and have I read real ones before writing any metric?
- [ ] Is each failure mode defined in a rubric with examples, a version and a kappa from two reviewers?
- [ ] Could code replace this judge? If not, is the judge for one failure mode, binary, with reasoning first?
- [ ] Did I report TPR and TNR on a held-out test set, with an interval?
- [ ] Are outcome and process checked separately, and the run repeated?
- [ ] Does each important check have its own CI gate, and are model, prompt and rubric versions stored?

## Mistakes to Catch

- Writing metrics before reading traces, so you measure what is easy.
- A single "is it good" judge instead of one judge per failure mode.
- Averaging into one suite score and hiding a failing check.
- Testing only the failures a change targets, not the cases that already worked.
- Treating a scripted or synthetic result as evidence of real model behavior.

## Deep references

- [references/error-analysis-and-rubrics.md](references/error-analysis-and-rubrics.md): trace and test-question schemas, open and axial coding, sampling, rubric entry template, kappa and versioning. Read in steps 2 and 3.
- [references/judges-and-calibration.md](references/judges-and-calibration.md): judge prompt skeleton, verdict contract, parser, split, TPR and TNR, correction formula, biases, cost. Read in step 6.
- [references/agent-stack-layer-audit.md](references/agent-stack-layer-audit.md): twelve layers around the model, failure patterns, code-first fix order, severity. Read in step 2 when the wrapper, not the model, looks at fault.
- [references/components-and-agents.md](references/components-and-agents.md): retrieval metrics, groundedness, tool and trajectory checks, multi-turn and multi-agent, pass@k. Read in step 5.
- [references/production-ci-and-improvement.md](references/production-ci-and-improvement.md): sampling, review mix, guardrails, CI gates, the improvement loop. Read in steps 7 and 8.
- [references/sources.md](references/sources.md): sources, licences, what was and was not adopted. Read before reusing any text. Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss prompts. Read when editing the description.
- `scripts/eval_stats.py`: kappa, McNemar, Wilson, TPR and TNR, bootstrap correction, pass@k, verdict parser, CI gate, stratified split. Run it, do not read it; `--selftest` first.
