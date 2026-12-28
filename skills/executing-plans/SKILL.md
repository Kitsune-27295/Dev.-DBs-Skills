---
name: executing-plans
description: "Use when implementing a written plan. Covers the progress ledger and resume, an isolated workspace, per-task implement and review with subagents, and rulings. Not for unplanned fixes."
---

# Executing Plans

One idea: **the plan is executed task by task, and every result and decision goes into a ledger that outlives your memory of the session.**

> **Kind:** procedure, model-invoked. **Role:** implementer or coordinator of the plan.

A change with no written plan is out of scope: `writing-plans` turns a design into one, and `principle-fix-root-causes` handles an unexplained failure.

## 1. Set up the workspace and the ledger

Read [references/isolation.md](references/isolation.md) before the first edit when you are on the default branch, when a second writer will work in parallel, or when a worktree has to be created or removed. Do not implement on the default branch unless the user said so; "implement it" asks for the work, not for where to put it.

Keep the ledger in a scratch folder that version control ignores, one folder per plan, holding the ledger, briefs, reports and review packages. Its first line names the plan: `# Ledger for <plan path>`.

If a ledger for this plan exists, resume from it: tasks marked complete stay done, a task whose last line is a fix round continues at the next round, and the history of the repository outranks your recollection. A ledger naming another plan belongs to that plan; leave it.

Run the project's tests once and record the baseline, so a later failure can be attributed. If the baseline is red, say so and ask whether to proceed.

Done when: the branch is named, the ledger exists or was resumed, and the baseline is recorded in it.

## 2. Read the plan and scan for conflicts

Read the plan once, plus the design or spec it names; the spec wins when the plan disagrees with itself. Note the constraints that bind every task.

Before Task 1, write to the ledger one row per pair of tasks that share a file or interface (what one produces, what the other consumes, what you found), and check that each task's tests, code and file list agree with each other. A scan with no rows written was not done.

Done when: every shared interface has a row or the ledger says there is none, and each conflict has a ruling.

## 3. Choose who implements

| Mode | Use it when | Cost |
|---|---|---|
| Inline (default) | the plan fits one session and one review at the end is enough | one context plus one final reviewer |
| Delegated per task | the user asks, the plan is long enough that late tasks would run on a degraded context, or each task needs its own review | a fresh context per task and per review |

Both use the same ledger, so the mode can change midway. For delegated mode read [references/delegated-tasks.md](references/delegated-tasks.md) before the first task; `delegating-work` covers briefs and statuses.

Done when: the mode and its reason are in the ledger.

## 4. Run one task at a time

1. Record the base as content you can diff against: the current commit, or, when the project's rules do not let you commit, a copy of the tree as it is now, untracked files included.
2. Re-read the task's own text, including tasks you remember; memory keeps the gist and loses exact values, signatures and test cases.
3. Work the steps in order under `test-driven-development`: failing test first where a cheap test path exists, else the named substitute check.
4. Compare each command's output with what the plan expects. When the code is wrong, use `principle-fix-root-causes`. When the plan is wrong, make a ruling (below).
5. Commit only where the project's rules allow it. Send long test output to a file and read its tail.

Do not stop between tasks to ask whether to continue; the user asked for the plan to be executed.

Done when: every test the task names has run with its output read, every expected result was compared, every deviation has a ruling, and the ledger has `Task <N>: complete (<commit range or files>, <command> -> <result>)`.

## 5. Make rulings instead of stalling

Settle a conflict, ambiguity or plan defect yourself, with the spec as authority, and write it before acting:

`Task <N>: Ruling: <decision>. Why: <reason>. If wrong: <cost>.`

Later tasks that touch the same interface read the ruling from the ledger. A silent deviation is a decision the user cannot find or undo.

Stop and ask instead when the next step is destructive or irreversible, security-sensitive, visible outside the workspace (push, merge, publish, deploy, message), changes an explicit requirement or the agreed scope, or when the plan is so broken that each path forward is a guess. After 2 failed fixes of one problem, test the premise they share; after 3, stop and escalate.

Done when: each deviation in the diff maps to a ruling line.

## 6. Final review and close

Finish any checks the plan lists after its last task. Then start a reviewer in a fresh context over the whole change, giving it the plan, the spec, a diff file and the ledger's rulings (`reviewing-changes`). If the host cannot start subagents, review it yourself as a separate pass and report that it was a self-review, which is weaker.

Grade each finding by what a user would experience if it shipped, not by whether the spec mentions the input. Fix the serious ones in one pass, each proven by a test or substitute check, then run the whole suite. A finding you leave is a ruling; minor ones are listed as deferred.

The final report carries every ruling and every deferred item from the ledger, because the user reviews your decisions there. Use `verifying-work` before claiming completion and `shipping-changes` to integrate. Keep the plan's scratch folder: it was never committed, so deleting it cannot be undone. `shipping-changes` removes it after the work has landed.

Done when: the suite is green on the final tree and the report lists all rulings and deferred items.

## Gotchas

- A task list shown by the host is a live view; it does not survive context compaction the way the ledger file does.
- Without the recorded base, a review of "the last commit" drops earlier commits of a multi-commit task.
- Cleaning ignored files deletes the ledger; recover completed tasks from history, but rulings are lost.
- A test that passes before the implementation exists is a finding about the test.
- Two implementers in one working tree overwrite each other; run tasks in sequence unless each has its own worktree.

## Quick Decision Checklist

- [ ] Not on the default branch, or the user allowed it
- [ ] Ledger created or resumed, baseline recorded
- [ ] Conflict scan written before Task 1
- [ ] Each task closed with a command and its result
- [ ] Deviations recorded as rulings
- [ ] Final review done in a fresh context, or reported as self-review
- [ ] Report lists rulings and deferred items

## Evidence

Read before changing the description: [references/trigger-evals.md](references/trigger-evals.md) and [references/sources.md](references/sources.md).
