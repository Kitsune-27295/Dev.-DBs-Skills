# ADR 0007: The foundation carries every pstack and superpowers rule, and a test holds it

- Status: accepted (2026-12-28). Amends [ADR 0006](0006-foundation-from-pstack-and-superpowers.md).

## Context

ADR 0006 synthesised the foundation by mechanism, deferred some capabilities and recorded what was not adopted per
source file. Nothing showed, rule by rule, what had been kept. Coverage was stated from judgment ("assessed",
"covered"), twice without every file having been read, and the owner requires the foundation to come from all and each
skill of `upstream/pstack` and `upstream/superpowers`.

## Decision

1. Every rule, step, gate and output contract of the 75 upstream skills has a home in `skills/`, including the
   capabilities point 6 of ADR 0006 deferred. The owning skill takes it, in a reference when it is branch detail. A new
   skill only when no skill can own it and the listing budget holds it.
2. What is not carried as written is one of two cases, each recorded: **changed**, when it would act without the user's
   authorization (publish, commit, push, message, delete work), breaks a standing rule of the owner (for example a
   guard for a state that cannot happen) or contradicts another carried rule, and the chosen form is carried; **host**,
   when it only works on one product, and its transferable mechanism is carried.
2a. A behavior that upstream implements as a portable script is carried with the script, vendored under its licence with
    an `UPSTREAM.md` and run once before it counts.
3. A parity ledger (`docs/parity/ledger.tsv`) has one row per upstream rule: source, status, catalog file and an exact
   phrase of that file.
4. A test fails when an upstream skill has no row, or when a row's phrase is no longer in its catalog file. Removing a
   carried rule therefore needs the ledger edited in the same change, which a reviewer sees.
5. Upstream updates do not fail CI: a drift report lists the sources whose content changed since their rows were
   written, so the mirror bot cannot turn `main` red.

## Consequences

- Catalog references grow; `SKILL.md` limits and the description budget still apply.
- "Carried" is checkable by anyone. Whether a carried rule changes behaviour is a separate question, answered only by
  evals.

## Rejected

- One ported skill per upstream skill: 75 descriptions exceed the listing budget (ADR 0006).
- A coverage statement in a document: it is what failed.
- Failing CI on upstream drift: it would block every change until someone re-audits.

## Outcome (2026-12-28)

3,208 rows: 1,474 already present, 1,545 added, 104 changed, 85 host only. Two new skills,
`formal-verification` and `session-diagnosis`. Every non-host row was read against its source once for meaning; that
pass found about 7% wrong anchors or missing rules; a second, independent pass over all of them found about 3% more
(50 rules added, 46 re-anchored), so expect some error to remain. The test proves that a phrase
exists, not that it still says the rule: a change to a carried line needs a reader.

Behaviour check (Claude Code, Sonnet, 3 runs per arm, three action requests: clean up worktrees, fix a flaky test,
delete a replaced function): no skill loaded in any of the 9 runs that had the catalog, and outcomes did not differ (8
of 9 with, 9 of 9 without). The catalog's rules reach a plain action request only when something loads them: an
instruction file that names `poteto-mode`, or a description that fires. Later the same day, in Linux containers:
statechart with real TLC and Lean 524 of 524, Deno matching Node, Graphviz rendering and the shell scripts run; the Pele
renderer, `watch-pr` against a live stack and macOS remain unrun.

Follow-up (2026-12-28). `pele` 1.9.0 rendered all 55 corpus charts to well-formed SVG with the catalog's theme (not
inspected by eye). The shell scripts now run on macOS and Linux in CI (`test/scripts.smoke.test.mjs`). In real sessions
(global instructions that require three standing skills, the installed server, 9 runs of three action requests) the
three loaded every time. Rewording the line to say "with your first call, before any command" and to name
`verifying-work` before saying done moved the three-before-first-command count from 1 to 7 of 9, and `verifying-work`
from 0 to 5 of 9. All 9 outcomes were correct in both rounds, so no outcome gain is shown.
