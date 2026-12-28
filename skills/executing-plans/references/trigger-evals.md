# Trigger evals

## 2026-12-28: foundation, on a real host

Claude Code 2.1.354, `claude-sonnet-5-6`, all 16 active skills and the host's built-ins, user instruction files
excluded, print mode. Runner `scripts/trigger_eval.mjs`, prompts in `evals/triggers.tsv`, written by models that had
not seen the descriptions.

| # | Set | Prompt |
|---|---|---|
| 307 | used for tuning | the plan is in docs/plan.md, go through it and build it |
| 308 | used for tuning | pick up where we left off on the checklist, tasks 4 through 9 still need doing |
| 407 | unseen | docs/rollout-steps.md has everything spelled out, start at step 1 and work down the list |
| 408 | unseen | continua de onde parou naquele roteiro que escrevemos ontem, faltam os itens 4 a 9 |

Whole set, not only this skill: 55 of 68 before tuning the weak descriptions; 39 of 43 on the tuning set after; on
34 unseen prompts, 2 runs, 59 of 68 with 1 false positive. Misses of this skill: #407 (2 of 2 runs); #408 (2 of 2 runs). Both unseen prompts missed in both runs: when the plan is a file or an earlier list, the model opens it instead of loading the skill.

**Output.** Three one-step tasks with objective checks (fix a rounding bug, confirm a claimed fix, review a diff with
planted defects), 3 runs with and 3 without the foundation: no measurable difference, both arms at or near the maximum.
No benefit is shown; longer multi-step work, where these skills are meant to act, was not measured.

Limits: one host and one model, print mode (an interactive session lists more built-in skills and may cut
descriptions), 1 to 2 runs per prompt.
