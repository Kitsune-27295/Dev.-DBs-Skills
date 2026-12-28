# Codebase Discovery, API Reference, and Onboarding Docs

Read when documenting a repository (`README.md`, public API docs, onboarding packs, or developer guides) from real code. Ideas adapted cleanly from `code-documentation` and `acquire-codebase-knowledge` (own words, pack discipline).

## 1. Evidence-Only Repository Inventory

Inspect manifests (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`), real exports, CLI flags, routes, and CI commands directly on disk before drafting:
- Match scope to size: single-file script (usage header + docstrings), small library (`README` + API reference), larger system (onboarding maps covering stack, directory structure, core architecture, conventions, external integrations, testing, and known concerns).
- **Traceability guard:** cite real `file:line` / CLI commands for behavior claims; mark unverified unknowns as `[TODO]` and intent decisions as `[ASK USER]` rather than guessing.

## 2. Public API, Examples, and Changelogs

- Match language conventions (JSDoc/TSDoc, Google/NumPy docstrings, GoDoc, Rustdoc, XML docs) and verify every parameter/return type against the real signature.
- Test snippets or cross-check flags against current code/help output before shipping.
- Separate contributor internals cleanly from user-facing release highlights.

## 3. Pinned onboarding page with run evidence

Read when someone asks for a "how do I set this repo up, test it and run it" page that a new teammate can trust. The idea (own words) comes from `repo-onboarding` of `tinh2/skills-hub-registry`, which has no licence, so nothing was copied.

- **Pin it.** Put the commit SHA (`git rev-parse HEAD`), the date and the branch at the top. The page describes that tree and nothing else.
- **Run, then label.** Execute each setup, build, test and run command from a clean checkout when you can, and tag every one:
  - `VERIFIED`: it ran. Give the date and the result (exit code, test count, the line that proves it).
  - `FAILED`: it ran and broke. Show the error and the first thing you tried. Do not hide it or edit the page to match.
  - `NOT-RUN`: you did not execute it. Say why (needs a secret, a VPN, a paid service, too slow, destructive).
- **Invent nothing.** A command comes from a manifest, a script or a CI file you can cite. If you cannot find it, write `[TODO]`. Never fill a gap from habit.
- **Detect stale.** A reader compares the pinned SHA with `git rev-parse HEAD`. If they differ, run `git diff --stat <pinned>..HEAD -- <manifests, CI files, scripts>`: a change there means the labels may no longer hold, so re-run before trusting them.
- **Keep it small.** Prerequisites, setup, test, run, and a short "where things live" table. Layout and architecture belong to section 1 and to `knowledge-map`.
