# Trigger evals for `reflect`

## Trigger eval, 2026-12-11 (description updated after the foundation restore)

Method: simulated router, 3 independent runs (fresh context, model haiku), roster of all 77 descriptions, prompts in plain user language, each scored against its expected owner; a neighbour-owned prompt is the boundary pair.

| Prompt | Expected | Result |
|---|---|---|
| That session went badly, the agent kept getting lost in the repo. What should we change in our setup so the next run goes better? | `reflect` | 3/3 |
| Turn what you learned in this task into edits to the skill you used. | `reflect` | 3/3 |

Limits: one model tier (haiku) only; a simulated router, not the host's real selection; in the first round two runs answered with a skill outside the roster (a locally installed skill of the eval machine), so the re-run told the router to answer only from the roster.
