# Proving an app: driver and feature map

A driver is a scripted way to launch the real application, use it as a user would, and capture evidence. Keep it with the project, written for an agent that has never seen the app and reads it mid-task.

## Contents

- Learn from the repository
- What the driver documents
- Feature map
- Prove the driver
- Maintaining it

## Learn from the repository

Ask the user only what you cannot observe.

- **Surface:** what a user touches (web UI, CLI or terminal UI, desktop, API, library).
- **Run:** the documented start command, ports, environment, seed data, sign-in.
- **Drive:** existing end-to-end specs or harnesses first; otherwise browser automation, a pseudo-terminal, or plain HTTP.
- **Observe:** screenshots, transcripts, response bodies, logs, exit codes, stored data.
- **Isolate:** whether two instances can run side by side. If not, record that nothing may drive a shared instance.

If the project does not build or start, fix or report that first.

## What the driver documents

- **Launch:** exact command from an empty data directory, how to tell it is usable (a process or health check can pass while setup still runs), and teardown.
- **Health check:** one read-only check for right build, port owned by this run, sign-in valid. Run it first and after anything surprising.
- **Drive:** real commands and stable handles (accessible names, routes, prompt strings), not coordinates.
- **Evidence:** what to capture and where. Exercise the user's path, not internal setters or test-only endpoints; capture action and resulting state; check side effects (rows, files, messages); mock only at a boundary that already isolates an external system.
- **Cleanup:** stop only what the run started, never by process name. Remove instances and scratch state, keep the evidence.

Any helper script is runnable as shipped and its invocation is written down.

## Feature map

An index plus one file per user-facing feature, starting with the three to five most used. The index holds baseline preconditions and driving conventions. Each feature file has four sections:

1. **Sub-features:** short ids, one behavior each.
2. **How to get to it:** every entry point the user has.
3. **Driving it:** preconditions, then each user action with its exact command and observable result.
4. **Gotchas:** traps that waste or invalidate a run.

A second view of stored data confirms a change; a success message alone does not. An unreachable path is reported with the command tried and the missing precondition, never passed off through another entry point. A journey is not weakened to make it pass.

## Prove the driver

Run its own instructions once: launch, health check, drive one feature, capture evidence, clean up, and confirm the evidence still exists. Clean up after failed tries too. A driver never executed is a draft.

## Maintaining it

Run when the app has moved or a recipe fails. Edit only the driver and map, not product code.

1. Fix missing, extra or dead index entries.
2. Read the source behind each feature; with many features, one read-only subagent per feature, each in a fresh context, returning entry points, suspected drift with citations, and a live recipe. Look for new user-facing surfaces that have source but no entry.
3. Drive every feature live, even when the source looks fine. One coordinator does the driving.
4. Sort each mismatch: wrong description (fix the map), behavior the harness cannot reach (fix the harness and drive it again), broken app behavior (report it; do not rewrite the map to hide it).
5. End with one outcome, clean, changed or blocked, and what was not covered. Opening a pull request for the corrections follows `shipping-changes`.

## Production and real data

Drive production read-only by default. Journeys that pay, delete, send or change many records run outside production, with test accounts and an explicit opt-in. Redact secrets and personal data from screenshots, traces and logs before saving them.

## A window that is not in front

A minimised or covered browser window pauses animation frames and slows timers, so a screenshot can succeed and show stale state. Bring it to the front before judging timing or animation.
