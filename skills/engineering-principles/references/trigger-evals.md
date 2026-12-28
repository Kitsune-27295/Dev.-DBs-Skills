# Trigger evals

## 2026-12-28: foundation, on a real host

Claude Code 2.1.354, `claude-sonnet-5-6`, all 16 active skills and the host's built-ins, user instruction files
excluded, print mode. Runner `scripts/trigger_eval.mjs`, prompts in `evals/triggers.tsv`, written by models that had
not seen the descriptions.

| # | Set | Prompt |
|---|---|---|
| 321 | used for tuning | this OrderManager class does everything, help me split it up sensibly |
| 322 | used for tuning | we've got three booleans for loading/error/done and they keep contradicting each other, how should I model this instead |
| 421 | unseen | this OrderManager file is 1800 lines and does everything, how would you split it so it stops being a nightmare |
| 422 | unseen | tenho três booleans pra dizer se o pagamento tá pendente, pago ou estornado e dois jobs mexendo neles ao mesmo tempo, tem um jeito melhor de representar isso? |

Whole set, not only this skill: 55 of 68 before tuning the weak descriptions; 39 of 43 on the tuning set after; on
34 unseen prompts, 2 runs, 59 of 68 with 1 false positive. No miss of this skill in the final runs.

**Output.** Three one-step tasks with objective checks (fix a rounding bug, confirm a claimed fix, review a diff with
planted defects), 3 runs with and 3 without the foundation: no measurable difference, both arms at or near the maximum.
No benefit is shown; longer multi-step work, where these skills are meant to act, was not measured.

Limits: one host and one model, print mode (an interactive session lists more built-in skills and may cut
descriptions), 1 to 2 runs per prompt.
