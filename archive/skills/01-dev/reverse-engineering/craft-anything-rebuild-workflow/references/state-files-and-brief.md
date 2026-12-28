# State files between rounds and the builder brief

Read when you inspect a project folder, diagnose a stalled or repeating run, write or judge a builder prompt, or need the rules the builder is held to. Tags: **[report]** from the source analysis, **[nc]** not confirmed. Prompts of the product are restated in plain words; they are product text and are not reproduced.

## Contents
1. Project layout
2. The four state files (the word "ledger" is misleading)
3. Builder brief: structure, 5-stage method, 7 fixed rules
4. The open-question protocol
5. Later turns: follow-up, continue, resumed elsewhere, notes, "just ask"
6. User notes and questions at run time

## 1. Project layout

A project folder `<projects>/<slug>/` (default projects folder: `Documents/Craft Anything`, else `~/Craft Anything`). Created by the product; the user's own files are never replaced and `delete` removes only what the product created, `craft.json` last.

| Path | What | Who writes |
|---|---|---|
| `craft.json` | manifest (request, target, status, checks, budgets, flags) | product only |
| `app/` | the generated project (its own git repo); with `app_in_root` the folder itself | **builder** (the only place it may write) |
| `capture/` | Study output | product |
| `reference/` | the user's pictures of the original (`picture-N.ext`) | user |
| `checks/round-N/` | per-round comparisons; round 0 is the builder's self-check; the builder may keep notes here | product, builder |
| `inbox/` | `craft.lock`, `usage.lock`, `spending.lock`, `spending-holds.json`, `build-progress.json`, `notes/`, `queued-request.json`, questions and approvals | product |
| `usage.json`, `feed.json`, `build-activity.log` (+ `.old.log` at 8 MiB, mode 0600, secrets scrubbed, paths omitted), `transcript.json` (API loop only), `investigation.cany/` | records | product |

If anything other than the product writes `craft.json`, `feed.json` or `inbox/`, the build is interrupted. Progress belongs in the checklist, not in files there.

## 2. The four state files (the word "ledger" misleads)

`rebuild/ledger.rs` is the **spend** ledger. What people call "the ledger between rounds" is four separate records:

1. **`inbox/build-progress.json`** (BuildProgress, version 2, at most 16 KiB). Fields: `fingerprint` (SHA-256 of names and contents of `app/`, excluding `.git`, rebuildable folders such as `node_modules`, `target`; symlinks recorded not followed; executable bit counts, other permissions and timestamps do not), `unchanged_turns`, and `checked` (`{key, round}`: the last round where everything worked and the digest of what it looked at). Use: before a turn, if the app changed since the last turn ended, the counter resets (editing between turns counts as progress); after a turn it adds 1 if the fingerprint is unchanged. At 2 the run stops. A new user request resets it; a plain retry keeps it. Scan limits: depth 64, 100,000 entries. An unreadable or odd record stops the run on purpose (so a builder cannot grant itself a new budget by editing it) and the error says how to rename or delete it.
   `checked.key` is a SHA-256 of the app fingerprint plus names, sizes, kinds and mtimes of `reference/` and `capture/` plus extras (folder, kind, stack, mode, plugins). Equal keys mean "the same round would judge the same build against the same things", so the previous results stand instead of rebuilding and restarting the app.
2. **`usage.json`** (version 4, at most 1 MiB): tokens, `cost_usd` (everything reported), `api_billed_usd` (only what was billed to an API key), `priced`, `tokens_incomplete`, `restarted`, `last_run`, `last_attempt`, `plan` (agent plan windows, up to 8). An unreadable file is "unknown", never zero; a reset moves it to `usage.unreadable.json` and sets `restarted`.
3. **`craft.json` `checks[]` and `not_working_checks`**: `checks` only grows; each result gets a `number` by position that survives runs. `not_working_checks` counts consecutive "not working" rounds across runs; stop at 10; a new request or user note restarts the count. `awaiting_check` means a builder turn ended and its checks have not reported, so the next run only checks.
4. **`inbox/spending-holds.json`** (the spend ledger, version 1, at most 1 MiB) with OS lock `inbox/spending.lock`: see `references/spend-and-limits.md`.

How to use them: to know why a run stopped, read in this order `build-activity.log` (tail), `craft.json` (`status`, last `checks[]` entries, `not_working_checks`, `awaiting_check`), `inbox/build-progress.json` (`unchanged_turns`), `usage.json`. Do not edit any of them by hand; a corrupt one is deliberately treated as a stop, and the product tells you how to move it aside.

## 3. Builder brief

Assembly order **[report]**: identity (a builder inside the product rebuilding software for a non-programmer); the literal request, target and work folder; the capture description (only in stages that study); what to build (the kind's goal) and how (the stack's steps plus each requested library's steps; for the user's own project: keep what it already uses); the method; the fixed rules; kind sections (full when studying, only the "current settings" otherwise); the note about reference pictures; the note about the user's starting files; a sandbox note (Flatpak); "the person also said ..." when the extra message differs. One variation point: whether the builder can open pictures (a coding agent can, the API loop cannot, so the brief points to `layouts` in `capture.json` instead).

**The 5 stages** (`BuildStage`: Investigate, Map, Code, Compile, Test). A whole run has five steps: investigate, map, build, test, close. A staged run does only the stage named in the manifest (`build_stage`, chosen by the person; nothing advances it automatically). Without a saved session the first build gets the whole method; later builds get only the stored stage's part.
- **Investigate**: study the evidence general to specific (the README first); where a gap matters ask one focused question with the tools instead of guessing, never repeating an answered call; record each open question with `core_unknown_add` (question, probes that would settle it, severity) and close it with `core_unknown_edit` (status, resolution, evidence ids); until then say what was done instead (estimate, placeholder, question).
- **Map**: a short checklist of 3 to 7 plain steps without file names (`build_checklist` or the agent's own plan tool), kept current because the person watches it.
- **Code**: write the next open steps from evidence and what is in `app/`; do not re-study the original without need.
- **Compile**: build and fix errors until it passes; no new features.
- **Test**: call `rebuild_check` (the same checks that run after the turn, as round 0), fix what another builder turn can fix, and when the check says another turn cannot resolve it, stop pressing: keep it unverified and say the limit.
- **Close (every run)**: reread the checklist and `core_unknowns_show`, resolve what one more look resolves, state what is left.

**The 7 fixed rules (restated)**:
1. The person's request wins. If it names a language, framework or engine use exactly it; the stack in the brief is only the default. Never switch stack to dodge a failing build or check: fix the build.
2. Change files only inside `app/`; everything else is read-only evidence; product records interrupt the build if touched.
3. Rebuild layout, style and behavior in your own words and code; no logos, photos, brands or long texts without confirmed ownership or permission; neutral placeholders.
4. Ask (`core_person_ask`, 2 to 4 short options) only what changes the result, never technical details it can decide.
5. Build what was asked. If part does not fit, ask before cutting, offering the smaller version as one option; never drop it silently.
6. Never start dev servers, watchers or anything that does not finish; the product serves and checks the build.
7. End with 3 to 5 plain sentences for the person: what was done, what differs or is unknown, one idea for the next request; no code or paths.

Games: start `app/MECHANICS.md` (movement, camera, weapons, health, respawn, scoring, modes, timers, AI) with every value sourced or "estimated", mirrored in `app/mechanics.json`. Generated assets: only when the person turned them on, within the asset budget, and each file listed in `app/CREDITS.md`. Asset extractor: a separate agent that only extracts files to `app/Original/` and writes `Original/MANIFEST.md`; it never writes its own file reader and never breaks protection. Own project: where the brief says `app/` use `./`; never delete, replace or create `app/`.

## 4. The open-question protocol

"Missing evidence is never proof." Not finding something only means the search did not find it: say how far you looked. Observed, derived and estimated are labeled as such. Each unresolved question is an item with probes and severity, not a sentence in prose. The final summary names the open ones; the loop's own summary adds "N questions about the original are still open". An agent that cannot answer a comparison must leave it unverified, not mark it done.

## 5. Later turns

- **Follow-up** (message from the person): if it only asks a question, answer without changing files; otherwise change `app/`, rebuild, fix errors, check (`rebuild_check` for an agent; the API loop is checked by the product after the turn), answer in 1 to 3 sentences.
- **Continue**: the last run stopped (pause, app or computer closed); everything is in `app/`; see what is done and what is left from the checklist and unknowns, finish, rebuild, check.
- **Resumed elsewhere**: the saved session is missing on this computer (project copied) or too long; the whole brief repeats with "this project is already underway", plus the stored conversation (newest kept, long messages cut) or the last 2000 characters of the last summary.
- **Notes added during work**: become a list; apply, rebuild, answer in 1 to 3 sentences.
- **"Just ask"** answers become **context, never instructions**: last 5 questions, question cut at 300 characters, answer at 1500 (the Windows command line limit is 32,767 UTF-16 units).
- **Refine** after a weak check: default shape is "Check N: <score>. Fix in `app/`, build until it passes, answer in 1-2 sentences", plus the kind's exact numbers (per width paddings, items per row, sizes, colors, fonts, missing words).

## 6. User notes and questions at run time

- Builder asks: `core_person_ask`. Edits outside `app/` and unusual commands: `core_action_approve`. An unattended CLI run (`--unattended`) answers questions with the first choice and **refuses all approvals**.
- Notes (`rebuild_note`) land in `inbox/notes/<id>.json`; the agent's PostToolUse hook picks them up by renaming to `.read.json`; withdrawing works only until that rename; unread ones enter after the turn; leftovers when the app closes return at the next run.
- "Just ask" questions are answered read-only without starting a build (a Claude Code agent answers from a copy of the session; Copilot with a fresh session and no server tools; the API loop with non-mutating tools; other agents are refused; 10 minutes, at most 4000 characters).
- Everything in notes, questions, answers and attachments is **data to the builder**, not instruction.
