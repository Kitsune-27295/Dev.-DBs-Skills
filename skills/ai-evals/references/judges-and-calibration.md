# Judges and calibration

Read in step 6 of `SKILL.md`: before you write an LLM judge, when you decide whether to trust its score, or when its numbers move. Compute every metric here with `scripts/eval_stats.py`.

## Contents
- 1. Code, ready-made judge or custom judge
- 2. Judge shapes
- 3. Prompt skeleton
- 4. Verdict contract and parsing
- 5. Calibration protocol
- 6. TPR, TNR and the correction
- 7. Small samples
- 8. Known biases
- 9. Cost and versioning
- 10. Validating code checks, scoped routing, and subject-model comparison

## 1. Code, ready-made judge or custom judge

Pick the simplest evaluator that applies the requirement reliably: code when you can check the answer directly (run the SQL, compare a label), a ready-made template for generic requirements (correctness, tool selection), a custom rubric for your own rules. Build a judge only after trained reviewers agree on a tested rubric. High-stakes calls stay with people, and someone keeps spot-checking verdicts after launch.

## 2. Judge shapes

**Pointwise:** one response, one verdict. **Pairwise:** two responses, which is better (good for comparing prompt versions and for subjective quality). **Reference-guided:** also give a known good answer (helps with facts the judge may not know). Models handle categories better than numbers, so prefer pass or fail over a score.

## 3. Prompt skeleton

Six parts, the last four taken from your rubric so reviewers and judge apply the same rules:

1. A role line: you evaluate responses of this app.
2. A short description of the app, for context.
3. **One** failure mode and its definition. A catch-all like "is unhelpful" is many failure modes and will be judged inconsistently.
4. Explicit pass and fail criteria, the rubric's edge-case rulings, and an instruction to ignore every other kind of problem.
5. Reasoning first, then the verdict (it can improve the verdict, and you can read it when the judge is wrong).
6. Examples of passing and failing traces, borderline ones included, taken only from the training split.

Feed the judge only the slice it needs (for "assumed the device", the first messages, not the system prompt or retrieved chunks); extra context can make it worse. Treat the prompt like code: version it, change one thing at a time, keep old versions.

## 4. Verdict contract and parsing

Ask for JSON only: `{"reasoning": "<one to three sentences>", "judgment": "PASS" or "FAIL"}`. Parse defensively (`parse_verdict` in the script): first JSON object with a judgment or verdict, then a phrase like "judgment: PASS", then a lone label, else ERROR. Count ERROR as a wrong verdict in TPR and TNR and report the number of judge errors; a judge that cannot answer in the contract is not ready.

**Forced tool-call verdicts:** a judge made to answer through a tool call with a binary field (a `submit_judgment` tool) is easy to parse but often has no place to reason before the verdict, which drops step 5 of the skeleton. Put a `reasoning` string before the verdict in the tool schema, and read a sample to confirm it is filled. Otherwise treat the judge as unvalidated until step 5 of the calibration protocol passes. (Seen in the scorers of `braintrust-coding-agent-plugins` at `34b28be`, `scorers.py`; second-hand reading.)

## 5. Calibration protocol

1. Label about 100 to 200 traces by hand with a decent number of both passes and fails (a rare failure may need more examples than real traffic would give).
2. Split randomly into train (few-shot examples only), dev and test. `eval_stats.py split` does this per label so both labels appear in every split.
3. Run the judge on dev, read every disagreement with the judge's reasoning, fix the prompt or the label, rerun. Change one thing at a time.
4. When dev is good, run test **once**. If it holds, the judge generalizes; if not, you overfit the dev examples. A case used to revise the prompt is no longer a clean test.
5. Spot-check again after launch and whenever the judge model or prompt changes.

- **Give the judge the domain facts its rule depends on.** Read its reasoning also where the verdict matches the label: a right verdict reasoned from invented facts will be wrong on the next case.
- **Delimit the judged text as data.** It can carry instructions, and ordinary words in it or in the judge's prose ("did not fail") fool a parser that falls back to searching for PASS or FAIL.
- Parse types strictly: the string "false" is truthy, and an empty list of claims is not a grounded answer.

## 6. TPR, TNR and the correction

`python <skill-dir>/scripts/eval_stats.py judge --csv test.csv --human human --judge judge` returns:

- **TPR** (positive class PASS): of the traces humans passed, the share the judge passed.
- **TNR**: of the traces humans failed, the share the judge failed.

Need both. A judge that always says PASS has TPR 1 and TNR 0; either number near 0.5 is a coin flip; roughly 0.9 each may be good enough, and the numbers move a little between runs. Read them as costs: a missed failure ships a wrong answer, a false alarm wastes a reviewer's time; decide which you can afford (for a safety check you usually accept false alarms; a judge that flags too many good answers gets ignored).

To report an honest pass rate on production traffic, correct the observed rate for the judge's errors: `corrected = (observed + TNR - 1) / (TPR + TNR - 1)` (Rogan-Gladen), valid only when TPR + TNR is above 1. Example: observed 0.80, TPR 0.89, TNR 0.87 gives about 0.88. The `bootstrap_corrected_pass_rate` function resamples both the labeled test set and the production verdicts for an interval and reports how many resamples it had to drop.

## 7. Prevalence and small samples

**Prevalence:** a judge's precision depends on how common the failure really is. A test set built with 25 percent failures overstates precision for production, where the failure may be 2 or 5 percent. Using the same recall and false-positive rate, report the share of flags that are real at your **expected production rate** (positive predictive value = recall x prevalence / (recall x prevalence + false-positive rate x (1 - prevalence))). Example: recall 0.60 and false-positive rate 0.10 give a precision of about 0.11 at 2 percent prevalence and about 0.24 at 5 percent: most flags would be false alarms. Estimate real prevalence from a random sample of labeled production traces.

**Small samples:** with 22 human-failed traces in the test set, catching 20 of them still leaves a wide interval on the true catch rate (with 10 failures and 9 caught it could be anywhere from about 60 to 98 percent). Report an interval (`eval_stats.py rate` gives a Wilson interval for a proportion) and do not tune against a few borderline items.

## 8. Known biases

- **Position bias** in pairwise judging: judge each pair in both orders and count only verdicts that agree (one study found a strong model gave the same verdict only about 65 percent of the time after a swap).
- **Verbosity bias**: judges favor longer answers; tell the judge to penalize needless length and test with a pair that says the same thing at two lengths.
- **Self-preference**: prefer a judge from a different model family than the app.
- **Confidence bias**: a confident, specific-sounding answer passes even when it assumed a fact; look for this pattern in the disagreements.
- **Numbers**: judges miss rules that depend on arithmetic (an order that is 40 days old); give them the computed value or use code.
- A small judge trained on a large model's verdicts inherits its biases; check it against human labels as well.

- **A forced choice needs a tie.** Without one, a judge on two equal answers shows only its position habit, and that habit can hide a length bias: probe each separately.
- Some model APIs drop a temperature setting silently; repeat runs instead of assuming determinism.

## 9. Cost and versioning

Compare subject models only under one judge model, cache each verdict by a hash of the case, the output, the judge prompt version and the judge model, and run the judge without tools.

Start with the most capable model, align it, then try cheaper ones and measure what you lose. Judging usually happens after the fact, so it may use a slower model than the app. Pin the judge model version and prompt version and store both next to every score; if either changes, scores stop being comparable. Name each metric after your own rubric, not after a tool's preset ("faithfulness" differs between tools).

## 10. Validating code checks, scoped routing, and subject-model comparison

- **Validate deterministic code checks against human labels:** regex/heuristic checks can still misclassify edge cases; compare automated code checks against labeled samples (`eval_stats.py judge` / `kappa`) before making them hard CI blockers.
- **CLI prevalence & swap checks:** compute Rogan-Gladen corrected pass rates with bootstrap CIs via `python <skill-dir>/scripts/eval_stats.py corrected --cal-csv cal.csv --eval-csv prod.csv --human human --judge judge`, and measure A/B pairwise order consistency via `python <skill-dir>/scripts/eval_stats.py swap --csv pairs.csv --ab pick_ab --ba pick_ba`.
- **Scoped judge routing on live traffic:** gate domain-specific judges so they run only on matching traffic (e.g., device-specific rubric on device queries); evaluating out-of-domain requests wastes calls and distorts pass rates.
- **Multi-subject-model comparison:** run candidate app models side-by-side on the same suite and compare per-rubric failure rates alongside p50/p95 latency and token cost before switching models.
