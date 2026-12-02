---
name: implement
description: "Implement a piece of work based on a spec or set of tickets using TDD at pre-agreed seams and two-axis code review. Use when executing tickets or specs in the engineering workflow."
---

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

- [Failure modes and workarounds](references/failure-modes.md) — read when a run ended oddly (ticket still open, wrong ticket, token bill, corrupted git state) or before `implement-spec` on a real tracker
- [Orchestrating a whole spec by task graph](references/orchestrating-a-spec-by-task-graph.md) — read only when asked to implement an entire spec and all its tickets with subagents (frontier, integration branch, per-subagent weights).
