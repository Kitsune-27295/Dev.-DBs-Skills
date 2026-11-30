# Build Session Management: Kinds, Stacks, Folders, Notes, Questions

Read when setting up or running a rebuild project. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

Practical mechanics around the loop in [modes-clean-room-vs-deep.md](modes-clean-room-vs-deep.md). Names below are generic; adapt them to your own tooling.

## 1. Target kinds and what judges them

| Kind | Default approach | Judged by |
|---|---|---|
| Website | Browser-based capture, then a static or framework build | Screens at the width grid, opened states, text, per-page measures ([gates-scans-and-parity.md](gates-scans-and-parity.md)) |
| App | Built by building it; mechanics only if Deep | Build, tests, a launch smoke check, screenshot against supplied pictures |
| Game | Engine or library of the person's choice; a mechanics sheet | Build, a scripted self-test of the core loop (player moved, acted, HUD changed), mechanics provenance |
| Console program | Any language | Input cases: exit code and standard output compared |
| Your own project | Edit in place | Its build and its tests |

Classify from the request text and say the class back. A stated stack or tool is an order, not a hint: "in Electron" is built in Electron even if another default exists. State the default as one ("unless you say otherwise") and make later steps (checks, launch, records) look at what was built, not at what was planned. Keywords that work for one kind only are a bug: run the real flow end to end after changing how requests are read.

## 2. Stacks and toolchains

Keep a small table of supported stacks (a builder's-choice row, a web stack, a game library, a desktop shell, a console language, plain HTML and CSS) with the UI libraries you allow. For each project type keep a recipe keyed by marker file (a Cargo manifest, a package manifest, a Python project file, a Go module, a .NET project, Maven or Gradle files, a Makefile): the build command, the test command, the launch command, and the message when there are no tests.

Rules: run build, then tests; never start a dev server or file watcher (they never exit); pass absolute paths to every child and resolve against the folder the child will run in; installing dependencies runs code (install scripts, build scripts, source packages), so ask before a new kind of command and prefer the no-scripts option where one exists. Choose what to launch from what the project declares, never from newest file date.

## 3. Project folder layout

```
project/
  record.json          request, target, mode, status, history, rounds used
  capture/             read-only evidence from Study
  app/                 the only place the builder writes
  checks/round-N/      one folder per round, created right before the tool that writes it
  investigation/       brief, plan, hypotheses, findings, handoff
  inbox/               notes from the person, queued request
```

The investigation folder follows [investigation-notes.md](../../assets/craft/investigation-notes.md).

Every persisted file has one owner; a second writer merges what is on disk first. Say which records are person-owned (budgets, approvals) and let only the person's path change them. If the person points at a folder that already holds files, ask whether those files are the app itself (edit in place) or material (build beside it in a new folder); never overwrite unseen files.

## 4. Notes and questions while a builder works

- **Notes**: the person may add a note mid-run. Deliver it at the next step boundary (a hook, or a file the builder polls), mark it read only when it really was, and allow take-back until read. Context a note needs travels with the note, not only with the next message.
- **Questions**: answering a question about a build needs no build round. Use a read-only session (file reading and search only, none at all in outside-only mode); other agents are refused rather than half-restricted.
- **Decisions** asked of the person go through one channel with buttons, not the agent's own question tool.

## 5. Queues, pins, long steps, resume

- Run several builds in parallel only up to a small limit; extra requests queue. Save a queued request in a size-capped file; a newer or malformed file is never overwritten.
- Pin a build you want to keep: copy its folder and record what program it launches. A pin is a copy, not a link to the working folder.
- Time-box every shell step; name the long-running step in the feed and what the person can do. Never kill by pattern on a machine where other work runs, and never search the whole disk.
- Resume a stopped run from its checklist and unknowns, not from the start. The handoff note is what makes this possible.

## 6. Interfaces

A simple screen (pick a target, describe, start, answer cards, open the result) and an advanced workbench (functions, strings, listings, evidence, jobs, logs, a command palette) are views of one engine. Everything a screen does must also work headless ([interfaces-backends-and-plugins.md](interfaces-backends-and-plugins.md)). Asking a question about a target without building anything is a Study-only run.
