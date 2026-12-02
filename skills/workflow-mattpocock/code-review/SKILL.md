---
name: code-review
description: "Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating issue/spec asked for?). Runs both reviews in parallel sub-agents and reports them side by side. Use when the user wants to review a branch, a PR, work-in-progress changes, or asks to \"review since X\"."
---

Two-axis review of the diff between `HEAD` and a fixed point the user supplies:

- **Standards**: does the code conform to this repo's documented coding standards?
- **Spec**: does the code faithfully implement the originating issue / spec?

Both axes run as **parallel sub-agents with fresh context windows** (never inherit or fork the builder's context) so they don't pollute each other's context or share author bias, then this skill aggregates their findings. If parallel sub-agents are unavailable in the harness, run the two axes sequentially in isolated passes and still report them side by side.

The issue tracker should have been configured (`docs/agents/issue-tracker.md`, or `.scratch/` locally). If neither exists and a remote tracker is needed, tell the user to run `setup-matt-pocock-skills`.

## Process

### 1. Pin the fixed point

Whatever the user said is the fixed point (a commit SHA, branch name, tag, `main`, `HEAD~5`, etc.). If they didn't specify one, ask for it.

Capture the diff command once: `git diff <fixed-point>...HEAD` (three-dot, so the comparison is against the merge-base). Also note the list of commits via `git log <fixed-point>..HEAD --oneline`.

Ask for a review only when the branch is ready for one: CI green, conflicts resolved, branch up to date with its base. Otherwise say what blocks it instead of reviewing a moving target.

Work in this order: read the recent diff, run the project's own verifiers (tests, lint, types) and trust their output over eyeballing, then spend attention on the changed files rather than the whole repo.

Before going further, confirm the fixed point resolves (`git rev-parse <fixed-point>`) and the diff is non-empty. A bad ref or empty diff should fail here, not inside two parallel sub-agents.

### 2. Identify the spec source

Look for the originating spec, in this order:

1. Issue references in the commit messages (`#123`, `Closes #45`, GitLab `!67`, etc.), fetched via the workflow in the tracker doc.
2. A path the user passed as an argument.
3. A spec file under `docs/`, `specs/`, or `.scratch/` matching the branch name or feature.
4. If nothing is found, ask the user where the spec is. If they say there isn't one, the **Spec** sub-agent will skip and report "no spec available".

### 3. Identify the standards sources

Search the repo for every file that documents how code should be written (`AGENTS.md`, `CLAUDE.md`, `CODING_STANDARDS.md`, `CONTRIBUTING.md`, `docs/adr/`). When `CODING_STANDARDS.md` or `CONTRIBUTING.md` exists, it must be on the list.

On top of whatever the repo documents, the Standards axis always carries the **smell baseline** below: a fixed set of Fowler code smells (_Refactoring_, ch.3) that applies even when a repo documents nothing. Two rules bind it:

- **The repo overrides.** A documented repo standard always wins; where it endorses something the baseline would flag, suppress the smell.
- **Always a judgment call.** Each smell is a labeled heuristic ("possible Feature Envy"), never a hard violation. Like any standard here, skip anything tooling already enforces.

Each smell reads *what it is* → *how to fix*; match it against the diff:

- **Mysterious Name**: a function, variable, or type whose name doesn't reveal what it does or holds. → rename it; if no honest name comes, the design's murky.
- **Duplicated Code**: the same logic shape appears in more than one hunk or file in the change. → extract the shared shape only when sharing the same business reason to change (`solid-principles`).
- **Feature Envy**: a method that reaches into another object's data more than its own. → move the method onto the data it envies (`defensive-domain-modeling`).
- **Data Clumps**: the same few fields or params keep traveling together (a type wanting to be born). → bundle them into one type, pass that.
- **Primitive Obsession**: a primitive or string standing in for a domain concept that deserves its own type. → parse into a constrained type or Value Object (`defensive-domain-modeling`).
- **Repeated Switches**: the same `switch`/`if`-cascade on the same type recurs across the change. → replace with polymorphism, sum types, or one shared lookup map.
- **Shotgun Surgery**: one logical change forces scattered edits across many files in the diff. → gather what changes together into one module or vertical slice (`vertical-slice-architecture`).
- **Divergent Change**: one file or module is edited for several unrelated reasons. → split so each module changes for one actor/reason (`solid-principles`, `layered-refactor`).
- **Speculative Generality**: abstraction, `IFoo` interfaces, parameters, or hooks added for needs the spec doesn't have. → delete it; inline back until a real need shows (`yagni-evolutionary-architecture`, `solid-principles`).
- **Message Chains**: long `a.b().c().d()` navigation the caller shouldn't depend on. → hide the walk behind one method on the first object (Law of Demeter).
- **Middle Man**: a class or function that mostly just delegates onward. → cut it, call the real target direct (`codebase-design` deletion test).
- **Refused Bequest**: a subclass or implementer that ignores or overrides most of what it inherits. → drop the inheritance, use composition.

**Pack cross-checks when relevant to the diff:** If the diff modifies auth/tenant access, money/payments, DB queries/migrations, or external webhooks, also flag applicable checks from `security-audit`, `fundamentals-audit`, and `database-audit` (client trust, tenant isolation, IDOR, read-decide-write races, missing idempotency keys, unwrapped multi-writes, missing FK indexes or N+1).

### 4. Spawn both sub-agents in parallel

Issue both sub-agent calls together in a **fresh context window** (do not fork/inherit the current session), in the foreground, and aggregate the reports they return.

**Standards sub-agent prompt** should include:

- The full diff command and commit list.
- The list of standards-source files you found in step 3, **plus the smell baseline (and relevant pack cross-checks) from step 3** pasted in full (the fresh sub-agent has no other access to it).
- The brief: "Report, per file/hunk where relevant, (a) every place the diff violates a documented standard: cite the standard (file + the rule); and (b) any baseline smell or security/data guardrail risk you spot: name it and quote the hunk. Distinguish hard violations from judgment calls: documented-standard breaches can be hard, but baseline smells are always judgment calls, and a documented repo standard overrides the baseline. Skip anything tooling enforces. Under 400 words."

**Spec sub-agent prompt** should include:

- The diff command and commit list.
- The path or fetched contents of the spec.
- The brief: "Report: (a) requirements the spec asked for that are missing or partial; (b) behavior in the diff that wasn't asked for (scope creep); (c) requirements that look implemented but where the implementation looks wrong. Quote the spec line for each finding. Under 400 words."

If the spec is missing, skip the Spec sub-agent and note this in the final report.

### 5. Aggregate

Present the two reports under `## Standards` and `## Spec` headings, verbatim or lightly cleaned. Do **not** merge or rerank findings, because the two axes are deliberately separate (see _Why two axes_).

Give each finding a severity and tie it to an action: critical or high blocks, medium warns, low informs, a nit is a note. Drop findings you cannot back with a quoted hunk or a cited rule (confidence filter: a likely false positive costs the author more than it helps). The overall verdict follows the worst surviving finding **per axis**: approve (nothing critical or high, nothing medium), warn (medium only), block (any critical or high). Numeric limits (function length, file length, coverage target) are not verdicts on their own; apply them only when the repo documents them.

When a finding is a bug, check the other callers of the same code before accepting a local guard: the fix belongs in the shared function when every caller shares the cause, not in a guard repeated at each call site.

End with a one-line summary: total findings per axis, and the worst issue _within each axis_ (if any). Don't pick a single winner across axes: that's the reranking the separation exists to prevent.

### 6. Optional second opinion

For security-sensitive, wide or churning diffs, a reviewer on a different model can re-check against the same spec at roughly double the cost; findings stay advisory. See [references/second-opinion-review.md](references/second-opinion-review.md).

## Why two axes

A change can pass one axis and fail the other:

- Code that follows every standard but implements the wrong thing → **Standards pass, Spec fail.**
- Code that does exactly what the issue asked but breaks the project's conventions → **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking the other.

> Sources & MIT attribution: [references/sources.md](references/sources.md).

## Deep references

- [Second opinion: a reviewer on a different model](references/second-opinion-review.md) — read when a diff is security-sensitive, wide or churning and one more independent read is worth the cost.
- [Failure modes and workarounds](references/failure-modes.md) — read when a review is empty, runaway, endless or self-agreeing, or before running it unattended
- [Smell baseline: detection patterns and review mechanics](references/smell-baseline-detection-examples.md) — when spotting baseline smells in a diff or briefing the Standards sub-agent
