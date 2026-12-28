# Trigger evals for `interrogate`

## Trigger eval, 2026-12-11 (description updated after the foundation restore)

Method: simulated router, 3 independent runs (fresh context, model haiku), roster of all 77 descriptions, prompts in plain user language, each scored against its expected owner; a neighbour-owned prompt is the boundary pair.

| Prompt | Expected | Result |
|---|---|---|
| Audit this whole repo for bugs, security holes and what will break under load. I'm not reviewing a diff, I just inherited it. | `interrogate` | 1/3 in round one (2/3 named a non-roster local skill); 3/3 in the roster-only re-run |
| Review this PR diff and try to break it before I merge. | `interrogate` | 3/3 |
| Remove the workaround comments from this file before review and turn them into checks. (boundary) | `no-comments` | 3/3 |

Limits: one model tier (haiku) only; a simulated router, not the host's real selection; in the first round two runs answered with a skill outside the roster (a locally installed skill of the eval machine), so the re-run told the router to answer only from the roster.

## Second round, 2026-12-11: two model tiers

Same method, 21 prompts (the 18 above plus a slide deck, a PR review and a branded-ID boundary), roster-only answers, 3 runs on haiku and 3 on sonnet.

| Prompt | Expected | Result |
|---|---|---|
| Audit this whole repo for bugs, security holes and what will break under load. I am not reviewing a diff, I just inherited it. | `interrogate` | sonnet 3/3; haiku 0/3, all three named `ponytail-audit`, a local user skill installed on the eval machine and outside the roster (retired from that machine the same day) |
| Review this PR diff and try to break it before I merge. | `interrogate` | 3/3 haiku, 3/3 sonnet |

## Output eval, 2026-12-11 (`references/repo-quality-audit.md`)

A synthetic 6-file Flask and Postgres repo with ten planted defects (client-set price, live key in source, coupon race, IDOR, N+1 listing, per-process dedupe, dead helper, no real tests, writes never committed, crash on a missing order). Model sonnet, fresh context per arm, read-only. Both arms found all ten, so detection assertions were dropped.

| Assertion | Without | With |
|---|---|---|
| Findings numbered across groups so the user can say "fix 2 and 5" | no | yes |
| Each finding states what happens if it is skipped | no | yes |
| A verdict naming what to fix first | no | yes |
| The assumed load stated up front | partly | yes |

The reference improves the report's shape and actionability, not detection, on a repo this small. Limits: one repo, one model, graded by the change's author.

## Third round, 2026-12-11: "code review" added to the description

3 haiku runs, roster-only answers, after the local `ponytail-*` skills were retired from the eval machine.

| Prompt | Expected | Result |
|---|---|---|
| Do a code review of my last commit. | `interrogate` | 3/3 |
| Review this PR diff and try to break it before I merge. | `interrogate` | 3/3 |
| Before I touch this small diff, what else could it break outside itself? (boundary) | `blast-radius` | 3/3 |
| Audit this whole repo for bugs, security holes and what will break under load. I am not reviewing a diff, I just inherited it. | `interrogate` | 3/3 (was 0/3 on haiku while the local skill was installed) |

`search_skills` (keyword search, not the router): "security audit" and "code review" now rank `interrogate` first, pinned by `test/mcp-server.test.mjs`. Limit: substring matching still lets short words such as "pr" or "this" add noise, so a sentence-shaped query like "review this pr" ranks principle skills first.

Resolved later the same day: `search_skills` now drops filler words (this, my, the, ...) and matches terms of three letters or fewer as whole words, so "review this pr" ranks `interrogate` first (pinned by `test/mcp-server.test.mjs`).

## Output eval, 2026-12-18 (`references/owasp-top10-checklist.md`), smoke test, run

Fixture: six small Python files (debug on in the release config, an unsalted fast digest for passwords, an update fetched over plain HTTP and extracted unverified, a `try/except` that sets `allowed = True` around the authorization call, no log of failed sign-ins) plus decoys (a parameterized query, a test-only key). Read-only review, with and without the reference.

| Assertion | Without | With |
|---|---|---|
| The report states which OWASP categories were and were not read | No | No: findings are tagged by category, but no list of categories read and not read |
| The swallowed authorization failure is a fail-open finding with the branch quoted, and the missing sign-in log is kept as a hardening note | Fail-open found and quoted; the missing log is not mentioned | Both: fail-open quoted, and the absent login/denial log recorded as a hardening note (A09) |

The second assertion separated the arms; the first was missed by both. Both arms found the four obvious planted defects (dropped). The with-arm reported 5 findings against 12 for the without-arm, which listed informational items as findings. Limits: one run per arm, haiku, text only; prompts and assertions written by the same author and graded by the author (not blind); both arms inherited the session's project rules, so some project terms appear in both answers. Read it as an indication, not proof.

## click-path-audit.md output eval (2026-12-22)

Prompt: "In my React and Zustand app the New Email button opens the composer and it closes at once; each function passes its own tests. Audit this button (onClick: setComposeMode(true); selectThread(null))."

| Assertion | Without | With |
|---|---|---|
| Names an effect-interference or sequential-undo pattern as a suspect | Met | Met: dropped, both arms |
| Builds a map of what each store action sets and resets before tracing | Partly (reads the one suspect action) | Met |
| Traces each call in order with state read, written and side effects | Partly (logs the sequence) | Met |
| States what the label promises versus the state the code produces | Not met | Met |
| Read-only: reports findings, does not fix, keeps only what a trace or run proves | Not met (plans a fix and a full suite run) | Met |
| Report shape with severity, pattern, ordered trace with the conflict marked, or 'no verified findings' | Not met | Met |
| Flags a business rule decided in the client as its own finding | Not met | Met |

Six assertions separated the arms, but most are about method and report shape that the reference states directly, so this is the weakest evidence of general benefit. The without-arm had points the new reference lacks: instrumenting store updates with `subscribe` or devtools, swapping the call order as a probe, a single derived view state instead of two flags, and non-handler causes (StrictMode remount, store hydration, route sync). Candidate follow-up: add the instrumentation and call-order probe as optional steps. Limits: one prompt and one run per arm, sonnet, text only, no tools beyond reading the one reference in the with-arm; the author of the reference wrote the prompt and the assertions and graded the outputs (arm labels were randomized and hidden from the answering agents, but the grader could tell the with-arm from its wording, so grading was not blind); assertions come from the new reference, so this measures adherence to it, not general quality. Both arms got the same descriptions: the skill descriptions were not changed, so no trigger eval was rerun (the router reads descriptions only).
