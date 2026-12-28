# ADR 0005: Measure triggers on a real host, and do not split `skill-creation-workflow`

- Status: accepted (2026-12-28)

## Context

A simulated router, a model asked to pick among the descriptions, scored 90 of 90. The same prompts on Claude Code
loaded the right skill 46 of 60 times, with no wrong skill: the host lets the model answer on its own, and it did.
A simulated router has to choose, so it cannot show this.

## Decision

1. Trigger evals run on a real host with `scripts/trigger_eval.mjs`, over the prompts in `evals/triggers.tsv`, with
   the user's instruction files excluded. It spends model calls, so it is run on a description change, not in CI.
2. Descriptions open with when to use the skill and close with the exclusions. On 24 prompts not seen before,
   2 runs each, this took the loads from 34 to 45 of 48.
3. `skill-creation-workflow` stays one skill. Hosting and security of skills could be its own skill, but the eval
   shows no routing confusion, its body names that work in one short step with references read on demand, and a
   fourth description would cost context in every session. Split it when a baseline shows it failing on that work.

## Limits

One host. 36 prompts written by a model that saw no description, never tuned against: 69 of 72 on Sonnet, 29 of 36
on Haiku, no false positive. The earlier sets were written by the descriptions' editor. A held-out set stops counting
once its misses have been read: write a new one.
