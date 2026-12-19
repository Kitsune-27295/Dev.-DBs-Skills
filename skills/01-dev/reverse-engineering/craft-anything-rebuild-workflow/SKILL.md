---
name: craft-anything-rebuild-workflow
description: "Conduct Craft Anything's rebuild loop (Study, Build, Check, Refine until Ready) for website, game and app targets in Clean room or Deep mode, with the real numbers: rounds and score bar per entry point (UI, CLI, MCP tool), every stop condition, how Check scores a site and what good means, the state files between rounds, the builder brief, stacks and toolchains, spend control, and how to tell the loop is working. Not for installing, registering or uninstalling the tool in agent clients (use `craft-anything-setup-and-operation`). Use when starting, continuing, tuning or debugging a Craft Anything rebuild, asking why a run stopped, what a Check percentage or claim means, why max_rounds is 2 or 6, how much a run can cost, or which toolchain a stack needs."
---

# Craft Anything rebuild workflow

One idea: **the loop stops on measurements, not on the builder's say-so, and its numbers depend on the entry point that started it, so state them on every run and read the result from the project's records.**

Role: you are the coordinator and verifier. The builder is a coding agent inside the product; you start, steer and judge the run. Never accept "done" without opening the last round's checks. This skill carries what it needs; confidence tags are **[code]** (read in the source), **[report]** (from an analysis of the source), **[nc]** (not confirmed: probe on the machine).

## 1. Pick the entry point and state the numbers

| Entry point | `max_rounds` | `good_enough` | Note |
|---|---|---|---|
| Desktop UI | **6** | 90, from Settings | defaults of Settings `build` |
| CLI `craft-anything-cli rebuild` | **2** (`--rounds`) | 90 from Settings | |
| MCP tool `rebuild_start` | **2** (`rounds`) | **always 90**, Settings ignored | needs the person's consent; launches a coding agent |

Both 2 and 6 are real (an entry-point difference, not a bug in one place). Pass `rounds` or `--rounds` explicitly and say which number you used. `max_rounds` counts **refinements per run**, after the first build; round 0 is the builder's own check and does not count; the `round` label in `craft.json` keeps growing across runs. With `max_rounds` 0 you get one build and one check.

## 2. Pre-flight (do all before the first run)

1. Target and mode: website URL, absolute program path, or `-`. **Clean room** (default: nothing inside the original is read, listed, run or decompiled) or **Deep** (all tools, decompiling, HAR). Ask the person for Deep; never switch silently. A run keeps its mode.
2. Builder: a coding agent signed in on this computer, or an API-key backend. `craft-anything-cli doctor` and `ai list` tell. Details and fixes: `references/setup-and-boot.md`.
3. Stack: the person's named language, framework or engine wins. Check its program with `python scripts/check_toolchains.py <stack-id>` (**run**; reports only, never builds or installs). Stacks, toolchain table, engines: `references/stacks-and-toolchains.md`.
4. Spend: an API-key builder is limited per project (default 10 USD, maximum 10,000); a subscription or local builder is not stopped by it. Read `references/spend-and-limits.md` before any run on a key.
5. Evidence of the original that only the person can give (pictures into `reference/`, login-gated pages) is requested now, not after three failed rounds.
6. Consent: `rebuild_start` runs code and writes files. Get the person's yes. Never turn on generated assets (paid; only the person can).

## 3. Run the loop

1. **Start** with `craft-anything-cli rebuild <target|-> "<request>" --rounds N [--deep|--clean-room] [--backend NAME] [--build-with STACK]`, or `rebuild_start`. To continue: `--continue-in <folder>` (request becomes a follow-up) or add `--resume` after a pause.
2. **Study** runs first (only if no usable capture of the same mode exists). Done when `capture/` exists and `capture_deep` in `craft.json` matches the mode. What is captured per target and mode: `references/study-and-checks.md`.
3. **Build**: one builder turn per step, with the brief (5 stages: Investigate, Map, Code, Compile, Test; 7 fixed rules; open questions are recorded, never guessed). The builder writes only in `app/`. Brief details: `references/state-files-and-brief.md`.
4. **Check** after each turn: checks of the target's kind run in order, the first failure stops the rest. Round N results are in `checks/round-N/` and `craft.json`.
5. **Refine**: the first check that is not good **and** refinable becomes the next prompt with exact numbers. The run ends when none is left, `max_rounds` is reached, or a stop condition fires (section 4).
6. **Judge** the last round (section 5), then report with scope and unknowns.

While it runs: `rebuild_status`, `rebuild_activity_show`, `rebuild_note` (a user note resets the stall counters and does not use a round), `rebuild_stop` (pause, work kept). Never edit `craft.json`, `feed.json` or anything in `inbox/`; a foreign write to them interrupts the build.

## 4. Stop conditions (all)

| Condition | Value | Result |
|---|---|---|
| No refinable check left that is not good | per check | Ready |
| `max_rounds` | 2 or 6 by entry point | Ready, maybe below target |
| Consecutive "not working" rounds, **across runs** | 10 | error; only a new request or user note restarts the count |
| Builder turns with no file content change | 2 | error "no files changed" |
| Empty builder turn | twice (resent once) | error |
| Spend limit or unknown cost | card, 30 min wait, max 2 per turn; Auto mode stops | wait for the person |
| Rate limit / transient failure | 15 tries / 3 retries | wait, then error |
| User pause | n/a | Stopped, work kept, not a failure |
| Check cannot run (tool missing) | n/a | "built but could not be checked" |

Constants, order of tests, time limits and what the user sees: `references/loop-and-stop-conditions.md`. "Usable" means the **last check passed**; a build below target is still usable, a build that does not work is not.

## 5. Read a Check

- Website: per width, score = (layout similarity of block colors + perceptual SSIM) divided by 2, through the pixel comparison with tolerance 24 and a noise mask; mean per width, then per page, then across pages. Text, structure, design and health notes **guide refinement and do not change the score**. **Claims must hold** (no sideways scroll, no new errors or failing files, original's landmarks, plus language, accessibility floor and opened menus when on). **"Not compared" never passes.**
- `good` is true only when: passed, no unknowns, every claim passed, and similarity is at least the check's own bar (else the run's `good_enough`). Decisions never read the note text.
- App or game: `--screenshot` must save a non-blank PNG (comparison with the user's pictures counts only if `picture_good_enough` is set); game `--self-test` needs move, act and hud; the mechanics check passes when the sheet is readable but is never good; credits check only in Deep; console programs are compared by runs (at least 80 percent equal words, same exit).
- Full rules and thresholds: `references/study-and-checks.md`.

## 6. Is it working?

Working: the score rises or the failing claims shrink, the note names new specific differences, `app/` content changes each turn (`unchanged_turns` 0), `not_working_checks` is 0 after each round, open questions close with evidence. Not working: same note twice, a climbing not-working count, a high score with unknowns, an empty `app/` after a "built" claim. Signals, causes and moves: `references/reading-results-and-traps.md`. For verification, open the screenshots pair in `checks/round-N/` and `capture/` and the last round's `craft.json` checks yourself; ask a reviewer with no memory of the run to read them if the result matters.

## 7. Gotchas

- MCP `rebuild_start` fixes `good_enough` at 90 and ignores Settings; the CLI reads Settings.
- Do not press "Try again" repeatedly: the 10-round counter persists across runs.
- The state "ledger" files are four: `inbox/build-progress.json`, `usage.json`, `craft.json` checks, `inbox/spending-holds.json` (the last is the spend ledger).
- The CLI may add the first detected agent to the config when none is enabled; pass `--backend`.
- Exit code 0 only when the run finished ok; a pause also exits non-zero. Read the last line: `Done.` or `Stopped:`.
- `--unattended` refuses every approval and answers with the first choice.
- The toolchain table has no version pins; only a Rust install hint exists. Never invent versions: probe with `--version`.
- A static site cannot carry login, payment, booking, forms or images; say so.
- Clean room is enforced in the engine but is not an OS sandbox; never recommend disabling approvals, skipping permissions or exposing an unauthenticated HTTP port.
- Parts of the product source were read only by structure (provider layer `lib.rs` 644 to 1489 and 1536 to 1898, `openai.rs`, parts of `website.rs`): claims about the API-model builder are **[nc]**.

## 8. When to ask the person

Ask once, with a recommended default: ambiguous language or framework; Clean room versus Deep (Deep opens the original); anything paid (key billing, assets, raising or removing a limit); a target whose license or terms are unclear; a failure only they can fix (login-gated page, engine license, missing reference picture); wanting more rounds than planned. Do not ask what `doctor`, `capabilities` or the check notes already say.

## Quick Decision Checklist

- [ ] Entry point known; `rounds` passed and stated; `good_enough` source known
- [ ] Mode chosen with the person (Clean room unless Deep is asked)
- [ ] Builder signed in; stack program present; engine ready if a game engine
- [ ] Spend limit known for an API-key builder; assets off unless the person enabled them
- [ ] Consent given for `rebuild_start`
- [ ] After the run: last round's checks read in full (claims, unknowns, similarity), not the summary
- [ ] Report states scope, unknowns and **[nc]** items; no invented versions or scores

## Deep references

- `references/loop-and-stop-conditions.md`: entry-point defaults, three meanings of round, loop steps, every stop condition and its order. Read when starting, continuing or explaining a stop.
- `references/study-and-checks.md`: Study per target and mode, Clean room versus Deep rule, check order, website score, app, game and console checks, `good`, builder contracts. Read when interpreting a score or a failed check.
- `references/state-files-and-brief.md`: project layout, the four state files, builder brief stages and rules, follow-ups, notes. Read when diagnosing a stall or judging a builder prompt.
- `references/stacks-and-toolchains.md`: stack catalog (17 plus 2 libraries), toolchain table, headless engines, no version pins. Read when choosing a stack or when a program is missing.
- `references/spend-and-limits.md`: gate, reservation ledger, defaults, cards, queue, long steps. Read before any run on an API key.
- `references/reading-results-and-traps.md`: working signals, how to read a result, traps, when to ask. Read after a run and before reporting.
- `references/setup-and-boot.md`: minimum setup to run, verification commands, Windows and WSL notes, failure messages, plan B by hand. Read when a run cannot start or the product is missing.
- `references/sources.md`: sources, licenses, what was not adopted, reading limits. Read when auditing provenance.
- `references/trigger-evals.md`: prompts that should and should not trigger this skill. Read when editing the description.
- `scripts/check_toolchains.py`: **run** to see whether a stack's build program is on PATH (`--list`, `--project`, `--json`, `--selftest`).
