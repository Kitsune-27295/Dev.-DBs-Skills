---
name: machine-learning
description: "Use when adding a model to a product, building, reviewing or debugging a machine-learning system or a PyTorch training run: framing the prediction, choosing metrics, data leakage, a run that will not reproduce, loss or memory problems, promotion, serving, drift and rollback. Covers problem framing, data contracts, baselines, training loops, evaluation gates, artifacts, monitoring, PyTorch pitfalls. Not for applications calling a hosted language model (`llm-apps`), judging model-generated text (`ai-evals`), or general test practice (`test-driven-development`)."
---

# Machine Learning

One idea: **start from the decision the prediction changes and its mistake costs; prove every gain against a baseline on data that could have been known at prediction time.**

> **Kind:** procedure, model-invoked. **Role:** ML engineer; launching paid training or shipping a model needs the user's authorization.

## 1. Frame before modelling

Ask whether a rule or heuristic is enough and build it first if so: it is also the baseline and the fallback. Write: the action the prediction changes, who pays for false positives and false negatives, the success metric and guardrails, latency and cost limits, serving mode, human override.

Use only the parts that apply: not every system has labels, online serving, GPUs or A/B tests.

Done when: the user agreed the decision, the metric and the unacceptable mistakes.

## 2. Contract the data

Entity and key; label definition, time and delay; each feature's availability time and point-in-time join; split policy (by time, or by entity group when rows are related); nulls, ranges and units; personal data excluded from artifacts and logs; dataset snapshot id.

Done when: every feature is shown to exist at prediction time, and no entity or near-duplicate crosses splits.

## 3. Baseline, then iterate on errors

One reproducible script: config, seed, data snapshot, code revision, metrics, artifact. Fit preprocessing on the training split only and save it with the model. After each run, group the mistakes and decide: labels, features, threshold, fallback or capacity. Add capacity only when the errors say it can help.

Done when: the baseline and candidate are scored on the same frozen split, with slices.

For a PyTorch loop, data loader, checkpoint or reproducibility problem, read [references/pytorch.md](references/pytorch.md).

## 4. Gate promotion

Declare thresholds before training ends; compare with the baseline and the production model; tune thresholds on validation and touch the test set once; fail on a missing or non-finite metric. Read [references/promotion-and-operation.md](references/promotion-and-operation.md) when writing gates, packaging, serving, rolling out or monitoring.

Done when: the gate script has been seen to fail on a bad candidate.

## 5. Ship behind a boundary

Put inference behind one interface with input validation, timeout, fallback, a feature flag and the model version in every prediction log. Roll out by shadow or canary; name the previous artifact and the switch that returns to it.

Done when: the fallback and rollback were exercised, not only described.

## Gotchas

- A random split over time-ordered or per-user data leaks the future and flatters every metric.
- `nan < threshold` is false, so a naive gate passes a diverged model.
- Accuracy on imbalanced classes hides total failure on the rare class: show the confusion matrix.
- Training preprocessing copied by hand into serving drifts; share the code or test equivalence.
- Delayed feedback is a biased label: the model only sees outcomes for what it allowed.
- Loading a pickle-based model file runs code; load only trusted artifacts.

## Quick Decision Checklist

- [ ] Decision, metric and mistake costs written
- [ ] Availability-time and split leakage checked
- [ ] Baseline beaten on frozen data, slices included
- [ ] Gates fail closed
- [ ] Fallback and rollback exercised
- [ ] Unknowns listed instead of assumed

Sources: [references/sources.md](references/sources.md), read when auditing where a rule came from.
