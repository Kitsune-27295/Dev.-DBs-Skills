# What Study captures and how Check scores each target

Read when you need to know what evidence a run has, how a score was computed, why a check passed or failed, or what a target kind requires of the builder. Tags: **[code]** read in the source for this skill, **[report]** from the analysis of the source, **[nc]** not confirmed.

## Contents
1. Study: per target kind and mode
2. Clean room versus Deep (an isolation rule)
3. Check order and the shape of a result
4. Website score
5. App, game and console checks
6. `CheckResult::good`
7. Contracts the builder must satisfy

## 1. Study: per target kind and mode

| Target | Clean room (default) | Deep |
|---|---|---|
| Website | Private browser; screenshot per configured width (1440, 768, 390) with a noise pass (areas that change by themselves become a mask `noise-<width>.png`); menus, pop-ups and tabs opened one at a time (`states/`); other pages of the same site (links of the start page, then one more level, at most `max_pages`, hard cap 12), stored under `capture/routes/<slug>/`; `capture.json` (design tokens in hex, layouts measured per width) | Everything in Clean room plus the page's JavaScript with source maps, 10 seconds of observation (requests, console, WebSocket), an HAR of the start page with bodies (for a stand-in backend), `page.html`, `how-it-works.md` |
| Local program | Only a README saying nothing inside was read; optionally (setting `runtime_study` and the user pointed at an executable) start it once and photograph its window after 15 seconds (`window.png`, `ui-tree.json`) | Binary triage; find the real program behind launchers; Ghidra analysis if installed (waits for it); game engine detection and inventory of maps, textures, models, sounds, configs (limits: 50,000 entries, depth 6); packaged JavaScript map (limit 50); console programs are run with fixed inputs |
| No target | README: build only from the request | same |

Game plus Deep plus an extractor chosen: files are extracted to `app/Original/` (private use only); a failed extraction does not stop the build. **[report]**

A capture is tied to its mode. Study removes Deep-only artifacts (`how-it-works.md`, `page.html`, `runs/`) when it studies in Clean room. Failure to study mid-way erases the `capture_deep` record.

## 2. Clean room versus Deep (an isolation rule)

- Clean room: nothing inside the original is opened, read, listed, searched, executed or decompiled. Tools that would do it are off and the attempt is refused **in the engine, not only in the prompt**. Only what a visitor can see (site) or what is external (program) is used, plus pictures from the user and answers to questions.
- Deep: all tools; the builder must learn how it works, and for a local program it must decompile first (the loop resends once if a Deep turn finishes without decompiling). Never paste original code into `app/`. Values go to `app/MECHANICS.md` with function addresses; only mark "estimated" after searching the code.
- A run keeps the mode it started in. Turning Deep on in the app does not open Deep tools to a running Clean room run. Session, transcript and capture of one mode are not reused in the other; a saved or configured `--resume` or `--continue` that would load a Deep session is refused in Clean room.
- The mode reaches the agent through an environment variable the app sets (`CRAFT_ANYTHING_AGENT`, values `deep` or `clean-room`; name literal not fully confirmed **[nc]**). A CLI run inside an agent cannot widen the mode or loosen approvals.
- This is not an operating-system sandbox. Running the real original (Electron or desktop capture) uses the real user profile.

## 3. Check order and the shape of a result

Checks of a kind run in order; **the first failing check stops the rest** (a screenshot check needs a build that works). A check whose `applies` is false leaves no result and is not numbered. If a check cannot start (pause or time limit of the round) it becomes a failed result "Not run: ...", with the reason passed to the builder. Own-project edits (the user's folder edited in place) run only the project's own build and tests; "no tests ran" and a missing `test` script are **Skipped**, not failures.

Result fields: `round`, `number` (by position, stable across runs), `check` (`build`, `web-visual`, `app-screenshot`, `game-self-test`, `mechanics`, `credits`, `app-runs`, ...), `passed`, `skipped`, `similarity` (0 to 100, or none when not compared), `note`, `artifacts`, `good_enough` (the check's own bar), `pages[]`, `unknowns[]`, `claims[]` (`title`, `passed`, `detail`). Files: `checks/round-N/` (N = 0 for the builder's self-check).

Build check by toolchain **[report]**: Rust `cargo build --quiet`; Node `npm run build` (`npm.cmd` on Windows); a static site with nothing to build passes if a non-empty `index.html` exists; Godot import (60 minutes) then headless play (10 minutes), failing on `SCRIPT ERROR`, `Parse Error` or an `ERROR:` line; Unity batch build through `Assets/Editor/CraftBuild.cs` (aborts with guidance if the license is missing; a project from someone else is only opened and compiled); Unreal `RunUAT BuildCookRun`. A failure shows up to 12 lines containing "error" or "licen".

## 4. Website score

For a site with a target (`web-visual`) **[code]**: the product serves `dist`, `build` or `out` (or `index.html` directly when there is no `package.json`) on loopback, captures the start page and every studied route at the same widths, and for each width compares the original PNG with the build PNG through the pixel comparison tool (common area only, tolerance 24, noise mask applied).

- **Per width**: (layout similarity by tile colors + perceptual similarity, an SSIM of brightness) divided by 2, as a percent. The note prints both: "layout L%, detail D%" and the page heights.
- **Aggregation**: mean over widths gives a page score; mean over pages gives the check's `similarity`. A page with no comparable width is reported "couldn't be compared" and adds no score.
- **Decides**: only that number and `passed`. `passed` is true when at least one page could be compared; it is false when nothing could be compared.
- **Guides refinement but does not change the score**: text (word count overlap, headings and missing words), structure (longest common subsequence of landmarks, headings, lists, media, controls), design (colors, main font, sizes, spacing; per width: sideways scroll, h1, h2 and body sizes within 2 px, padding within 4 px, items per row, content column within 8 px), health (errors and failing requests the original lacks, unnamed controls, images without alt). The thresholds in parentheses are from the batch report **[report]**.
- **Claims that must hold** **[code]** (titles as the product words them): no sideways scroll at a width where the original has none; logs no errors the original does not; loads every file it asks for; has the original's landmarks. Also **[report]**: accessibility floor (only if `a11y_floor` is on), requested language declared (`html lang`, only on an explicit request), menus and pop-ups that open (paired by type and label).
- **Unknowns**: a studied width that could not be compared, a route not pictured, a language not measured. An unknown is never a pass: the note says "not compared, so this can't pass yet".
- Site without a target: only the build check.
- A site is judged only on what was captured. A 95% score with unknowns means "looks alike where it was looked at", not "alike".

## 5. App, game and console checks

- **Windowed app or game (`app-screenshot`)** **[report]**: starts the program with `--screenshot <file.png>` (90 seconds, behind other windows). An unreadable PNG or a **blank** one (luminance standard deviation under 2 on a 64 by 36 thumbnail) fails. With reference pictures or a `window.png` from Study: score = (perceptual + layout) divided by 2 at 640 by 360 against the closest picture; it **decides only when `build.picture_good_enough` is set**, otherwise it is reported. Plus claims "has the original's button X" (up to 20 interactive roles).
- **Game self-test** **[report]**: `--self-test <json>` (version 1) must report steps **move**, **act**, **hud**; a missing step is "not tested" and fails.
- **Mechanics** **[report]**: reads `app/mechanics.json` (see section 7). It passes when readable but always adds the unknown "behavior not measured", so it is **never good**, and it is not refinable.
- **Credits** (Deep only, not sites) **[report]**: `app/README.md` must carry the private-use note and `app/CREDITS.md` must list the original files used, or say none are used (invalid if `app/Original/` has files).
- **Console (`app-runs`)** **[report]**: fixed inputs "no arguments", `--help`, `--version` (8 seconds each; the original is observed twice to find unstable numbers); per input the claims are the same termination (exit code or "still running") and at least 80 percent equal words with stable numbers in the same order. A program is console if its PE subsystem is 3, or ELF or Mach-O that loads no window libraries and behaved like a console in Study.
- Check order for kind `app`: build, runs, windowed screenshot (only if a screenshot contract applies), mechanics (Deep with a local target only). Default stack: Rust console when the request or Deep study says console, else Rust + egui. **[code via report craft-07]**

## 6. `CheckResult::good`

Read in the source **[code]**: `good(good_enough)` is true only when **all** hold: `passed`; no `unknowns`; every claim passed; and, if there is a `similarity`, it is at least the check's own `good_enough` when it has one, else the run's. Nothing reads `note`. A check with nothing to compare (the build check) is good when it passed. Missing evidence is never "alike enough".

## 7. Contracts the builder must satisfy

The brief and the checks must evolve together; a builder that ignores the contract fails the check, not the build:
- Static web output with `index.html` at the top of `dist`, `out` or `build`.
- Windowed app or game: `--screenshot <png>` draws about 120 frames then exits.
- Game: `--self-test <json>` with move, act, hud.
- `app/mechanics.json`: `{version?: 1, values: [{name, group?, value (number, text or boolean), unit?, source?, estimated?}]}`; at most 1 MiB and 2000 values (extra ignored); empty `values` is an error; a value without `source` and without `estimated: true` is "without source" and is listed (up to 8) in the note.
- Credits files as in section 5. All of these live under `app/`; the builder writes nowhere else.
