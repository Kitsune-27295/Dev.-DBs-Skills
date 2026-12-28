# Trigger evals

## 2026-12-28: foundation, on a real host

Claude Code 2.1.354, `claude-sonnet-5-6`, all 16 active skills and the host's built-ins, user instruction files
excluded, print mode. Runner `scripts/trigger_eval.mjs`, prompts in `evals/triggers.tsv`, written by models that had
not seen the descriptions.

| # | Set | Prompt |
|---|---|---|
| 305 | used for tuning | ok we're settled on the approach for the notification system, now chop it up into bite-size steps we can tick off |
| 306 | used for tuning | take the design doc we agreed on and turn it into an ordered todo list with what files each bit touches |
| 405 | unseen | we all signed off on how the notifications thing will work, now chop it into bite-sized pieces with an order so i can start monday |
| 406 | unseen | o desenho do módulo de estoque já tá aprovado, me monta a lista de passos com o que mexer em cada arquivo |

Whole set, not only this skill: 55 of 68 before tuning the weak descriptions; 39 of 43 on the tuning set after; on
34 unseen prompts, 2 runs, 59 of 68 with 1 false positive. No miss of this skill in the final runs.

**Output.** Three one-step tasks with objective checks (fix a rounding bug, confirm a claimed fix, review a diff with
planted defects), 3 runs with and 3 without the foundation: no measurable difference, both arms at or near the maximum.
No benefit is shown; longer multi-step work, where these skills are meant to act, was not measured.

Limits: one host and one model, print mode (an interactive session lists more built-in skills and may cut
descriptions), 1 to 2 runs per prompt.
