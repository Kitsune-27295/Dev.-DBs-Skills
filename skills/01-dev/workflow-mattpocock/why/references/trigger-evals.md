# Trigger evals for `why`

## Trigger eval, 2026-12-11 (description updated after the foundation restore)

Method: simulated router, 3 independent runs (fresh context, model haiku), roster of all 77 descriptions, prompts in plain user language, each scored against its expected owner; a neighbour-owned prompt is the boundary pair.

| Prompt | Expected | Result |
|---|---|---|
| The checkout page sometimes charges twice and I have no idea why, it only happens maybe once a day. Help me find the cause. | `why` | 3/3 |
| Walk me through what happens at runtime when a request hits our /orders endpoint, step by step. (boundary) | `how` | 3/3 |

Limits: one model tier (haiku) only; a simulated router, not the host's real selection; in the first round two runs answered with a skill outside the roster (a locally installed skill of the eval machine), so the re-run told the router to answer only from the roster.

## Output eval, 2026-12-11 (`references/diagnosing-bugs.md`)

One realistic prompt (an intermittent double charge in a Node, Postgres and Stripe checkout, about 1 in 20k orders), fresh context per arm, model sonnet, plan only. Assertions written after reading both outputs; the two both arms passed (a test before the fix, a deterministic idempotency key) were dropped.

| Assertion | Without | With |
|---|---|---|
| Builds a red-capable loop before hypotheses or a fix | no (starts from a working theory and fixes before confirming) | yes |
| Ranked hypotheses, each with a falsifiable prediction | no | yes |
| Minimises the reproduction | no | yes |
| Tagged debug lines removed by one search | no | yes |
| Stops and asks for an artifact when no loop is possible | no | yes |

The baseline alone grouped real incidents by the time gap between the two charges to tell causes apart; that triage idea is not in the reference. Limits: one prompt, one model, graded by the author of the change.

## Second round, 2026-12-11: two model tiers

Same method, 21 prompts (the 18 above plus a slide deck, a PR review and a branded-ID boundary), roster-only answers, 3 runs on haiku and 3 on sonnet.

Every prompt owned by this skill or used as its boundary pair routed as expected in 3/3 haiku and 3/3 sonnet runs.
