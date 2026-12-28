# Trigger evals

## 2026-12-28: foundation, on a real host

Claude Code 2.1.354, `claude-sonnet-5-6`, all 16 active skills and the host's built-ins, user instruction files
excluded, print mode. Runner `scripts/trigger_eval.mjs`, prompts in `evals/triggers.tsv`, written by models that had
not seen the descriptions.

| # | Set | Prompt |
|---|---|---|
| 301 | used for tuning | can you take this whole migration from start to finish? I'm heading out, just keep going and don't stop to ask me |
| 302 | used for tuning | how does the login session actually stay alive in this codebase? walk me through why it's built that way |
| 401 | unseen | i'm going to bed, take the whole move from our old express server to fastify and get it all the way working by morning, don't wait for me |
| 402 | unseen | por que o carrinho recalcula o frete duas vezes quando troco o endereço? só quero entender o caminho que isso faz no código |

Whole set, not only this skill: 55 of 68 before tuning the weak descriptions; 39 of 43 on the tuning set after; on
34 unseen prompts, 2 runs, 59 of 68 with 1 false positive. Misses of this skill: #301 (tuned run).

**Output.** Three one-step tasks with objective checks (fix a rounding bug, confirm a claimed fix, review a diff with
planted defects), 3 runs with and 3 without the foundation: no measurable difference, both arms at or near the maximum.
No benefit is shown; longer multi-step work, where these skills are meant to act, was not measured.

Limits: one host and one model, print mode (an interactive session lists more built-in skills and may cut
descriptions), 1 to 2 runs per prompt.
