# The loop, the real numbers and every stop condition

Read when you start, continue or debug a run, or must explain why a run ended. Confidence tags: **[code]** = read in the product source during this skill's preparation; **[report]** = taken from an analysis of the source and not re-read; **[nc]** = not confirmed.

## Contents
1. Entry points and their defaults
2. What "round" means (three senses)
3. The loop step by step
4. Stop conditions (all of them)
5. How a run ends: usable, ready, error
6. What a run continues from

## 1. Entry points and their defaults

| Entry point | `max_rounds` | `good_enough` | Source of the value |
|---|---|---|---|
| Desktop UI | 6 | 90 (percent) | Settings `build` section, default 6 and 90 **[code]** |
| `RunOptions::default()` | 6 | 90.0 | struct default **[code]** |
| CLI `craft-anything-cli rebuild` | **2** (`--rounds`, default 2) | read from Settings (`build.good_enough`, default 90) | **[code]** |
| MCP tool `rebuild_start` | **2** (`rounds` omitted = 2) | **always 90**, the Settings value is ignored; `beginner` is false | built as `RunOptions { ..default }` **[code]** |

Both numbers are real. The "2" documented for the CLI and the MCP tool and the "6" in the UI and in the struct default coexist because each entry point sets its own value. So: when you start a run from an agent, **pass the rounds explicitly** (`rounds` in the tool, `--rounds N` in the CLI) and state the number you chose. Never assume a Settings change of the target score reaches an MCP-started build. Other settings that matter (all from Settings `build`, defaults **[code]**): widths 1440, 768, 390 (only values from 320 to 3840 are kept, at most 4); `max_pages` 4 (hard cap 12 for studied routes); `parallel` 2 builds at once; `a11y_floor` off; `picture_good_enough` none (likeness to the user's own pictures is only reported unless set).

## 2. What "round" means (three senses, always say which)

- `max_rounds`: refinements after the first build, **counted per run** (`refinements` restarts at 0 in each run). With `max_rounds = 0` the run builds once and checks once. There is always at least one check.
- `round` (the label stored in `craft.json` checks): grows across runs (the highest stored round plus one). Not a limit.
- Round 0: the builder's own check during its turn (`rebuild_check`, results in `checks/round-0/`). It does not count against `max_rounds`.

## 3. The loop step by step

Each step has a "done when". Confidence: [code] for the control flow (`Worker::run`), [report] for study details.

1. **Prepare.** Reopen the project from disk, restore a queued request, pick the builder and the mode (Clean room is the default; Deep must be asked for). Pre-flight: the builder coding agent is signed in; the program the stack needs (for example `cargo`) is on PATH, otherwise the run stops before any work with a message saying how to get it; a game engine (Unity, Unreal, Godot) must be set up in Settings, Engines. Done when builder, mode and stack are fixed. Details of tools: `references/setup-and-boot.md`.
2. **Agree limits before spending.** A new project with a limit that applies shows a limits card (Start, Change, or another value). The run waits 30 minutes for the answer and, with no answer, does not start. In Auto mode there is no card; the run stops instead. [report]
3. **Study** (only if there is no usable capture made in the same mode). What is captured per target and mode: `references/study-and-checks.md`. Done when `capture/` exists and `capture_deep` in `craft.json` records the mode. A study that fails halfway removes that record so the next run does not trust it.
4. **Build (builder turn).** The first turn sends the full brief; later turns send a follow-up (agent with a saved session) or a "continue" prompt (resume). Before each turn: the progress guard compares the two last turns' file fingerprints, the spend gate runs, and the agent gets the remaining budget as a ceiling. Done when the turn ends without an agent error.
5. **Record.** The reply is kept, the stack really used is detected (from `package.json` dependencies, or the language of the files written) and `awaiting_check` is set.
6. **User notes.** Notes that arrived during the turn become the next prompt; they reset the "no progress" counter and the "not working" counter and go back to step 4. They do not count as a round.
7. **Decompile reminder** (Deep, local program target, once per run): if the builder never decompiled, the next prompt tells it to.
8. **Check.** `round += 1`, run the checks of the target kind in order (the first failing check stops the rest). A check that errors (not fails) is retried once. A check that cannot run because a tool is missing ends the run with "built but could not be checked"; it does not blame the build and does not refine.
9. **Decide.** `not_working_checks` becomes 0 when every check of the round passed (`passed`), otherwise +1. Pick the first check that is **not good** and **refinable**. None: finish. `refinements >= max_rounds`: finish. Otherwise `refinements += 1` and send the kind's refine prompt, with the exact numbers of that check. If `app/` is empty the prompt instead says to create the files now and show the command output. For CLI agents the prompt ends with a request to run `rebuild_check` before replying.
10. **Finish.** Summary such as "Ready: about 93% alike, 5 of 5 claims hold"; unanswered builder questions are reported as open; websites get a list of what a static build does not carry over (login, payment, booking, forms, images).

"Refinable" means one more builder turn can fix it. A check without an oracle (for example the mechanics sheet, which is always readable but never verified) is not refinable and never keeps the loop going.

## 4. Stop conditions (all of them)

| # | Condition | Value | What the user sees | What to do |
|---|---|---|---|---|
| 1 | Nothing left to refine: every refinable check is good | `good_enough` per check | "Ready: ..." | Done. Read the summary for open unknowns |
| 2 | `max_rounds` reached | 2 (CLI, MCP) or 6 (UI) by default | "Ready", possibly below target | Judge the last check. Continue with a follow-up only if the score is still moving |
| 3 | Consecutive "not working" rounds, across runs | `NOT_WORKING_CHECK_LIMIT` = 10 | Error: the build still is not working after N checks in a row | Do not press "Try again" blindly: read the failing check's note; only a new request or a user note resets the count |
| 4 | No file change for two builder turns | `UNCHANGED_TURN_LIMIT` = 2 | Error: stopped after two turns that changed no files in `app/` | Fingerprint is by content; rewriting identical bytes is not progress. Change the prompt, not the retry count |
| 5 | Empty builder turn twice (zero tokens, zero text, zero tool calls, `app/` unchanged) | `EMPTY_TURN_TRIES` = 2 | First one is resent once; the second ends the run with an error | Check sign-in, the model and the agent's stderr in `build-activity.log` |
| 6 | Spend limit | limit per project, see `references/spend-and-limits.md` | A card (30 minute wait, at most 2 per turn) or, in Auto mode, a stop | Raise, remove or keep the limit by decision of the user |
| 7 | Rate limit | up to 15 tries, wait 30 s times n up to 5 minutes, honors Retry-After | Waiting messages in the feed | Wait; it is not a failure until the 15th |
| 8 | Transient failure | 3 retries, wait 30 s times n | Same | After 3 it is an error: read the failure text |
| 9 | Pause | user presses stop or `rebuild_stop` | Status Stopped, "Paused", not a failure; work is kept | Continue with `--continue-in <folder> --resume` (CLI) or `rebuild_start` with `project` and `resume: true` (the `request` field is still required by the schema, and is ignored on resume) |
| 10 | Bug caught | panic caught | "The workflow hit a bug and stopped safely"; files untouched | Report it; do not retry in a loop |
| 11 | Check could not run | tool missing | "Built but could not be checked" | Install the tool or fix the engine setup; then run again, only the check is needed (`awaiting_check`) |

Order inside one iteration **[code]**: after the check, the "stalled" test runs only when there is a not-good refinable check; then the "no refinable check" exit; then the not-working limit; then `max_rounds`. Consequences: a run that is fully good never errors on counters; the not-working limit is tested only while something refinable still fails.

Not stop conditions but limits that can end a step: command limit (default 120 minutes, range 1 to 480, per project), the builder's own check cut at 30 minutes (`SELF_CHECK_LIMIT`; the `rebuild_check` tool waits 35 by default), build timeouts for engines (Unity 4 hours, Unreal 8 hours, own build 120, own tests 30 minutes, idle 60 minutes, stdout cap 8 MiB) **[report]**. A builder command that runs longer than 10 minutes only produces a notice in the feed (again every 30 minutes); the product never kills it.

## 5. How a run ends

- **Usable** means the **last check passed** (built and served). A build below the target score is still usable and ends as Ready. A build that does not work ends as an error ("The build isn't working yet" plus the note).
- Read the verdict from the **last round's checks all together**, not only the last record: a mechanics sheet check can be last and says nothing about looks.
- The note is for people; decisions in the product read `passed` and `similarity`, never the note text. Do the same.

## 6. What a run continues from

`craft.json` (manifest, schema version 11) holds checks, `awaiting_check`, `not_working_checks`, `agent_session`, `capture_deep`, `build_stage`, budgets. A newer-than-binary manifest opens read-only and is never overwritten. Follow-ups reuse the saved agent session when it exists on this computer; otherwise the run restarts from the brief, the last summary and up to 16,000 characters of the stored transcript **[report]**. A Deep session is never resumed in Clean room, and the reverse. **[nc]:** the behavior of the API-loop builder (the product's own model loop used when no coding agent exists) depends on files read only by structure (`lib.rs` lines 644 to 1489 and 1536 to 1898, `openai.rs`); this skill describes it only through the rebuild side.
