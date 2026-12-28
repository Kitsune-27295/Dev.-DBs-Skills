# Trigger evals

## 2026-12-28: foundation, on a real host

Claude Code 2.1.354, `claude-sonnet-5-6`, all 16 active skills and the host's built-ins, user instruction files
excluded, print mode. Runner `scripts/trigger_eval.mjs`, prompts in `evals/triggers.tsv`, written by models that had
not seen the descriptions.

| # | Set | Prompt |
|---|---|---|
| 309 | used for tuning | spin up a few helpers to go through these six services at the same time |
| 310 | used for tuning | could you farm out the test writing to another agent while you keep on the api part |
| 409 | unseen | there are six unrelated folders to check for outdated config, can you get a few helpers on it at the same time instead of going one by one |
| 410 | unseen | passa essa pesquisa das bibliotecas de pdf pra outro agente enquanto a gente segue aqui na tela de login |

Whole set, not only this skill: 55 of 68 before tuning the weak descriptions; 39 of 43 on the tuning set after; on
34 unseen prompts, 2 runs, 59 of 68 with 1 false positive. No miss of this skill in the final runs.

**Output.** Three one-step tasks with objective checks (fix a rounding bug, confirm a claimed fix, review a diff with
planted defects), 3 runs with and 3 without the foundation: no measurable difference, both arms at or near the maximum.
No benefit is shown; longer multi-step work, where these skills are meant to act, was not measured.

Limits: one host and one model, print mode (an interactive session lists more built-in skills and may cut
descriptions), 1 to 2 runs per prompt.
