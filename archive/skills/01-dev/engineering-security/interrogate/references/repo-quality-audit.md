# Whole-repo quality audit (one-shot report)

Ideas from `dietrichgebert/ponytail` (`ponytail-audit`, MIT License, Copyright (c) 2026 DietrichGebert), restated in this pack's own words. Use it when the user asks to audit a folder, a package or the whole repository rather than a diff; for a diff, the main `interrogate` procedure applies. It reports and changes no code.

## Contents
- Map first
- What to look for, in priority order
- Gate before reporting
- Report shape

## Map first

1. Scope is what the user names; nothing named means the whole repo.
2. Read the README, build and deploy config, dependency list, entry points (main, routes, handlers, jobs, CLI commands) and the tests.
3. Decide the expected load (one person running a script, or many users and processes at once), judge scale against it and state the load you assumed.
4. Trace the main flows end to end: what comes in, what is stored, what goes out. Read fully every path that touches user input, money, auth, data writes, background jobs or state shared between processes.
5. In a large repo go deep where a mistake costs most, not file by file, and list what you did not read.

## What to look for, in priority order

1. **Bug:** a wrong result or crash, a missed edge (empty, zero, last item, rounding, time zones), a caller that disagrees with what its callee returns, one rule applied two ways.
2. **Risk:** security holes (see [security-attack-classes.md](security-attack-classes.md)) and data loss (swallowed errors, writes in the wrong order, no transaction).
3. **Scale:** fine for one user, wrong for many: check-then-write races, work every process repeats, ever-growing memory or lists, a query per item, quadratic work on big input, per-process state that must be shared.
4. **Missing test:** risky logic (branch, parser, money, security, writes) with no test that fails when it breaks. Ask for one good test, not coverage.
5. **Speed:** a large slowdown is a problem; a small hot-loop win is a suggestion.
6. **Lean:** code that should not exist or should be smaller: delete (dead code, unused options and flags, speculative features), reuse (two helpers doing one job), standard library or platform instead of a dependency, YAGNI (an interface with one implementation, a pass-through wrapper), merge near-copies that change together, split a unit that does several unrelated jobs (by job, never by line count). The ladder for the fix is in `principle-laziness-protocol`.

## Gate before reporting

- Each finding needs a concrete case: this input or situation produces this wrong result. No case, no finding.
- Before calling anything unused, search the whole tree, including tests, fixtures, config and string or dynamic references (`principle-subtract-before-you-add`).
- A `shortcut:` comment that names its limit is a recorded decision, not a finding, unless the expected load already crosses that limit.
- Propose the smallest fix that works, preferring fixes that delete code. No style taste, no "consider", no vague worry.

## Report shape

Plain words; explain a technical term the first time.

1. `What this repo does:` two or three sentences, plus the load assumed.
2. Findings in three groups, most important first, empty groups skipped: **Must fix** (bug, security, data loss, breaks at the expected load), **Should fix** (untested risky code, real slowness, duplication, mixed-job units, code that should not exist), **Nice to have**. Number findings across groups so the user can say "fix 2 and 5"; at most 20, and say how many smaller ones were left out.
3. Each finding has four short parts: what this code is, the problem (with the concrete case), the fix, and what happens if it is skipped. Cite `path:line`.
4. End with `Verdict:` (healthy, or what to fix first), `Lean:` the lines and dependencies that could go, and `Not checked:` what was not read or run.

Nothing found: `What this repo does:`, then `Healthy. Nothing to fix.` and one line on what was checked.
