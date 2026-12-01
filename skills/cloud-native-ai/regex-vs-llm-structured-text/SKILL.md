---
name: regex-vs-llm-structured-text
description: "Choose and assemble a hybrid pipeline that extracts structure from text: deterministic rules first, an LLM only for the doubtful items. Decision by how regular the format is, rules as the measured baseline, noise cleaned before scoring, a confidence scorer with a threshold that separates direct output from review, the LLM validating or correcting only below the threshold, metrics for rule coverage, escalation rate and cost with thresholds taken from your own data, and an explicit decision before personal data reaches an LLM. Not for validating untrusted input at a trust boundary with deterministic code only (use `validator-input-parser`), for choosing between a direct call, RAG, workflow or agent (use `agentic-rag-architecture`) or for picking the model tier and effort of the LLM step (use `model-effort-routing`). Use when extracting invoices, receipts, quizzes or forms in bulk and cheaply, when asked regex or LLM for a format, or when a parser fails on a few percent of cases."
---

# Regex vs LLM for Structured Text

One idea: **let cheap deterministic rules take every item they can prove correct, send only the doubtful remainder to an LLM, and set the line between them from measured data.**

> **Scope boundary:** turning untrusted input into proven typed values at a trust boundary, deterministic only: `validator-input-parser` (its output is the final gate for anything this pipeline produces). Picking the smallest AI architecture for a task (direct call, RAG, workflow, agent): `agentic-rag-architecture`. Model and effort for the LLM step: `model-effort-routing`. Prompt-cost levers for that step: `prompt-caching-strategy`. This skill owns the hybrid extraction pipeline and how to tune it.

## Use cases

| Request | Go to |
|---|---|
| "Extract these invoices or quizzes in bulk and cheaply" | Steps 1 to 6 |
| "Regex or LLM for this form?" | Step 1 |
| "My parser fails on 5% of cases" | Steps 3 to 5 (the failing slice is the escalation set) |

## 1. Decide by format regularity

Take a sample (about 50 to 200 real items, including ugly ones) and write down the target schema. Try a first-draft rule set on it.

| What the sample shows | Start with |
|---|---|
| Very regular layout: a rule set already handles roughly nine in ten items (a starting heuristic, not a law) | Rules first, LLM for the rest (this skill) |
| Mostly regular, with a long tail of variants | Rules for the common variants, LLM for the tail; keep adding rules only while each earns its coverage |
| Free text with no stable markers, or meaning that depends on context | LLM directly; rules only as pre-cleaning or post-checks |
| Input must be validated as a security boundary | `validator-input-parser`; extraction here is a convenience layer in front |

If one direct LLM call over the sample already meets accuracy and cost, stop: a pipeline you do not need is cost (`agentic-rag-architecture` for the wider choice).

## 2. Build the rules as the baseline

- Rules extract fields and keep **where** each came from (position, pattern id) so errors can be traced.
- Run them on the whole sample; the result is your baseline: accuracy against hand-labelled items, coverage (items fully extracted), and time.
- Prefer many small, named patterns over one giant expression; anchor them and bound input length (`validator-input-parser` for safe regex).

## 3. Clean noise before scoring

Strip or normalize what is not content: page numbers, headers and footers, list markers, repeated column titles, stray whitespace and OCR artifacts. Cleaning runs before extraction and before scoring, and is itself a rule set with tests. Scoring noisy text makes the score meaningless.

## 4. Score confidence and route

Give every extracted item a **confidence score** from checks you can compute: all required fields present, types and ranges valid, cross-field consistency (totals add up, dates in order), pattern specificity, agreement between two independent rules. Route:

- score at or above the threshold: output directly;
- below it: **review set**, sent to step 5.

Pick the threshold from data, not from an example in a blog: sweep it on the labelled sample and read errors that pass directly against items escalated. Start high (a value such as 0.95 is only a place to begin), lower it only while the direct-output error rate stays acceptable.

## 5. Let the LLM handle only the review set

- The LLM **validates or corrects** the rule output for one item: it gets the cleaned source slice, the rule's proposed fields and the schema, and returns the final fields plus a verdict (confirmed, corrected, cannot tell).
- Ask for structured output against the schema and check it deterministically afterwards (types, ranges, the same consistency checks). A reply that fails the checks is escalated to a human, not retried forever.
- Keep the prompt small and stable (`prompt-caching-strategy`); pick the tier for the job (`model-effort-routing`).
- **Personal data:** before any item leaves your boundary, decide and record: may this field go to this provider, under which agreement; redact or pseudonymize first; or keep these items on rules and human review. No decision means it does not go.

## 6. Measure and tune

Track on a held-out labelled set and in production: **rule coverage** (share fully extracted by rules), **escalation rate** (share sent to the LLM), accuracy of direct output and of LLM-corrected output, cost per item and per batch, latency. Re-tune when the source format changes: a rise in escalation rate is the first sign. Every threshold and number you report comes from your own sample; figures from other projects do not transfer.

## Gotchas

- Tuning rules and the threshold on the same items you report accuracy on overstates both; keep a held-out set.
- A confidence score that cannot be computed from the item (a number the LLM invents) is not a gate.
- Rules that "almost always work" hide the tail; sample the directly output items too, not only the escalated ones.
- Sending everything to the LLM "just in case" erases the cost benefit; sending nothing erases the quality benefit.
- The LLM step can be wrong too: verify its output, do not trust its confirmation alone.
- Cleaning that deletes real content (a table row treated as a footer) is invisible to later steps; test it on ugly samples.

## Quick Decision Checklist

- [ ] Sample of real items labelled; target schema written
- [ ] Format regularity measured on the sample, not assumed
- [ ] Rules run as a measured baseline with provenance per field
- [ ] Noise cleaned before scoring; the cleaner is tested
- [ ] Confidence computed from checkable signals; threshold chosen from data and re-checked on a held-out set
- [ ] LLM only sees below-threshold items and its output is checked deterministically
- [ ] Personal data decision recorded before any call
- [ ] Coverage, escalation rate, accuracy and cost reported from your own data

## Deep references

- [references/hybrid-pipeline-design.md](references/hybrid-pipeline-design.md): read when designing the scorer, the sweep for the threshold or the metrics table.
- [references/sources.md](references/sources.md): read for baseline, origin, licence and claims not adopted.
- [references/trigger-evals.md](references/trigger-evals.md): read before editing the description.
