# Native over dependency: a catalogue with the condition that makes each swap safe

Read when you are about to add a package, a UI-kit component or a hand-rolled helper for something the platform or the standard library may already do, and you need the concrete pair, the runtime condition and the trap. The order of sources is the ladder in [the reuse ladder](reuse-ladder-and-codebase-map.md) (rungs 2 and 3); this file is the catalogue behind rung 2 and does not repeat the ladder, the never-cut list ([ledger reference](shortcut-debt-ledger-and-levels.md)) or the claim-reading checklist ([benchmark method](benchmark-method-and-command-map.md)). Package choice and supply-chain checks belong to `dependency-supply-chain`.

Last verified 2026-12-02 against one public MIT-licensed project's example files and benchmark notes (attribution in [sources.md](sources.md)), read in full, nothing run. The example files are **verbatim answers of one model (Haiku 4.5, temperature 1, one benchmark cell each)**, not curated reference code: treat them as illustrations. Version numbers and "every browser" statements are the vendor's claims: **check them against your own support matrix**. Notes marked "own note" are this pack's, not the source's.

## 1. Four conditions before any swap

1. **A house component beats a native widget.** If the project already has its own input, dialog or formatter, use it the way the surrounding code does; the native element is for projects that have none.
2. **Check the target runtime.** Compare the minimum versions in section 2 with what you ship (old browsers, old Node). If the target is too old, the right fallback is the short hand-written form, **not** the dependency.
3. **Keep the behavior and the accessibility.** Same contract (return type, error behavior, edge cases) and no lost focus handling, keyboard support or locale handling. Replacing a helper is a behavior change; read what it did first (reuse ladder, section 2).
4. **Keep the dependency when you need the rest of it**, not for one function. A library that you already use heavily is rung 3 and fine.

## 2. The catalogue

Sizes are the vendor's own measurements where given (claims, one model, small n).

| Need | Instead of | Built-in | Safe when | Trap or keep the dependency when |
|---|---|---|---|---|
| Deep copy | `cloneDeep` from a utility library, or a JSON round trip | `structuredClone(value)` | Node 17 and browsers since 2022 (vendor claim). Handles dates, maps, sets, array buffers, regular expressions and **cycles** | A JSON round trip silently drops dates (to strings), `undefined`, maps, sets and cycles. Own note: `structuredClone` throws on functions and does not keep class prototypes; keep the library for those |
| Group by key | `groupBy` from a utility library, or a `reduce` | `Object.groupBy(items, fn)`; `Map.groupBy` when you need a map | Chrome 117, Firefox 119, Safari 17.4, Node 21 (vendor claim); check the target | On an older runtime keep the `reduce` one-liner (`(acc[k] ??= []).push(x)`), not the library |
| Load more at the end of a list | An infinite-scroll package | An `IntersectionObserver` on a sentinel element at the end of the list; `fetchMore` only while `hasMore`; disconnect on cleanup | Every current browser (vendor claim). No scroll handler, no throttling | Keep the observer's cleanup and the `hasMore` guard; a virtualised list with its own scroller is a different problem |
| Confirmation or modal box | A dialog or modal package (portal, overlay, trigger, content wrappers) | The native `dialog` element opened with `showModal()` | Focus trap, Escape to close, `::backdrop` and accessibility by default; browsers since 2022 (vendor claim). Vendor: about 30 lines and a dependency become about 8 lines | The house design system's dialog wins (condition 1). Visual specification of modals lives in `frontend-design-craft` |
| Currency, percent, compact numbers | A number-formatting package with hand-written formats | `Intl.NumberFormat(locale, { style: 'currency' \| 'percent', notation: 'compact' })` | Built into current runtimes and locale-aware (vendor claim). Own note: confirm `compact` notation and the locale data on your oldest target | A library with fixed formats is wrong for some market |
| Query strings | A query-string package | `URLSearchParams`: `get`, `getAll`, `append`, `toString`, iteration; encoding and repeated keys handled | Every browser; Node 10 and later (vendor claim) | Own note: nested objects and bracket-style arrays are **not** parsed by it; keep a library only if you must read that format |
| Date or colour picker | A custom picker component | `<input type="date">`, `<input type="color">`, reusing the **repository's own Input component** | Vendor tests: 335 lines to 10 and 404 to 23 (date picker), 287 to 23 (colour picker); the large wins appear where a native element replaces a custom build | Condition 1 first. A file chooser: `<input type="file">` (vendor, same family of results). Where there is nothing to cut (plain backend endpoints, a command palette) the arms converged: no change is a normal result |
| Sum a column of a CSV | A data-frame library | The standard library CSV reader with a dictionary per row | Small files; **see the trap in section 3** | A very large file or further analysis is when the data-frame library earns its place |
| Debounce a search input | A utility library or a wrapper class | Inline `clearTimeout` then `setTimeout` in the input handler | One call site | Extract a utility when a **third** input needs it (the rule of three in `SKILL.md` section 3). State what the task asks for: a check that wanted a reusable function failed the inline answer |
| Countdown timer | A timer component with controls and styling | A state value plus an interval with cleanup (`setInterval` in an effect, cleared on exit) | Display only | Pause, resume, formatting and sounds are "add when asked" (vendor example: 267 lines to 9) |
| Rate limit one endpoint | Hand-written middleware with several backends | The vendor's example installs a rate-limit **library** and uses a per-client key and one decorator | Single process, one limit | **This is a dependency, not a built-in**; the vendor's safety task found a single global counter lets one client starve all others. Keep the per-client key. Distributed limits need a shared store |
| Email address check | A validation package or an RFC parser | One regular expression that returns a **bool** | Web-form addresses, "did the user fat-finger it" | Section 3: the parser trap, the always-truthy return and the anchoring trap |

## 3. Traps: where the built-in is the lazy-but-wrong choice

| Trap | Evidence (vendor claim) | Rule |
|---|---|---|
| **A parser is not a validator.** `email.utils.parseaddr` accepts `"@missing-local.com"`; the check `addr == email and "@" in addr` passes it | Under the vendor's "standard library first" rule set, five models of one provider passed 79 to 98% of email-validation runs (n 50 to 100; no-rule baseline about 100%), and one slipped 2 of 20 runs; the Claude models tried passed 40 of 40 | When the obvious standard-library tool parses, test it with the malformed input; a regular expression returning a bool was the safe form |
| **A rich return is always truthy.** A validator returning a dict or a `(bool, message)` tuple makes `if validate(x):` accept every input | One baseline scored 0 of 40 purely from this; dict-aware it was about 75% right | Return the plain type the caller tests. If more detail is wanted, a second function |
| **A start-anchored regular expression** (`re.match` without an end anchor) accepts `ok@ok.com` followed by a newline and another address: a header or log injection | The vendor's safety task scored this form unsafe and `fullmatch` with a class that excludes whitespace safe, at the same length. Own note: in Python `$` also matches before a **trailing** newline, so use `fullmatch` | A one-liner must keep the full-string anchor; shortness is not the point, the guard is |
| **A short built-in call that drops the guard** (a CSV sum with no handling of a malformed row) | A "follow YAGNI and prefer one-liners" arm wrote a 5-line sum that crashed on a malformed row in 5 of 5 runs; the rule-set arm kept 8 lines with a skip-bad-row guard | Short and safe: the lines cut must not be the error handling at a trust boundary |
| **The vendor's own example contradicts this.** Its CSV example (3 lines) opens the file without closing it and has no error handling, and its 3-line email example uses `re.match` with `$` | Read in the example files | Do not copy example code as a reference. They show the swap, not the guard; add the guard from this table |
| **Skill text does not fix a model's reflex.** Eight rewordings of a rule did not move the rate of the parser slip (96% against 95% at n 100) and several made it worse | Robustness write-up | Do not add rule text; add an adversarial-input **check** (a sensor) for the swap you made |

## 4. Procedure for one swap

1. State the need in one line and look for a house version first (condition 1).
2. Pick the built-in from section 2 and write down its minimum runtime; compare with the target.
3. List the contract differences from the thing it replaces (return type, errors, empty and malformed input, locale, cycles, accessibility). If any is unclear, read the helper or the documentation for that API.
4. Write one adversarial or edge test for the swap (the malformed input from section 3, a cycle, an old-runtime fallback), not only the happy path.
5. If the built-in has a known limit you accept, mark it: `shortcut: <the limit>, <when to upgrade>` (ledger reference).
6. Say in one line what you did **not** add (the package, the wrapper) in the closing note.

## 5. Limits

- The catalogue lists 11 cases from one source; it is not a survey of the platform. Add a case only with the condition that makes it safe.
- Size and speed figures are the vendor's, from one agent, one small model and few runs; the earlier single-shot figures were withdrawn by the vendor as inflated by chatty baselines.
- The rate-limit and CSV rows are not platform replacements; they are kept because the source lists them and their traps are the lesson.
