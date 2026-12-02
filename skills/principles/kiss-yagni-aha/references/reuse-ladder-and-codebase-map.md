# Reuse ladder and codebase map: where a capability comes from before you write it

Last verified 2026-12-02. Synthesis of ideas from a public MIT-licensed "lazy senior developer" skill set (attribution in [sources.md](sources.md)), restated in this skill's own words. `SKILL.md` section 2 orders the constructs **inside** new code and section 8 points to `dependency-supply-chain` for library research; this file adds the order of **sources** to try before any new code exists, plus a cheap way to see what the repository already has. Shortcut markers, pushback levels and the never-cut list are in [the ledger reference](shortcut-debt-ledger-and-levels.md).

## 1. The ladder: stop at the first rung that holds

Run it **after** you have read the task and the code it touches, never instead of reading.

| Rung | Question | If yes |
|---|---|---|
| 0 | Does it need to exist at all? | No: skip it and name what you left out in one line (`SKILL.md` section 1, question 1) |
| 1 | Is it already in this codebase (a helper, component, service, pattern)? | Use it the way the surrounding code uses it |
| 2 | Does the platform or the standard library do it? | Use that, **unless the project has its own**: a house component beats a native widget |
| 3 | Is an already installed dependency able to do it? | Use it. Never add a dependency for a few lines; adding one at all is `dependency-supply-chain` |
| 4 | Can it be one line a reader understands at a glance? | Write the line (a line that needs decoding does not count) |
| 5 | Otherwise | The minimum code that works, picked by the ordering in `SKILL.md` section 2 |

Rung 1 sits above rung 2 on purpose: duplicating something the repository already owns is the failure that reads as new code and is invisible in a diff. Rung 2 yields to rung 1 when the project has its own version, so the codebase stays consistent.

## 2. Rules that travel with the ladder

- **No wrapper, conversion, option, config, boilerplate or "for later" code** that nobody asked for. Keep a value in the form the platform already gives you; converting to a string, a custom type or an intermediate shape and back is code with no caller.
- **Keep the structure the codebase has**: its layers, interfaces and conventions. Deletion beats addition; a new layer is a bet that callers will change for the same reason (`SKILL.md` sections 5 and 6).
- **Comment only the why the code cannot show**, in one line. A comment that restates the code is noise; a limit with an upgrade trigger uses the `shortcut:` form instead.
- **Replacing a helper is a behavior change.** A project helper often differs from the obvious hand-written version in ways that matter (a slug function that transliterates accents, a money formatter with a rounding rule). Open the helper and read its contract before you reuse it or swap it out.

## 3. Codebase map: see what exists without a long search

Use at the start of a task in an unfamiliar or large repository, when the question is "did we already write this?".

1. **List source files** with the version-control file list (`git ls-files`), so ignored output is excluded. Keep only source extensions.
2. **Skip** tests, generated, vendored and build files, migrations and fixtures: they are not reusable code.
3. **Extract top-level names** per file: public functions, classes, exports, types. A regular expression per language is enough for a map; it is not a parser and misses nested or dynamically defined names.
4. **Group by folder, one line each, inside a small budget** (the vendor tool used about 2,000 characters), listing shared-code folders first (`util`, `lib`, `common`, `shared`, `core`, `services`, `components`, `hooks`, `models`, `schemas`, `api`). In a folder with many files, one name per file is enough to show what is there.
5. **Read a file only when a name looks like a match**, then check the contract (inputs, edge behavior, errors) before reusing it. A name shows that something exists, not that it fits.
6. **Search by job, not by name**: the same job is often named differently in two places, and a fresh duplicate usually hides behind a different verb.

Limits: a map built from names cannot see dynamic registries, generated code or behavior; when the map and a grep disagree, trust the grep and read the code.

## 4. Self-check before you finish

For each new function or component you added, you can say in one line which existing helper you looked at and why it did not fit. If you cannot, run section 3 once more. Two near-identical helpers in one change is the signal; handle the merge with the duplication triage in `SKILL.md` section 3.

## 5. When you delegate

A rule you hold in the parent conversation does **not** reach a subagent you start: the vendor needed a dedicated hook to inject its ruleset into subagents. In this pack, put the rungs you want enforced and the never-cut list in the subagent brief itself, and ask for the closing "skipped / not checked" line back. For choosing model and effort per delegation, see `model-effort-routing`.

## 6. How well does it work? (vendor claim, read with care)

In the vendor's own tests, the "already in this codebase" rung did not change behavior on the models tried: both the no-skill and the skill arm reused a hidden helper in every run, so its benefit was recorded as **unproven rather than demonstrated**; the vendor noted that triggering duplication would likely need a far larger, messier codebase. Treat the rung as sound guidance whose effect you should check in your own repository. Method and caveats: [benchmark method and command map](benchmark-method-and-command-map.md).
