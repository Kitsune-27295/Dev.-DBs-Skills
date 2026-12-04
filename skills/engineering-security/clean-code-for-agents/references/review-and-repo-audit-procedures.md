# Review and repo-audit procedures: diff review lens and whole-repo quality order

Last verified 2026-12-02. Synthesis of ideas from a public MIT-licensed "lazy senior developer" skill set (the review and audit skills; attribution in [sources.md](sources.md)), restated in this skill's own words and fitted to the pack. It adds two read-only procedures that `SKILL.md` does not hold: the **lean lens on a diff** and a **whole-repo quality audit** whose last pass is this skill's removal audit. The removal rules (consumer evidence, candidate record, classification, hand-off) stay in `SKILL.md` and the other references.

Both procedures **report and change nothing**. Edits start only after the user picks findings by number, and then follow section 8 of `SKILL.md`.

## 1. Which procedure

| Request | Procedure | Owner of the whole job |
|---|---|---|
| "Review this diff / PR / last commit" (correctness, standards, spec) | section 2 | `code-review`; this skill adds only the lean lens |
| "Is this change over-engineered?", "review this diff for over-engineering" | section 2, lean items only | this skill |
| "Audit the repo for what to delete" | `SKILL.md` sections 1 to 8 | this skill |
| "Audit the whole repo: bugs, security, load, tests, speed, bloat" | section 3 | this skill orders it, neighbors own each pass |

## 2. Diff review: checklist and hand-off

1. **Fix the target.** What the user names (uncommitted or staged changes, a branch, a PR, files); nothing named means the uncommitted changes, or the last commit if there are none. Say it back in one line.
2. **Read beyond the diff.** Callers of every changed function, the functions it calls, the tests, the README. A change can break code it does not touch: when a signature, return value or behavior changes, search every caller. Trace the real flow (where data comes in, what is stored, what leaves).
3. **Find the expected load** in the repository (README, deploy config): one person running a script, or many users and processes at once. Judge scale against it and **state the load you assumed**.
4. **Hand the diff review to `code-review`** for the standards and spec axes. Give it the target and the six questions below as the order of attention; do not re-run its parallel passes here.
5. **Run the lean lens yourself** (question 6) with the consumer-evidence rule of `SKILL.md` section 4, because "code that should not exist" is this skill's domain.

The six questions, in order of importance (a lean change that is wrong or unsafe is still wrong):

| # | Question | Signals to look for |
|---|---|---|
| 1 | Is the **logic right**? | wrong result or crash; unhandled edge (empty, zero, last item, rounding, time zones); a caller broken by the change; a fix applied in one caller while the shared function stays broken |
| 2 | Is it **safe**? | injection, weak randomness, secrets in code, missing checks on user input (rules: `security-audit`, `never-trust-the-client`); data loss from swallowed errors, writes in the wrong order, no transaction |
| 3 | Does it **hold under the real load**? | check-then-write races; the same work done by every process; memory or lists that only grow; a query per item; quadratic work on big input; per-process state that must be shared |
| 4 | Is **risky code tested**? | a new branch, parser, money, security or data write with no test that fails when it breaks; one good test beats broad coverage (design: `tdd`) |
| 5 | Is it **fast enough**? | a big slowdown is a problem; a small gain such as repeated work in a hot loop is a suggestion (measure before fixing: `application-performance`) |
| 6 | Does **every line earn its place**? | delete (dead code, unused options, speculative features); reuse (the repository already has this helper, name its path); platform or standard library already does it, or a new dependency for a few lines; abstraction with one implementation or config nobody sets; near-copies that must change together; one function doing several unrelated jobs (split by job, never by line count, never into helpers that only shorten a function) |

Lean items (question 6) get the candidate record of `SKILL.md` section 5 when the claim is a removal; a one-line finding is enough for a plain "use the helper at `path`".

## 3. Whole-repo quality audit: order and delegation

Same six questions, run in this order across the repository, because a hole in correctness or safety outranks any amount of bloat:

| Pass | Look for | Neighbor to use when a finding needs more than reading |
|---|---|---|
| 1. Bugs | callers that disagree with what a function returns; the same rule applied differently in two places; the edge cases in question 1 | `diagnosing-bugs` to reproduce a suspected hard bug |
| 2. Security | question 2 | `security-audit` for the full read-only review; `security-audit` for design-level exposure |
| 3. Real load | question 3 against the assumed load | `application-performance` to measure |
| 4. Missing tests | question 4, on the riskiest paths first | `ci-test-reliability` for a test register; `tdd` to write one |
| 5. Speed | question 5 | `application-performance` |
| 6. What to delete or merge | question 6 | this skill: `SKILL.md` sections 2 to 8 |

Steps:

1. **Map first.** Scope is what the user names (a folder, a package, the whole repository); nothing named means the whole repository. Read the README, deploy and build config, dependency list, entry points (main, routes, handlers, jobs, commands) and the tests. Find and state the expected load.
2. **Trace the main flows end to end** and read fully the paths with user input, money, authentication, data writes, background jobs and anything shared between processes. In a large repository go deep where a mistake costs most, not file by file, and **list the parts you did not read**.
3. **Run the passes in order.** Delegate bounded domains as in section 2 of `SKILL.md`; each agent returns concrete cases, not opinions.
4. **Check every finding before reporting** (section 4 here).
5. **Rank and cap** (section 5 here) and report.

## 4. Check before you report

- Every finding needs a **concrete case**: "this input or situation leads to this wrong result". No case, no finding.
- Re-read the lines and confirm: the caller exists, the value can really be empty, the code really is unused. For "unused", apply the whole consumer-evidence rule (`SKILL.md` section 4), not a single search.
- A comment of the form `shortcut: <limit>, <upgrade trigger>` that names its limit is a **decision, not a finding**, unless the expected load already crosses the limit (the marker convention is in [shortcut-debt-ledger-and-levels.md](shortcut-debt-ledger-and-levels.md)).
- Propose the **smallest fix that works**, preferring one that deletes code. Never propose a layer, framework or config the problem does not need.
- No style taste, no "consider", no vague worry. A relocation of complexity is not a fix (`SKILL.md` section 3).

## 5. Finding format and ranking

Number findings across all groups so the user can answer "fix 2 and 5". Skip empty groups. Order inside a group: most important first.

| Group | What goes in it |
|---|---|
| **Must fix** | a bug, a security hole, data loss, anything that breaks at the expected load |
| **Should fix** | risky code without a test, real slowness, duplication, a function that mixes jobs, code that should not exist (with complete evidence) |
| **Nice to have** | small speed-ups, shorter forms, lean items classified protected or insufficient evidence |

Each finding has a bold title with `file:lines`, then four parts of one or two short sentences:

- **What this is**: what the code does, for a reader who has never seen it.
- **Problem**: what goes wrong, with the concrete case.
- **Fix**: the smallest change.
- **If we skip it**: the consequence.

Example (invented for illustration):

> 3. **Export job holds every order in memory** (`jobs/export.py:L12-30`)
> - **What this is:** A nightly job writes all orders of the day to a file.
> - **Problem:** It loads the full list first. At the assumed load (a few thousand orders a day) it is fine; at the 400,000 orders in the seed data it needs several gigabytes and the job is killed.
> - **Fix:** Write rows in chunks as they are read; nothing else changes.
> - **If we skip it:** The export silently stops on busy days and nobody notices until a report is missing.

Close the report with:

- `What this change does:` (diff) or `What this repo does:` (audit) in two or three sentences at the top, with the load you assumed.
- `Verdict:` ship, or "fix 1 and 3 first" (diff); healthy, or what to fix first (repo).
- `Lean: -N lines possible.` (and `-M dependencies` for a repo) when lean findings exist, as an estimate from the evidence, not a promise.
- `Not checked:` the parts you did not read or could not run. Never call a partial search exhaustive.

Caps: a repository audit reports at most about 20 findings by default and says how many smaller ones were left out; the user may raise the cap. A diff report has no cap. Nothing found: say so in one line and one line on what was checked.

Plain wording: short sentences and everyday words, and explain a technical term the first time it appears; the reader may be new to the code.

## 6. Boundaries

- Fixing the findings, deleting code or writing the missing tests is a separate step the user asks for. Removals follow the route in [safe removal and delegation](safe-removal-and-delegation.md).
- This is a **static review**: no claim about measured speed or load without a measurement (`application-performance`).
- A review of someone else's repository before adopting it is `dependency-supply-chain`, not this procedure.
