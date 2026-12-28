# Trigger evals

## 2026-12-28: foundation, on a real host

Claude Code 2.1.354, `claude-sonnet-5-6`, all 16 active skills and the host's built-ins, user instruction files
excluded, print mode. Runner `scripts/trigger_eval.mjs`, prompts in `evals/triggers.tsv`, written by models that had
not seen the descriptions.

| # | Set | Prompt |
|---|---|---|
| 303 | used for tuning | users keep asking for a way to pause their subscription, help me figure out how that should behave before we touch any code |
| 304 | used for tuning | thinking of changing what happens when someone deletes a project. soft delete? grace period? let's hash it out first |
| 403 | unseen | customers keep asking to pause their subscription. not sure what should happen to invoices and access while paused, help me figure that out before we touch anything |
| 404 | unseen | quero deixar o usuário desfazer a exclusão de um projeto, mas ainda não sei por quanto tempo nem quem pode. vamos fechar como isso deve funcionar primeiro |

Whole set, not only this skill: 55 of 68 before tuning the weak descriptions; 39 of 43 on the tuning set after; on
34 unseen prompts, 2 runs, 59 of 68 with 1 false positive. No miss of this skill in the final runs.

**Output.** Three one-step tasks with objective checks (fix a rounding bug, confirm a claimed fix, review a diff with
planted defects), 3 runs with and 3 without the foundation: no measurable difference, both arms at or near the maximum.
No benefit is shown; longer multi-step work, where these skills are meant to act, was not measured.

Limits: one host and one model, print mode (an interactive session lists more built-in skills and may cut
descriptions), 1 to 2 runs per prompt.
