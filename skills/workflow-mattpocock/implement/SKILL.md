---
name: implement
description: "Implement work from a spec or set of tickets using TDD at pre-agreed seams, layered checks, and two-axis code review; or orchestrate an entire spec's blocking task graph onto one integration branch with fresh worktree implementer and merger subagents (/implement-spec). Use when executing single tickets, implementing slices, or running end-to-end spec implementation in the engineering workflow."
---

## Modes and use cases

| Mode / trigger | Go to / read when |
|---|---|
| Single ticket or slice implementation (TDD + code review) | Body below |
| Full-spec task-graph orchestration (`/implement-spec`, user-invoked) | [references/mode-implement-spec.md](references/mode-implement-spec.md) (read when user explicitly asks to implement an entire spec and all its blocking tickets on one integration branch via fresh worktree subagents) |
| Troubleshooting odd runs or tracker issues | [references/failure-modes.md](references/failure-modes.md) (read when a run ended oddly or before `implement` on a real tracker) |

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it from the issue tracker (or `.scratch/<feature>/issues/`) and state its title before starting. If the reference is ambiguous, ask.

Call the Skill tool with `tdd` where possible, at pre-agreed seams (or read `tdd/SKILL.md` directly if your harness has no Skill tool).

While building each slice:
- Enforce types, immutability, and explicit error pipelines at boundaries (`defensive-domain-modeling`) and avoid premature abstraction (`solid-principles`).
- When a slice touches money, auth/permissions, shared stock/quotas, webhooks, or multi-table writes, apply the guardrails in `never-trust-the-client`, `write-integrity-fix`.

After each task run a layered check, cheapest first: lint, types, the tests for that slice, then the build; on any failure stop and fix before starting the next task. Run the full test suite once at the end.

Size decides process depth (trivial, small, large): `skill-orchestrator`. A reported defect needs a failing regression test before the fix: `diagnosing-bugs`.

Once done, call the Skill tool with `code-review` (ideally in a fresh context window or clean parallel reviewer subagents) to review the work before finalizing.

Commit to the current branch only after the user has confirmed the result (or has already authorised commits for this run); show the diff summary and the check results, then ask.

> Sources & MIT attribution: [references/sources.md](references/sources.md).

## Deep references

- [Implement-spec mode (task-graph execution)](references/mode-implement-spec.md) — read when executing an entire spec across its blocking ticket frontier on one integration branch using isolated worktree subagents, merger subagents, and final `code-review`.
- [Orchestrating a whole spec by task graph](references/orchestrating-a-spec-by-task-graph.md) — read when tuning frontier scheduling, per-subagent model weights, or integration-branch failure recovery.
- [Failure modes and workarounds](references/failure-modes.md) — read when a run ended oddly (ticket still open, wrong ticket, token bill, corrupted git state) or before running `implement` on a real tracker.
