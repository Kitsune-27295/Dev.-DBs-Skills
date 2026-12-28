# Trigger evals

## 2026-12-28: foundation, on a real host

Claude Code 2.1.354, `claude-sonnet-5-6`, all 16 active skills and the host's built-ins, user instruction files
excluded, print mode. Runner `scripts/trigger_eval.mjs`, prompts in `evals/triggers.tsv`, written by models that had
not seen the descriptions.

| # | Set | Prompt |
|---|---|---|
| 323 | used for tuning | we have a new sendEmail function, move everything off the old one and kill it |
| 324 | used for tuning | time to drop the v1 config format, but a bunch of scripts still read it |
| 423 | unseen | we have getUser and the newer fetchAccount doing the same thing, about 40 places still use the first one. i want only the new one left |
| 424 | unseen | as datas eram salvas como texto e agora vão ser timestamp, só que o app e dois relatórios ainda leem do jeito antigo. troca tudo e some com o formato velho |

Whole set, not only this skill: 55 of 68 before tuning the weak descriptions; 39 of 43 on the tuning set after; on
34 unseen prompts, 2 runs, 59 of 68 with 1 false positive. No miss of this skill in the final runs.

**Output.** Three one-step tasks with objective checks (fix a rounding bug, confirm a claimed fix, review a diff with
planted defects), 3 runs with and 3 without the foundation: no measurable difference, both arms at or near the maximum.
No benefit is shown; longer multi-step work, where these skills are meant to act, was not measured.

Limits: one host and one model, print mode (an interactive session lists more built-in skills and may cut
descriptions), 1 to 2 runs per prompt.
