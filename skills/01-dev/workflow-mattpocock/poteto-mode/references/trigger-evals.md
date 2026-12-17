# Trigger evals for `poteto-mode`

## Trigger eval, 2026-12-11 (description updated after the foundation restore)

Method: simulated router, 3 independent runs (fresh context, model haiku), roster of all 77 descriptions, prompts in plain user language, each scored against its expected owner; a neighbour-owned prompt is the boundary pair.

| Prompt | Expected | Result |
|---|---|---|
| We have a big foggy project spanning weeks, help me map the decisions and break it into tickets agents can pick up. | `poteto-mode` | 3/3 |

Limits: one model tier (haiku) only; a simulated router, not the host's real selection; in the first round two runs answered with a skill outside the roster (a locally installed skill of the eval machine), so the re-run told the router to answer only from the roster.

## Second round, 2026-12-11: two model tiers

Same method, 21 prompts (the 18 above plus a slide deck, a PR review and a branded-ID boundary), roster-only answers, 3 runs on haiku and 3 on sonnet.

Every prompt owned by this skill or used as its boundary pair routed as expected in 3/3 haiku and 3/3 sonnet runs.

## Output eval, 2026-12-11 (`references/spec-to-ticket-flow.md`)

Prompt: break an agreed feature (team accounts, invites, member removal, per-team Stripe seats; Next.js, Postgres, GitHub Issues) into tickets and say what would be published. Model sonnet, fresh context per arm. Dropped: blockers listed and acceptance criteria present (both arms).

| Assertion | Without | With |
|---|---|---|
| Vertical slices by user behavior, not schema, API and UI layers | no | yes |
| A prefactor first and a contract step that deletes the legacy path | partly | yes |
| Nothing published before the user approves the list (no publish-with-defaults fallback) | no | yes |
| Testing seam proposed and confirmed | no | yes |
| No file paths or code names inside tickets | no | yes |

Limits: one prompt, one model, graded by the change's author.
