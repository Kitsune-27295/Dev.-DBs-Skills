---
name: engineering-principles
description: "Use before splitting up, restructuring or remodeling code, types or state, even a small piece. Covers data shape, boundaries, simplicity, concurrency, idempotency, TypeScript. Not for debugging."
---

# Engineering principles

One idea: get the data shape and ownership right and delete before adding, so the code that follows becomes obvious.

> **Kind:** procedure, model-invoked. **Role:** design lens for the author or reviewer of a structural change.

Apply the steps that touch your change; say which were skipped. Faults go to `principle-fix-root-causes`, undecided behavior to `designing-changes`. When behavior must stay identical while structure moves, read [references/refactoring.md](references/refactoring.md) first. For a port to another language, runtime or framework, or a new reader of a format another tool owns, read [references/port-parity.md](references/port-parity.md) before writing the new code.

## 1. Design as if the requirement had always existed

A requirement bolted onto a design it was not built for leaves two ways of thinking in one place. Read the affected files and ask what you would build from scratch knowing it. Carry the answer through types, docs, examples, rationale sections and every other reference to the old design, then deliver it in small increments.

Done when: the target shape is stated, with what differs from today.

## 2. Shape the data first

Read [references/typescript.md](references/typescript.md) whenever you read or edit a `.ts` or `.tsx` file.

Define the core types and structures before the logic, tracing every access path, so the common paths are direct. Keep one home for each fact and derive the rest. Settle before the logic what concurrent actors will share (step 6).

- Encode the domain in a structure instead of scattered conditionals: a state machine instead of related booleans, a tagged union or lookup table instead of branches repeated across files, a reducer instead of ad hoc mutation, an index or queue where access calls for one, a typed model instead of loose parameters. A new branch on an if chain, or a second flag that must stay in step with the first, is the sign.
- Keep plain code where the shape is clear, local and unlikely to grow; an abstraction that removes no branch or invalid state only adds indirection.
- Make illegal states unrepresentable: give distinct meanings distinct types (an order id is not a user id), handle every variant exhaustively, and derive types from the schema that owns the shape instead of writing a parallel one.

Read [references/domain-language-and-deepening.md](references/domain-language-and-deepening.md) when a domain term is fuzzy or contradicts the code, when writing a glossary, or when asked where the architecture should improve.

Done when: the types are written down and each invariant has one enforcer.

## 3. Put guards at the boundaries

Parse external data (arguments, configuration, environment, network, database rows) into domain types where it enters, and handle errors there. Inside, trust the types: a repeated check hides which layer owns the rule. Validate a branded value once, where it is created. Keep transport and framework types off the public surface. Business logic is pure functions under a thin shell that calls them.

Read [references/failure-handling.md](references/failure-handling.md) when code can fail on I/O, adds a retry, guards a limit or permission, spends money or sends something outside, times out, caches, kills a process, rewrites or regenerates files, truncates text, or defines the errors a caller sees.

Done when: each check sits where data crosses a boundary, or has a reason.

## 4. Subtract, then add the least

Remove dead code, redundant validators and stubs first, then build on the simpler base; verify no static, configuration or runtime reference remains before deleting. Make the smallest change that solves the problem, design for observed use, and add no layer or option for a future nobody asked for. A decision made in several places moves to one source that passes on the result as a plain flag or value, instead of threading the signals behind it through layers. Replacing an interface with callers follows `principle-migrate-callers-then-delete-legacy-apis`.

- Get to the minimum before investing in polish or quality work.
- Within the task's scope, leave each design you touch a little simpler and more capable behind the same or a smaller surface.
- Edit surgically. In a file derived from an upstream copy, re-read the source before changing it, so your edit does not drift from what it mirrors.
- An improvement to a shared primitive goes to every consumer, and each one is verified.

Read [references/reuse-and-seams.md](references/reuse-and-seams.md) when about to write new code, add a dependency, or add or keep a module or adapter.

Done when: every added part traces to the requirement, and removable parts are gone.

## 5. Lower the reader's load

Two costs: layers to trace and state to remember. Collapse wrappers with one caller and pass-throughs; keep an interface only where it has a real second use or marks a boundary. Prefer return values to mutation, locals to fields, fields to globals. State an invariant once, at the boundary. Give each file one clear responsibility behind a small, well-defined interface.

Apply this step when reviewing or shaping code that is hard to trace.

Done when: a new reader can quickly answer "where does this come from?" and "what can change it?".

## 6. Separate shared state before serializing it

Ask what happens if another actor writes at the same time. If the actors publish independent facts, give each its own file, key or branch and merge on read; two writers updating different fields of one file still share it. Only when one shared target is a real invariant, serialize structurally: one writer, sequential phases, a lock, a database constraint or compare-and-swap. An instruction to take turns is not concurrency control.

Done when: every shared write target has one owner or a named mechanism.

## 7. Make operations converge

Anything retried, restarted or interrupted must reach the same end state however often it runs and wherever it last stopped. Read the current state, compare with the goal and apply only the difference; do not trust what the previous run meant to do. Leftovers (locks, temporary files, half records, claimed jobs) must be recognizably stale, judged by evidence that holds wherever the previous run could have stopped. Write to a temporary path and rename into place. Bound retries and timeouts.

Done when: "runs twice" and "stops at each step" have an answer, ideally a test.

## 8. Build the lever and encode the lesson

For work beyond a couple of obvious edits, do one unit by hand, then write the codemod, generator or check that does or proves the rest, rerun it on that unit, and leave the file so a reviewer can rerun it: the step shows up in the diff as that artifact. Keep the tool small.

A deterministic tool beats many agents. If you do delegate, put the recipe, the verification contract and the fences in one file that the delegates read and cannot edit, and start each in a fresh context (`delegating-work`). A tool or codemod making the edits does not replace the check: run it after each unit, one unit at a time.

A correction you are writing for the second time belongs in a type, lint, constraint, test or script, not in more prose. When only judgment can apply it, make the instruction prominent and show the failure it prevents.

Done when: the repeatable part is a runnable artifact or the reason it is not is stated.

## Gotchas

- A type that admits an impossible combination forces a check at every use.
- DRY the structure and the decisions, not every similar line.
- A lock added first often preserves sharing that should not exist.
- "Skip if already done" based on a flag is not idempotent when the crash happened before the flag.
- A cleanup that does not lower reader load anywhere is not worth its diff.

## Quick Decision Checklist

- [ ] Data shape chosen before logic
- [ ] Guards at boundaries, pure core
- [ ] Removal done before addition
- [ ] Shared writes separated or structurally serialized
- [ ] Retries and crashes converge
- [ ] Repeated work or lesson turned into a tool or check

## Evidence

Read before changing the description: [references/trigger-evals.md](references/trigger-evals.md) and [references/sources.md](references/sources.md).
