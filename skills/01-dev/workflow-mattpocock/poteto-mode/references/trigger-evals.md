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

## Output eval, 2026-12-18 (`references/pack-synthesis.md`, resumable orchestration), smoke test, run

Prompt: a four-step run (spec, two tickets, a PR) is cut off after step two with one ambiguous CI result; write the note a fresh session resumes from.

| Assertion | Without | With |
|---|---|---|
| Each step has a status and the unfinished one is marked in flight | Statuses per step (DONE, NOT verified, NOT STARTED); no explicit in-flight or ambiguous label | `done`, `done`, `ambiguous` marked as the in-flight step, `pending` |
| One next action, evidence links, and the ambiguous outcome listed as open | Six next steps; the unknown CI treated as not passing | Three ordered next actions; the unknown CI and the unrun tests listed under Open |

Only the first assertion separated the arms, and weakly. Both arms treated the unknown CI result as not passing. Limits: one run per arm, haiku, text only; prompts and assertions written by the same author and graded by the author (not blind); both arms inherited the session's project rules, so some project terms appear in both answers. Read it as an indication, not proof.

## Agent-loops reference (2026-12-22, written, not run)

The description gained "designing, reviewing or recovering an autonomous agent loop". Should trigger: "I want a nightly agent that fixes failing tests on its own, how do I set it up so it cannot cheat?" [poteto-mode] ; "My agent loop keeps retrying the same command and burning tokens, help me get it unstuck." [poteto-mode]. Near misses: "Run claude -p from my Python script and route its approvals." [headless-agent-driving] ; "Fan out five workers over these files." [swarm] ; "Build an eval suite for my RAG bot." [ai-evals]. Not yet run on the simulated router: unverified.

Provenance: ideas from affaan-m/ECC v2.2.3 `skills/loop-design-check`, `skills/agent-introspection-debugging` and `skills/santa-method` (MIT, Copyright (c) 2026 Affaan Mustafa; mirror `upstream/ecc/`, commit `c05b2d6`), read in full, restated in own words. Not adopted: ECC command names (`/loop`, `/goal`, `/schedule`), the Chinese trigger list, santa-method's naming and code, and the links to ECC-only skills. `loop-design-check` credits Wiener (1950) and two essays on loop engineering; those were not read here.

