# Harness Change Measurement and the Model-Upgrade Ablation

Source: Philipp Schmid (Google DeepMind), AI Engineer talk "I deleted 90% of my harness (and it got better)", https://www.youtube.com/watch?v=AnUH-wLTizU · read from a pasted transcript, not re-fetched · Last verified 2026-12-07

## Contents
- What the talk reports, and how far to trust it
- Rule: judge a harness change on accuracy and cost together
- Measurement protocol
- Model-upgrade ablation
- What must not be pruned
- Principles the talk supports
- What this file does not own

## What the talk reports, and how far to trust it
A vendor talk about its own models. Every figure below is the speaker's, from his own evaluation, and none was independently verified.

- About 350 tasks (coding, knowledge work, terminal), four harnesses, one model: scores nearly identical; tokens per task lower with a bash-only harness; cost per task about half that of the richer-tool harnesses; cache hit rate higher. Each task was run once, and the speaker says noise is possible. The cache effect is an inference (fewer tool definitions), not a measured cause.
- A stronger model chained more commands per shell call (about 2.2 to 3.7 against 1.3 to 1.8 for a weaker one of the same vendor) and used up to about three times fewer tokens on the same task. The benefit depends on the model: a weaker model chains fewer commands and gains less or nothing.
- Dedicated tools for sub-agents, plans and memory can be replaced by a shell that can call itself and by the file system. A one-inline-script versus read-and-edit-tool example (about 10 turns against 2, about 10 times the tokens) is an illustration, not a measurement.
- Stated limit of bash-only: images need a media tool, since printing a binary file fills the context with bytes.
- "Delete 90%" is the talk's title. It is not a measured number and not a rule; the measured effect is the cost difference at equal score in one single-run evaluation.

Treat the findings as a hypothesis to test in your own harness, with your own model, not as a result to copy.

## Rule: judge a harness change on accuracy and cost together
Accuracy alone hides orchestration cost. Two harnesses with the same score can differ by a factor in tokens, turns and spend. For any change that adds, removes or merges a tool, a rule, a prompt block, a hook or a skill, record both, and keep the cheaper variant only if accuracy holds.

## Measurement protocol
1. **Freeze the task set and the accuracy gate** before running a variant: realistic tasks with a pass or fail check, a size you can afford (the talk used about 350; a handful of tasks supports only "inconclusive"). Freeze model, effort and settings, and change one thing per variant.
2. **Record per task:** tokens (input, output, cache read, cache write), model turns, tool calls, cache-hit share and cost from a dated price table, tagged with the labels of `mode-agent-cost-report.md`. Attribute a task by a stated rule (`breakdowns-and-honest-limits.md`); never present cost per task as a precise fact.
3. **Repeat each task per variant** and read the median and spread, not one run. The talk's single run per task is exactly the weakness to avoid. Run counts, interleaving, noise thresholds and the ledger are owned by `application-performance` (`references/ledger-and-noise.md`); the attempt math is in the capability-ecosystem repo (packages/eval-bench). Do not restate them.
4. **Compare variants on the same model:** the current harness, the harness with the candidate tool, rule or block removed, and where relevant a minimal one (a shell and the file system). Count first-turn tokens too (`tool-definition-context-economy.md`).
5. **Decide:** keep the variant that holds the accuracy gate at the lowest cost per task. If accuracy drops on any guarded path, or the cases are too few to show it, the verdict is "inconclusive", and the existing harness stays.
6. **Report** the table, the number of runs, the model and version, and what was not measured.

## Model-upgrade ablation
When the model changes, re-test the harness; it was tuned for the old model. The method for skills and instruction files is the off-switch test in `skill-creation-workflow` (`references/skill-admission-and-baseline-first.md`, section "Retiring instructions: the off-switch test"). Do not copy it here. This file adds the same discipline for the rest of the harness:
- Run the protocol above once per candidate: remove one tool, hook, rule or prompt block, run the frozen task set on the new model, compare accuracy and cost per task against the unchanged harness.
- Delete only what does not pay, and only after the check in the next section. A tool that is merely unused on the task set may still be needed on a rare path.
- Re-run when the next model arrives. Consolidation helps only to the degree the model can chain actions: re-measure on the model you actually route to, including the cheaper tiers, since a weaker model may need the finer tools.

## What must not be pruned
A free shell removes the places where a guard, an audit or a typed schema sits. The talk itself names this as the reason it expects a move towards typed code and structured tool outputs. So:
- Pushes, migrations, secret access, deploys and other destructive or multi-tenant actions stay behind permissions and hooks (deny and ask rules, `PreToolUse` checks), not behind prose and not behind an unguarded shell. Where each control acts: `ops-safety` and `references/harness-guides-sensors-and-steering.md`; permission order: `agent-rules-authoring`.
- A tool kept so that a call can be audited, redacted or schema-checked is not redundant even when the shell could do the same job.
- A removal that a sensor cannot catch is not tested by an accuracy gate; seed a known failure first.

## Principles the talk supports
Each is a design lean to test with the protocol, not a rule.
- Give the model a computer (shell, files) before a toolbox; do not add a tool for sub-agents, plans or memory where the file system and the CLI itself do the job.
- For a strong model, one consolidated action per turn can replace several single-step calls; batching and Code Mode are owned by `model-effort-routing` (`references/code-mode-and-tool-call-batching.md`).
- Keep a structured tool where an audit, a guard or a binary or media input requires it.

## What this file does not own
Benchmark loops, ledger and noise rules: `application-performance`. Cost report mechanics and labels: `references/mode-agent-cost-report.md`. Retiring skills and instruction files: `skill-creation-workflow`. Model and effort routing and Code Mode: `model-effort-routing`. Tool definition wording: `references/tool-definition-context-economy.md`.
