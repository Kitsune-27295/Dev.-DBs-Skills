---
name: clean-code-for-agents
description: "Write, simplify, review, and audit code with Ponytail lazy-senior-dev discipline: solve the whole problem with the least new code via the Reuse-First Ladder (skip -> codebase -> stdlib -> installed dep -> one-liner -> minimal code), counter LLM bloat (speculative layers, options, dead code, redundant comments), track deliberate deferrals with `shortcut:` debt ledgers, and run 6-question diff reviews, whole-repo quality audits, consumer-evidence deletion audits, and blast-radius checks. Not for architectural YAGNI/AHA theory (use `kiss-yagni-aha`), SOLID/DRY overview (use `solid-principles`), module seams (use `codebase-design`), or two-axis PR spec/standards review (use `code-review`). Use when writing or editing code, cleaning up AI-generated bloat, self-reviewing a diff, reviewing code for over-engineering, auditing a repo for bugs/bloat/dead code, or listing `shortcut:` debt."
---

# Clean Code for Agents (Ponytail Discipline)

One idea: **the best code is the code never written; solve the whole problem with the least new, safe, tested code.** Built on the Ponytail lazy-senior-dev discipline (MIT, [sources](references/sources.md)) fused with public engineering guides and consumer-evidence removal rules.

## Modes

| Mode | Go to | Read when |
|---|---|---|
| **Authoring & Self-Review** (default, `full`) | Sections 1–5 below | Writing, editing, or simplifying code; self-reviewing your diff before handoff |
| **Diff Review** (read-only) | [review-and-repo-audit-procedures.md](references/review-and-repo-audit-procedures.md) §2 | Reviewing a diff/PR/commit for logic, safety, load, tests, speed, and bloat |
| **Whole-Repo Audit** (read-only) | [review-and-repo-audit-procedures.md](references/review-and-repo-audit-procedures.md) §3 | Auditing a folder/package/repo end to end for bugs, security, load, tests, speed, and bloat |
| **Simplification & Safe Deletion** | [mode-simplification-audit.md](references/mode-simplification-audit.md) | Finding and safely deleting dead/redundant APIs, flags, configs, or subsystems with consumer evidence |
| **Shortcut Debt Ledger** (read-only) | [shortcut-debt-ledger-and-levels.md](references/shortcut-debt-ledger-and-levels.md) §2 | Listing `shortcut:` / `ponytail:` markers or setting pushback level (`lite` / `full` / `ultra`) |
| **Change Impact Analysis** (read-only) | [mode-change-impact.md](references/mode-change-impact.md) | Mapping pre-edit blast radius across code, data, interfaces, tests, docs, and release |

Precedence: **Safety & correctness first** -> **Project conventions & linters** (`CN-01`) -> **This skill**. Rule IDs are defined once in [rule-registry.md](references/rule-registry.md).

## 1. Before you write (Scope & Reuse-First Ladder)

Read the request and the code it touches. List every place the change must reach: **callers, tests, fixtures, config, exports, docs**. Check what it could break for users (data loss, exposure, broken callers). That is scope; extra features are not.

Take the **first rung** of the Reuse-First Ladder that fully works ([codebase map](references/reuse-ladder-and-codebase-map.md)):

0. **Does it need to exist?** Skip features, options, and flexibility nobody asked for (`SIM-01`, `SIM-02`). Vague request -> build the smallest version that does the core job.
1. **Already in this codebase?** Reuse the existing helper, component, service, or pattern (`SIM-04`). Search by job, not only by name, and read its contract before reusing.
2. **Standard library or platform feature?** Use it, unless the project already has its own house helper.
3. **Already installed dependency?** Use it. Never add a dependency for a few lines (`dependency-supply-chain`).
4. **One clear line?** Write one line a reader gets at a glance (a one-liner needing decoding is not short).
5. **Minimum code that works:** Plain function -> plain data + functions -> composition -> stateful class -> pattern only after two real variants (`kiss-yagni-aha`).

## 2. Authoring rules (Lazy about the solution, never about the change)

- **Finish the whole change:** Update every caller, test, fixture, export, and doc affected (`SC-03`). No `TODO` dodging requested work (`CM-05`).
- **Deletion beats addition (`DC-01`):** Remove unused imports, helpers, dead branches, and commented-out code (`CM-03`). No one-implementation interfaces, single-use wrappers, pass-throughs, or speculative options/flags (`SIM-01`, `FN-04`). Keep values in the platform's native shape.
- **Root-cause bug fixes:** Grep every caller of the function you touch, then fix the root cause once in the shared code rather than patching one caller (`SIM-04`). Preserved error handling and validation travel with moved/merged code.
- **Edge cases & tests:** Between options of equal size, pick the one right on edge cases (empty, zero, last item, rounding, time zones). Non-trivial logic (branches, loops, parsers, money, security) ships with a focused test that fails without the fix (`SC-03`).
- **Functions & naming (`FN-01`–`FN-11`, `NAM-01`–`NAM-05`):** Intention-revealing names (with units like `timeout_ms`), guard clauses / early returns over deep nesting, bound loops over external work, cleanup once (`with`/`finally`), named constants. Numeric limits (e.g. 3 nesting levels, ~60-70 lines) are soft triggers; project linters win.
- **Comments (`CM-01`–`CM-07`):** Rename before commenting. Comment only *why*, never *what*; comments must stand alone at `HEAD`. Deliberate deferrals use one line: `shortcut: <the limit it has>, <the trigger to upgrade>` ([ledger](references/shortcut-debt-ledger-and-levels.md)).
- **Errors & boundaries (`EB-01`–`EB-05`):** Handle only failures that can occur here; validate untrusted input with errors; fail fast with context; never swallow errors silently.
- **Surgical scope (`CN-02`, `SC-02`):** No unrelated reformatting or renames inside a functional change; report unrelated problems instead of silently rewriting them.

## 3. Never cut for simplicity

Simplicity applies to features, flexibility, and structure — **never** cut:
- Validation at trust boundaries (`never-trust-the-client`, `validator-input-parser`);
- Error handling preventing data loss or silent corruption (`error-handling-problem-details`);
- Security controls (`security-audit`), accessibility, or hardware/sensor calibration;
- Anything the user explicitly requested (raise doubts in one line under `lite`/`full`/`ultra`, then build it).

## 4. Pre-handoff self-review & closing line

Run cheapest checks first on changed files:
1. Run formatter, linter, typechecker, and tests (`CN-01`, `SC-03`).
2. Scan diff for dead code, commented code, and `TODO`/`FIXME` (`DC-01`, `CM-03`, `CM-05`).
3. Inspect every new file, class, parameter, option, and `try/except`: if no real caller or failure path needs it, inline or delete (`SIM-01`, `EB-01`).
4. Read the diff line by line (`SC-04`).
5. **Closing line:** End coding replies with 1–2 lines stating what you skipped or did not check, and any risk the user must know.

## 5. Deep references

- [review-and-repo-audit-procedures.md](references/review-and-repo-audit-procedures.md) — read when reviewing a diff/PR (`ponytail-review`) or auditing a whole repository (`ponytail-audit`).
- [mode-simplification-audit.md](references/mode-simplification-audit.md) — read when surveying a codebase to delete dead/redundant code with consumer evidence (`consumer-evidence-and-reachability.md`, `removal-candidates-catalog.md`, `safe-removal-and-delegation.md`).
- [shortcut-debt-ledger-and-levels.md](references/shortcut-debt-ledger-and-levels.md) — read when scanning `shortcut:` debt (`ponytail-debt`), setting `lite`/`full`/`ultra` pushback, or checking the never-cut list.
- [reuse-ladder-and-codebase-map.md](references/reuse-ladder-and-codebase-map.md) — read when mapping an unfamiliar repo before writing new helpers.
- [mode-change-impact.md](references/mode-change-impact.md) — read when mapping pre-edit blast radius or rollback safety.
- [rule-registry.md](references/rule-registry.md) & [rule-conflicts-and-resolutions.md](references/rule-conflicts-and-resolutions.md) — read when citing rule IDs or resolving conflicts (`CF-01`–`CF-12`).
- Style & smell details: [simplicity-and-complexity-bias-of-llms.md](references/simplicity-and-complexity-bias-of-llms.md), [code-smells-for-agent-generated-code.md](references/code-smells-for-agent-generated-code.md), [clean-code-heuristics-canonical.md](references/clean-code-heuristics-canonical.md), [comments-why-not-what.md](references/comments-why-not-what.md), [comments-stand-alone-at-head.md](references/comments-stand-alone-at-head.md), [google-review-standard-and-looking-for.md](references/google-review-standard-and-looking-for.md), [linux-kernel-style-functions-and-comments.md](references/linux-kernel-style-functions-and-comments.md), [power-of-10-and-tigerstyle-transferable-rules.md](references/power-of-10-and-tigerstyle-transferable-rules.md), [agent-guideline-files-reviewed.md](references/agent-guideline-files-reviewed.md), [trigger-evals.md](references/trigger-evals.md).
