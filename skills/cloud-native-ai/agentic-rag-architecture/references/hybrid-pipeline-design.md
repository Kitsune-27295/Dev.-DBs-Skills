# Hybrid Pipeline Design

Last verified 2026-12-01. Detail for the scorer, the threshold sweep and the metrics. All numbers below are placeholders for your own measurements.

## Contents
- Pipeline shape
- Confidence signals
- Threshold sweep
- Metrics table
- Review and drift

## Pipeline shape

`raw text -> clean -> rules extract (with provenance) -> score -> [at or above threshold: output] / [below: LLM validate or correct -> deterministic check -> output or human review] -> final schema gate`

The final schema gate is deterministic (`validator-input-parser` principles): nothing leaves the pipeline unchecked, whichever path produced it.

## Confidence signals

Combine checks that can be computed from the item itself; avoid a single opaque number.

- Completeness: required fields present.
- Validity: types, ranges, formats, enumerations.
- Consistency: line items sum to the total, dates in order, units agree.
- Specificity: matched by a narrow pattern versus a broad fallback pattern.
- Agreement: two independent rules produce the same value.

Start with a simple rule (for example, the minimum of the check scores, or a count of failed checks) and replace it only if the sweep shows it separating good from bad items poorly.

## Threshold sweep

On the labelled set, for a series of thresholds record: share output directly, errors among directly output items, share escalated. Choose the lowest threshold whose direct-output error rate you can accept, then confirm on a held-out set. Report the curve, not only the chosen point. Repeat after each rule change.

## Metrics table

| Metric | Definition | Use |
|---|---|---|
| Rule coverage | items fully extracted by rules / all items | is the rule set worth maintaining |
| Escalation rate | items sent to the LLM / all items | cost driver; rising means format drift |
| Direct-output error rate | wrong items among directly output / directly output | quality of the gate |
| LLM correction accuracy | correct final items among escalated / escalated | is the LLM step earning its cost |
| Cost per item | rules plus LLM tokens plus human review time | compare with LLM-only and rules-only |

Always compare against two alternatives on the same sample: rules only and LLM only.

## Review and drift

Items the LLM cannot settle go to a human with the source slice, the rule proposal and the LLM note. Sample directly output items on a schedule and label them to catch silent errors. Keep a small regression set of previously failing items and run it on every rule change.
