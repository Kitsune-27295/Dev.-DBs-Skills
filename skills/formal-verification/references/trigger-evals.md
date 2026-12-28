# Evals

## 2026-12-28: vendored tool, Windows, Node 26

- Upstream tests run against a copy of `scripts/` outside the repository, with a preload that runs the fake Java with Node (Windows cannot execute a shebang script), and the same way on the untouched upstream scripts.
- Golden replay of the recorded corpus: 66 of 66 pass (33 models, with Unix and Windows line endings).
- Twelve test files: upstream 250 pass, 26 fail, 2 cancelled, 62 skipped of 340; vendored 240, 27, 2, 62 of 331.
- The whole difference is `lean-deps.test.ts`, which imports the removed `mise` helper. With that import dropped, 9 of 10 pass; the tenth asserts the removed helper. The other failures have the same names in both runs (POSIX symlinks, launcher and executable stubs, among others not diagnosed).
- Smoke run: a missing `tla2tools.jar` and a missing Lean both stop with exit 2, a message and no output folder.
- Not run on Windows: TLC and Lean for real, Deno and the renderer. Real TLC, Lean and Deno ran later in Linux containers
  (`scripts/UPSTREAM.md`).

## Trigger evals

Prompts 501 to 505 (split `parity-fresh`), 2 runs each: the description loaded for the model check, the stale TLA+ spec and
the state chart; it missed "prove two workers can never claim the same job" both times and the Lean proof once. No
comparison of output against no skill exists.

## 2026-12-28: a "Use before proving anything, even one function" rewrite was rejected

Prompts 517 to 524 (split `formal-fresh`), 2 runs each, same day and model. The current description loaded this skill in
8 of 10 should-trigger runs; the rewrite in 4 of 10. Kept the current one.
