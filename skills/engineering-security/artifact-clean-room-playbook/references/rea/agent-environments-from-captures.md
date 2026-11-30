# Agent Environments from Captures (web and desktop)

Read only when the user asks for a replayable environment of an application they may record: a folder that answers like the app did during one recording, for agent testing. Not part of a normal study. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. When to use

The request is "build me an environment of this app" for testing or training agents. It is a building task on top of captures, so it needs the gate, a disposable instance and a seeded dataset. For plain understanding of a page or app use [web capture](web-capture-and-webmcp.md) or the static playbooks.

## 2. Web application, without the engine

1. Stand up a disposable instance with synthetic seed data; write down how to reset it. No production data, no real accounts.
2. Record one session through a browser you control (HAR export or a scripted run). Map the login form and the API calls behind the pages the task needs first.
3. Provide credentials through environment variables read by your own script; never type or paste passwords into chat or notes.
4. Build a stub server that answers each recorded request from the recording, serves writes only when the recording confirmed them, and returns an explicit "not observed" for everything else (never invent a response).
5. Compare the stub against the original on the recorded cases and list uncovered routes.

## 3. Web application, with the REA tools

- Record with `capture_browser_scenario` (declared secrets, saved values such as new ids, network capture with redaction), or start from an existing HAR through `inspect_web_network_capture`.
- Check what the environment would serve; if a hint names a gap, record again. Then export with `export_environment_bundle`. The CLI has build, serve, export and compare commands for the same bundle, and analysis views for manifest, state and coverage. A small data endpoint resets, adds and reads seeded records.
- The recording happens only on an instance the user states is disposable: every write step creates, edits or deletes data. REA does not start, seed or reset the application.

## 4. Desktop application (Linux app in a container)

- Capture, inspect state, export and describe a task with the desktop-environment commands, or build interactively with the build-computer tools (MCP only): start a computer, act on it, mark checkpoints, start and stop capture, export, check a task at defined stages, measure it, record consent, close the computer.
- Rules the tools impose, which you follow also when doing it by hand: ask the upfront questions once (app, task, starting file, measurement) and then work alone; drive the app only through the acting tool; the seed is synthetic; sign-in and licence state written by the app is withheld from the bundle unless the person consents in words you record; never accept a licence or type a secret on their behalf (they place secrets in a file you never read); close every computer you start, also on failure; no snap or Flatpak installs.
- Requires Linux, containers and the packed runtime; if a start reports one missing, tell the person what to enable and stop.

## 5. Evidence and ledger rules

- Each served route or screen traces to a capture id; uncovered routes are listed as not observed.
- Withheld files and redactions are listed in the report so the receiver knows what they must supply.
- A task check passing in a witness run proves that task path, not the environment's general fidelity.

## 6. Effects-ladder level

Rung 3 for the recording (scripted writes to a live instance), rung 2 for desktop captures. Only on a disposable instance; no third-party service ever (rung 4 refused).

## 7. Pitfalls

- Recording against a shared staging system.
- Saving secrets, cookies or bearer values into the bundle.
- Serving a write the recording did not confirm.
- Calling the environment a faithful clone of the application.

## 8. Report snippet

> Environment `<name>` from recording `<id>` on disposable instance `<id>` seeded with synthetic data. Routes served `<n>`, not observed `<m>`. Writes served: `<list>`. Withheld: `<files>`. Task `<id>` witness: `<pass or fail>` (path only).

## 9. Legal and safety

Replicating a service can breach its terms or copyright; use only apps you own or may replicate, never to evade licence checks, to impersonate a service or to scrape private data. Refused purposes: [use boundary](../authorization-and-use-boundary.md).
