---
name: llm-apps
description: "Use when building or cutting the cost of an application that calls a language model: the bill is too high, choosing which model handles what, budgets and spend caps, prompt caching, retries, token or context estimates, totalling usage logs, parsing documents with regex versus a model, improving a draft prompt, or offering a shorter or deeper answer. Covers model routing, cost accounting, caching, batch processing, hybrid extraction, confidence checks, prompt diagnosis, response depth. Not for evaluating output quality (`ai-evals`), agent harness setup (`agent-harnesses`), training models (`machine-learning`), or provider SDK reference."
---

# LLM Applications

One idea: **measure tokens, quality and failures per completed task first; then spend the model only where cheaper, deterministic means demonstrably fail.**

> **Kind:** procedure, model-invoked. **Role:** application engineer; changes are proposed with their measured effect, and paid runs wait for approval.

## 1. Fix the baseline

Record on real traffic or a sample: calls per task, input, output, cache-write and cache-read tokens, latency, retries, failures, and a quality check that can fail (`ai-evals`). Take counts from the provider's usage fields and token-counting endpoint; words x 1.3 or characters / 4 are only rough estimates. Take prices from the provider's current price page, never from memory or an old table.

Done when: cost per completed task and the quality bar are written down, or the report says they are estimates.

## 2. Cut cost in this order

1. Do not call: deterministic code, a lookup or a cached result.
2. Send less: trim history, tool schemas, tool results and unused documents.
3. Cache the stable prefix.
4. Batch work that can wait.
5. Lower reasoning effort or output length where the check still passes.
6. Route to a smaller model, only with an eval on the routed class.

Read [references/cost-and-caching.md](references/cost-and-caching.md) when implementing caching, routing, budgets, retries or a usage report.

Done when: each change has its before and after cost and quality, or is marked unmeasured.

## 3. Guard spend and failure

- Enforce the budget before the call using the worst case (input plus the output cap), reserve it atomically when calls run concurrently, then settle with actual usage.
- Retry only transient errors (connection, rate limit, server overload), bounded, honouring `retry-after`. Know what the SDK already retries so attempts do not multiply.
- Check the stop reason before reading content: truncation, refusal and tool use are different outcomes.
- Model output is untrusted input: validate against a schema before acting.

Done when: a test or dry run shows the cap refusing a call and a permanent error not being retried.

## 4. Extract structured text

Consistent, repeating format: parser first, model only for flagged items. Free-form or highly variable: model with a schema. Read [references/extraction-and-prompts.md](references/extraction-and-prompts.md) when building a parser-plus-model pipeline, or for steps 5 and 6.

Done when: parsed count is reconciled with an independent count of expected items.

## 5. Improve a draft prompt

Advisory: return a diagnosis and a ready prompt, do not perform the task. State goal, context, inputs, constraints, out of scope, output format and the check of success. Ask at most three questions, only for gaps that change the result. Reply in the user's language.

Done when: the user has a self-contained prompt and each added item has a reason.

## 6. Offer response depth, only on request

If the user asks to choose length or budget, offer short, moderate, detailed and exhaustive, then keep the choice for the session. If they already named one, just answer at it. Do not quote a token estimate as precise.

Done when: the answer matches the chosen depth.

## Gotchas

- A prompt cache is a prefix match: a timestamp, request id, reordered JSON keys or a changed tool list invalidates everything after it. Zero cache-read tokens on repeats means this.
- Prefixes below the model's minimum size are silently not cached.
- Switching model or provider mid-conversation starts a cold cache, so routing inside one conversation can cost more.
- Cumulative usage snapshots summed row by row multiply-count: take the last row per session.
- A regex with dot-matches-newline can swallow a broken record and give it the next record's answer, with no error.
- A cheaper call that needs more retries or turns is not cheaper.

## Quick Decision Checklist

- [ ] Baseline cost and a quality check exist
- [ ] Prices and limits read today, not remembered
- [ ] Budget enforced before the call; retries bounded
- [ ] Cache hits verified in usage fields
- [ ] Extraction count reconciled
- [ ] Paid runs approved by the user

Sources: [references/sources.md](references/sources.md), read when auditing where a rule came from.
