# Trigger evals for `setup-pstack`

## Trigger eval, 2026-12-11 (description updated after the foundation restore)

Method: simulated router, 3 independent runs (fresh context, model haiku), roster of all 77 descriptions, prompts in plain user language, each scored against its expected owner; a neighbour-owned prompt is the boundary pair.

| Prompt | Expected | Result |
|---|---|---|
| I need to create Stripe keys and GitHub Actions secrets for this repo but I keep missing steps. Make it easy for me to do by hand. | `setup-pstack` | 3/3 |
| Pick which models to use for each role and set a reasoning budget for pstack. | `setup-pstack` | 3/3 |
| Configure pstack models and the always-on budget for this repo. | `setup-pstack` | 3/3 |

Limits: one model tier (haiku) only; a simulated router, not the host's real selection; in the first round two runs answered with a skill outside the roster (a locally installed skill of the eval machine), so the re-run told the router to answer only from the roster.
