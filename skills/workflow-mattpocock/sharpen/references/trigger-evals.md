# Trigger evals for `sharpen`

## Trigger eval, 2026-12-11 (description updated after the foundation restore)

Method: simulated router, 3 independent runs (fresh context, model haiku), roster of all 77 descriptions, prompts in plain user language, each scored against its expected owner; a neighbour-owned prompt is the boundary pair.

| Prompt | Expected | Result |
|---|---|---|
| I need to decide our data retention policy but only our legal person knows the constraints. Prepare something I can send her to fill in. | `sharpen` | 1/3 before the fix (2/3 deliverable-formats); 3/3 after the description named the questionnaire document and deliverable-formats got a Not-for |
| Rename the domain terms in this description using the right words experts in neighbouring fields would use. (boundary) | `reframe` | 3/3 |

Limits: one model tier (haiku) only; a simulated router, not the host's real selection; in the first round two runs answered with a skill outside the roster (a locally installed skill of the eval machine), so the re-run told the router to answer only from the roster.

## Second round, 2026-12-11: two model tiers

Same method, 21 prompts (the 18 above plus a slide deck, a PR review and a branded-ID boundary), roster-only answers, 3 runs on haiku and 3 on sonnet.

Every prompt owned by this skill or used as its boundary pair routed as expected in 3/3 haiku and 3/3 sonnet runs.
