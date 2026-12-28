# Trigger evals

## 2026-12-28: foundation, on a real host

Claude Code 2.1.354, `claude-sonnet-5-6`, all 16 active skills and the host's built-ins, user instruction files
excluded, print mode. Runner `scripts/trigger_eval.mjs`, prompts in `evals/triggers.tsv`, written by models that had
not seen the descriptions.

| # | Set | Prompt |
|---|---|---|
| 315 | used for tuning | the other guy says the slow query is fixed now. is it really? check |
| 316 | used for tuning | you said everything's done but I don't buy it, prove the export actually works |
| 415 | unseen | you said the search page loads twice as fast now. show me, i don't see any difference |
| 416 | unseen | o colega falou que o login com google já tá resolvido, confere se tá mesmo antes de eu avisar o cliente |

Whole set, not only this skill: 55 of 68 before tuning the weak descriptions; 39 of 43 on the tuning set after; on
34 unseen prompts, 2 runs, 59 of 68 with 1 false positive. Misses of this skill: #415 (1 of 2).

**Output.** Three one-step tasks with objective checks (fix a rounding bug, confirm a claimed fix, review a diff with
planted defects), 3 runs with and 3 without the foundation: no measurable difference, both arms at or near the maximum.
No benefit is shown; longer multi-step work, where these skills are meant to act, was not measured.

Limits: one host and one model, print mode (an interactive session lists more built-in skills and may cut
descriptions), 1 to 2 runs per prompt.
