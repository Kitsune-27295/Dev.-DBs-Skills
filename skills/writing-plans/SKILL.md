---
name: writing-plans
description: "Use before turning an agreed design into a task list, checklist or steps, even a short one. Covers task slices, files and interfaces per task, a check each, dependency order. Not for choosing the approach."
---

# Writing plans

One idea: a plan records the decisions an implementer cannot make alone, cut into units that each prove themselves.

> **Kind:** procedure, model-invoked. **Role:** planner; writes the plan and does not implement it.

Say at the start that you are using this skill to write the implementation plan. Write for an implementer who knows the language but has seen neither this codebase nor the design.

## 1. Check that a plan is due

If the approach is still open, go to `designing-changes`. One or two files with an obvious approach need no plan: say so and implement them with `test-driven-development`. A design covering independent subsystems becomes one plan each, and each plan must leave working, testable software.

Read [references/decision-maps.md](references/decision-maps.md) when the effort exceeds one session and the route is not yet visible enough to design.

Done when: the design it implements is named, or you have said why no plan is needed.

## 2. Map what changes

Read the affected code. List every file to create or modify with its single responsibility, keeping files that change together close. Prefer small focused files that fit in context over large ones that do too much, and split by responsibility, not by technical layer. Follow the codebase's patterns; include a split only when a file you must touch has grown unwieldy. Plan no feature or option the design does not ask for, and give each decision one home. List existing callers of anything whose contract changes; replacing an interface follows `principle-migrate-callers-then-delete-legacy-apis`.

Done when: each file has a path and a responsibility.

## 3. Settle open questions

A question left in the plan is a decision handed to someone with less context. Settle it by reading, by a throwaway prototype, or by asking the user when it is a product or preference call that no run can answer.

Done when: nothing in the plan depends on an unmade decision.

## 4. Slice into tasks

A task is the smallest unit with its own test cycle that a reviewer could reject while accepting its neighbor. Fold setup, configuration and documentation into the task whose result needs them. Each task ends in a state you can check: known good, one change, run the check, and advance only when it is green.

Done when: each task has one deliverable and one check that can fail.

## 5. Order by dependency

Order so the sequence proves itself: dead-code removal before the reshape; shared scaffolding (types, test harness, CI) before the features that use it; baseline measured before the change it judges; failing test before the fix. State which tasks are independent and which wait on which. Parallel tasks may not write the same file. A blocking first step (a gate, shared setup) runs before any parallel fan-out. A migration goes one component at a time; parallel ones get one owner and one worktree each, after the shared primitives have migrated.

Done when: the dependency order is written and no two parallel tasks share a file.

## 6. Write the plan

Read [references/plan-template.md](references/plan-template.md) when writing the file; it has the file name, the header, the task block and the extra fields for a plan delivered as several pull requests. Head each task with the word `Task` and an id containing a digit, in any plan language, so the task can be extracted.

A step is one action with a result you can check.
Each step must allow exactly one reasonable result, and carry no more than that:

- **Test step:** test name and assertions as code, with the design's exact values.
- **Code step:** file and exact signature. Write a body only for an algorithm the signature and tests do not determine, or for copy the design fixes. State the values the design pins for that code.
- **Check step:** command and the output that means it passed.
- **Cross-task use:** name it in an interfaces block (what the task consumes and produces), since its implementer may see only that task. Do not repeat the other task's code there.

Test-first applies where a cheap test path exists; otherwise name the substitute check (`test-driven-development`). Write a commit step only where the project's rules allow committing; push and publish are never plan steps without authorization.

Done when: the plan file exists with header and tasks, linked to the design.

## 7. Review it against the design

Run this yourself, with the design open:

1. **Coverage:** every requirement maps to a task.
2. **Empty lines:** "handle edge cases", "add validation", "write tests for the above" or an undefined name decide nothing; replace them. Cut any body the signature and tests already determine.
3. **Consistency:** names, types and signatures match across tasks.
4. **Unlisted inputs:** name up to five inputs or failures the design implies but no test exercises, most likely first, with the behavior a user would expect; add each test to the task that owns the code. The design's silence on an input is not permission to break on it. If you find none, write that you checked, so an empty section does not look skipped.
5. **Proportion:** a plan several times the design's length has written the program; reduce bodies to signatures and assertions. A plan longer than the code it describes has written that code.

Done when: each check passed or its gap was fixed in the file.

## 8. Hand off

Give the plan path, the task order, which pull requests wait on human review, and what stays unproven. Ask the user to review the plan and wait for that review before implementing, even when they already chose how to run it; only an explicit instruction to implement without a plan review skips the wait.

Keep a run method the user already gave and do not ask again. Otherwise recommend one with the reason and let them choose: inline (the default, cheaper) or a subagent per task in a fresh context with review between tasks (when tasks are many, independent or costly to get wrong). Then use `executing-plans`.

Done when: the user has the path and reviewed the plan, or their instruction to skip the review is cited.

## Gotchas

- Tasks split by technical layer give nothing testable until the last one; slice by behavior.
- A plan that pastes full implementations goes stale at the first change and hides the decisions.
- Green tests alone do not prove a user-facing change; plan a check on the running surface.
- A performance target without a measured baseline and a failing threshold cannot be judged.

## Quick Decision Checklist

- [ ] A design exists and the approach is settled
- [ ] Every task has files, interfaces and a check that can fail
- [ ] Dependency order stated; parallel tasks write different files
- [ ] No placeholder lines
- [ ] Design coverage and unlisted inputs reviewed
- [ ] Plan reviewed by the user, or their instruction to skip the review cited

## Evidence

Read before changing the description: [references/trigger-evals.md](references/trigger-evals.md) and [references/sources.md](references/sources.md).
