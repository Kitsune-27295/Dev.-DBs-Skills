# Is the loop working? Reading results, traps, and when to ask

Read after a run ends or stalls, before you report a result to the person, and when something "looks done" but you have not looked at the evidence. Tags: **[code]**, **[report]**, **[nc]** as elsewhere.

## Contents
1. Signals that the loop is working
2. Signals that it is not
3. How to read a result
4. Traps the analyses list
5. When to ask the person
6. Verification you can do without trusting the builder

## 1. Signals that the loop is working

- Each round's `similarity` moves up or the failing claims shrink; the check note names new, specific differences (a width, a padding, a missing heading) rather than repeating the last one.
- `app/` content fingerprint changes between turns; `unchanged_turns` stays 0.
- `not_working_checks` is 0 after a round (every check `passed`), even when the score is still low: "works but looks different" is the normal state of a refining loop.
- `awaiting_check` is false after a check; `checks[]` grows by one round per refinement; the round number matches the number of `checks/round-N/` folders.
- The activity log shows the builder reading evidence (`capture/`, `reference/`) and writing under `app/`, not searching the web, starting servers or editing `craft.json`.
- Open questions shrink between summaries; each closed one has evidence ids.

## 2. Signals that it is not

| Symptom | Likely cause | Move |
|---|---|---|
| Same score, same note two rounds in a row | the builder is not acting on the numbers; or a difference no builder turn can fix (an oracle is missing) | Look whether the check is refinable; if not, accept and state the limit; otherwise rewrite the prompt with the exact numbers and pictures |
| `not_working_checks` climbing | the build fails to serve or compile each round | Read the failing note first; fix the environment (missing program, license, engine); do not press "Try again" again |
| Stops "two builder turns changed no files" | the builder answers without editing, or its edits are byte-identical | Check sign-in and model; give a different instruction; make sure `app/` is writable and not the wrong folder |
| "The build isn't working yet" with an empty `app/` | the builder claimed it built something and wrote nothing (a known failure) | The note says `app/` has no files; send the "create the files now and show output" prompt through a follow-up |
| High score, many unknowns | pages or widths that were never compared | Treat as not done; ask for the missing studies (routes, states) or accept in writing |
| Good score but fewer checks than the kind defines | the first failing check stops the later ones, so they never ran | Read the whole check list of the round, not only the score |
| Score is high only from `app-screenshot` | picture likeness is advisory unless `picture_good_enough` is set | Do not call it verified |

## 3. How to read a result

1. Take the **round's** checks, all of them. Verdict is "all passed" for usable and "all good" for done.
2. For a website: note per width and per page; claims first (a failed claim is a concrete defect: sideways scroll, new console error, failing file, missing landmark, language), then unknowns, then the score.
3. `good` is a rule over data (passed, no unknowns, claims all held, similarity above the check's bar), not a reading of the note.
4. `passed` and `good` differ: a build that serves and was compared has `passed` true even at 60 percent; it is **usable** but not good.
5. A mechanics check passing means "the sheet is readable"; the note says behavior is unverified. Never report game behavior as verified from it. A self-test passing means move, act and hud ran, not that the game is faithful.
6. Report numbers with their scope: "93 percent alike across the start page and 3 routes at 1440, 768 and 390 px; 2 comparisons not made".

## 4. Traps the analyses list

1. **Two defaults for rounds**: 2 in the CLI and the MCP tool, 6 in the UI and the struct default. Pass the number. The MCP tool also pins `good_enough` to 90 and ignores Settings.
2. **"Round" has three meanings** (see `references/loop-and-stop-conditions.md`).
3. **The 10-check counter lives across runs** and resets only with a new request, a user note, or a fully passing round. An earlier release let every "Try again" restart the round budget and reached 40 and 49 checks; the counter is the fix.
4. **`setup --yes` can drop `--all-tools`** (documented trap of the companion setup skill): if an MCP client lost tools after a re-run of setup, that is why. Name only: `craft-anything-setup-and-operation`.
5. **The MCP server lists only "Essentials plus enabled toolsets" by default**; if a `rebuild_*` or engine tool is missing from `tools/list`, try `--all-tools` (whether `rebuild_start` is in the Essentials set is not confirmed **[nc]**). `--restricted` turns off tools that act on the machine, web and capture.
6. **`rebuild_start` needs consent** and "launches a coding agent": it runs code and writes files. Do not call it from a loop of your own without the person's yes.
7. **The CLI may add the first detected agent app to the configuration** when no AI is enabled and none was named (a side effect on config). Pass `--backend` to stay in control, and check `ai list` first.
8. **CLI exit code**: 0 only when the run finished ok. A pause also exits non-zero (message shows without "Stopped:"). Parse the last line: `Done.` or `Stopped:`.
9. **`--unattended` refuses every approval** and answers questions with the first choice. It is for scripting, not for builds that need edits outside `app/`.
10. **Preview URL is loopback only**; a site is served by the product, never by a dev server the builder starts.
11. **`rebuild_check` is not available to the API-loop builder** (the product checks after its turn); inside the same process it could hang the engine, and its error message does not say that.
12. **The mechanics check is never good** by design, so a game run can end Ready with a permanent unknown.
13. **Self-check cut at 30 minutes** versus engine builds of 4 or 8 hours: the post-turn official build is not cut. The self-check can be cut on Unity or Unreal.
14. **Brief and checks are coupled by text**: the builder must create `--screenshot`, `--self-test`, `mechanics.json`, credits files; a builder that follows only the user's request will fail those checks, not because the build is bad.
15. **Static HTML does not carry over** login, payment, booking, forms or images; the final summary lists them. Do not promise them.
16. **`good()` depends on files read by structure only** for the API-loop provider layer **[nc]**; claims here about the API-loop builder are limited to the rebuild side.
17. **Safety notes from the analyses** that bear on a run: the Antigravity adapter uses a skip-permissions flag in builder mode, and Antigravity, Gemini CLI and Aider run without the product's approval gate; Codex pre-approves only product-limited tools and shell stays in its own sandbox; Grok, Kimi, Aider and ZCode refuse Clean room. Pick a builder accordingly and never recommend disabling approvals.
18. **Early alpha**: some adapters are "built, not yet run live" (Codex, Kimi). Do not promise parity across agents.
19. **Interrupted run** (app or computer closed): resume with `--continue-in <folder> --resume`; a half-done study erased its own record so the next run studies again.

## 5. When to ask the person

Ask, one short question with a recommended default, when:
- the request is ambiguous about **language, framework or engine** (it will be obeyed literally);
- **Clean room or Deep**: Deep opens the original (decompile, HAR, scripts) and, for a game, extraction for private use; never default to Deep silently;
- a **paid** thing is involved: API-key builder (limit 10 dollars default), generated assets (5 dollar budget, only the person turns them on), raising or removing a limit;
- the target belongs to someone else and its terms or license are unclear (copying logos, text, protection circumvention are refused by the brief);
- a check keeps failing for a reason only the person can settle (login-gated page, a license for an engine, a missing reference picture);
- more than the planned rounds are wanted;
- the run needs an action outside `app/` (the product itself asks via approval cards; relay, do not auto-approve).

Do not ask about things you can read from the project folder, `capabilities`, `doctor`, or the check notes.

## 6. Verification you can do without trusting the builder

- Read `craft.json` `checks[]` of the last round and compare `similarity`, `claims`, `unknowns` with what the builder said.
- Open the pair of screenshots in `checks/round-N/` and `capture/` for the widest and narrowest width.
- Look at `app/` file list and whether `app/README.md` explains how to run it (sites get one).
- Run the static site from the folder the check served, or start the app yourself with `--screenshot` if you have the person's approval to run code.
- Confirm Clean room integrity: no `how-it-works.md`, `page.html`, `original.har`, `runs/` in `capture/` of a Clean room project.
- Confirm spend: `usage.json` `api_billed_usd` against the limit (read, never edit).
