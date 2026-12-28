# Proving an app: the driver

A driver is a scripted way to launch the real application, use it as a user would, and capture evidence. Keep it with the project, written for an agent that has never seen the app and reads it mid-task. Ship it as a project-local skill named `verify-<app>` with `name` and `description` front matter; without it the skill never registers. Ground every section in what you found in the repository, with no placeholder left. The features it proves are described in [feature-map.md](feature-map.md).

## Contents

- Learn from the repository
- What the driver documents
- Prove the driver
- Maintaining it

## Learn from the repository

Ask the user only what you cannot observe.

- **Surface:** what a user touches (web UI, CLI or terminal UI, desktop, API, library). With several, pick the primary one and note the rest.
- **Run:** the documented start command, ports, environment, seed data, sign-in.
- **Drive:** existing end-to-end specs or harnesses first; otherwise browser automation, a pseudo-terminal, or plain HTTP.
- **Observe:** screenshots, transcripts, response bodies, logs, exit codes, stored data.
- **Isolate:** whether two instances can run side by side. If not, record that nothing may drive a shared instance.

If the project does not build or start, fix or report that first. When a missing asset irrelevant to the behavior blocks startup, the driver may create it, marked as verification scaffolding, and removes it in cleanup.

## What the driver documents

- **Launch:** exact command from an empty data directory, how to tell it is usable (a process or health check can pass while setup still runs), and teardown. A short-lived CLI or terminal UI is built once, and each drive runs in its own isolated terminal session. Give each run its own data directory keyed by a run id, so concurrent runs share no state.
- **Health check:** one read-only check for right build, port owned by this run, sign-in valid. Run it first and after anything surprising. Never drive an instance this run did not start. It also confirms the instance uses this run's URL and data directory.
- **Drive:** real commands and stable handles (accessible names, routes, prompt strings), not coordinates, tab order, CSS selectors or DOM position.
- **Evidence:** what to capture and where. Exercise the user's path, not internal setters or test-only endpoints; capture action and resulting state; check side effects (rows, files, messages); mock only at a boundary that already isolates an external system. For a CLI, capture the command, stdout, stderr and exit code.
- **Cleanup:** stop only what the run started, never by process name. Remove instances and scratch state, keep the evidence.

Any helper script is runnable as shipped and its invocation is written down.

## Prove the driver

Run its own instructions once: launch, health check, drive one feature, capture evidence, clean up, and confirm the evidence still exists. Clean up after failed tries too. A driver never executed is a draft. Suggest a maintenance cadence only if asked. Fix what fails before handing the driver over.

## Maintaining it

Run when the app has moved or a recipe fails. Edit only the driver and map, not product code. With several candidate drivers, ask which one.

1. Fix missing, extra or dead index entries. Duplicate index entries are fixed the same way.
2. Read the source behind each feature; with many features, one read-only subagent per feature, each in a fresh context, returning entry points, suspected drift with citations, and a live recipe. Look for new user-facing surfaces that have source but no entry.
3. Merge overlapping recipes into as few app states as practical. Drive every feature live, even when the source looks fine. One coordinator does the driving, following the driver's launch model: one long-lived instance driven serially, or a fresh session per drive for a short-lived CLI.
   - When the health check cannot see a wedged UI, reset to a known state or relaunch.
   - On a shared instance, clean only the residue, never the instance.
   - A health check that fails because the driver drifted: fix it and retry once, restarting only what the fix invalidated, before reporting blocked.
   - A prerequisite the map does not mention is drift to fix.
   - Tear down after the last drive, re-proofs included.
   - After every cleanup, check that the evidence captured so far is still at its named location.
4. Sort each mismatch: wrong description (fix the map), behavior the harness cannot reach (fix the harness and drive it again), broken app behavior (report it; do not rewrite the map to hide it).
5. End with one outcome, clean, changed or blocked, and what was not covered. A clean or blocked pass opens no pull request; report its coverage as it is. Keep run notes (features covered, unreachable prerequisites, drift, outcome) in a scratch place, uncommitted. Opening a pull request for the corrections follows `shipping-changes`.

## Production and real data

Drive production read-only by default. Journeys that pay, delete, send or change many records run outside production, with test accounts and an explicit opt-in. Redact secrets and personal data from screenshots, traces and logs before saving them.

## A window that is not in front

A minimised or covered browser window pauses animation frames and slows timers, so a screenshot can succeed and show stale state. Bring it to the front before judging timing or animation.
