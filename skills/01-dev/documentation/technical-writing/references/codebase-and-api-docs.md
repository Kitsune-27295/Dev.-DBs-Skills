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
