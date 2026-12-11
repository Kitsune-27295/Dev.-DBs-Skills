# Trigger evals for `interrogate`

## Trigger eval, 2026-12-11 (description updated after the foundation restore)

Method: simulated router, 3 independent runs (fresh context, model haiku), roster of all 77 descriptions, prompts in plain user language, each scored against its expected owner; a neighbour-owned prompt is the boundary pair.

| Prompt | Expected | Result |
|---|---|---|
| Audit this whole repo for bugs, security holes and what will break under load. I'm not reviewing a diff, I just inherited it. | `interrogate` | 1/3 in round one (2/3 named a non-roster local skill); 3/3 in the roster-only re-run |
| Review this PR diff and try to break it before I merge. | `interrogate` | 3/3 |
| Remove the workaround comments from this file before review and turn them into checks. (boundary) | `no-comments` | 3/3 |

Limits: one model tier (haiku) only; a simulated router, not the host's real selection; in the first round two runs answered with a skill outside the roster (a locally installed skill of the eval machine), so the re-run told the router to answer only from the roster.
