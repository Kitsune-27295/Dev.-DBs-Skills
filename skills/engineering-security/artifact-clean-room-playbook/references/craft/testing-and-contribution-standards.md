# Testing and Contribution Standards (Adapted Generic Practice)

Read before writing tests for a rebuild, or before opening a change in someone else's repository. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

The studied project's rules are adapted to any stack. Where it cites outside standards (testing, pull requests, accessibility, naming) those were not available; only what its own files state is used. For red-green discipline see `tdd` and `verification-loop`; for browser tests `playwright-qa-orchestrator`.

## 1. Tests that earn their place

- A test guards behaviour a plausible change could break and no other test catches. Skip tests of wiring, constants, code a reader can verify by reading, or library behaviour.
- Assert relations (inside, wider than, changed, ordered before) rather than values you picked or wall-clock timings.
- A bug fix adds a test that fails without the fix, unless the fix is a few lines obvious on reading. A crash fix also adds its input to the hostile-input sweep (a corpus of malformed files and pages every parser must survive).
- One integration test program per package, not one per file.
- Never delete, weaken, ignore or skip a test to get green. Cutting or quarantining tests goes in its own change that lists every removed test.
- Proving a refactor changed nothing: dump outputs for every input combination before and after and compare byte for byte; substring tests miss changed prompts.
- A guard phrase test (a forbidden wording) must use the exact words, appear in what the other case sends, and be broken once on purpose to see it fail.

## 2. Hermetic tests

Tests never touch the network, start installers or GUI programs, write outside a temp folder, read the developer's real configuration, keychain or build-folder variables, or depend on a program being installed. Give each case its own temp folder; use stand-in servers on loopback port zero; point configuration folders at temp. Run the new test on a machine without the optional program. More classes: [pitfall-index.md](pitfall-index.md).

## 3. Cap and limit honesty as test cases

Every cap needs tests for: more items than the cap on every path (including the fallback for hostile input), a complete total beside any capped list, a flag that says the list was cut, and consumers that read all "what was missed" fields. See [pitfall-index-limits-and-parsers.md](pitfall-index-limits-and-parsers.md).

## 4. Live checks owed

Some checks need a real device, account, program or platform. Keep them as a named list ("owed"), run them opt-in (an environment switch, never in the default run), record versions and outcome without personal paths, and write "not run" until they ran. Before a release, check the packaged build, not a source build.

## 5. Contribution flow

Pick an item from the plan, claim it, make one change, run the checks the project lists for the packages you touched, enable the repository's hooks, say in the description what ran and what did not. Contributing under a dual licence means your change carries both. Report vulnerabilities through the private advisory channel, never in a public issue; issue templates ask for no secrets or personal data. Description standard: what changed and why, what ran, what did not, what you could not check. Environment-specific attribution lines are added as the environment requires.

## 6. Accessibility rules for a UI change

Keyboard operable with no trap; moving focus moves the real focus, not only a highlight; each control exposes role, a name that starts with its visible label, state and editability; a change away from focus is announced through a live region; text 4.5:1 and controls 3:1 contrast; colour never the only signal. With every screenshot, read the accessibility tree too. Test with the real focus state as the previous frame ended, because libraries may clear focus before app code runs.

## 7. Localisation

Use source-language keys; translation files map key to translation; keep placeholders intact; key sets must match the source; a missing translation falls back to the source language and never blocks a release. Add new strings in a per-branch fragment file to avoid conflicts. A new language and a new string merged at the same time need the string in the new catalogue too. A tool's title is a user-facing string and needs a translation. Fill placeholders in one pass over the template, never by chained replaces.

## 8. Naming and design tokens

Name features in your own words; do not reuse another company's trademarked product or feature names. For a UI project keep one scale of sizes, colours and fonts (tokens), components in one place, both themes tested, no ad-hoc values. Size sibling controls together, not one by one, and measure rendered pixels of a whole screen in both themes. (GUI-toolkit specifics are excluded; see [coverage-matrix.md](coverage-matrix.md).)
