# Delegated mode: implement and review each task

Read when a subagent implements each task. The controller coordinates and keeps the ledger; it does not fix findings itself, since that fills its context and skips review. Between tool calls it says at most one short line: the ledger and the tool results carry the record.

Use it only when tasks are mostly independent. Tightly coupled tasks stay in one context. Never simulate or claim a dispatch that did not happen: with no subagent tool, run the plan inline.

## Per task

1. Record the base (**run** `scripts/task-start <plan> <N>`, which also writes the brief).
2. Complete the dispatch: the brief path as "read this first, it is your requirements", interfaces and rulings from earlier tasks, pointers to parked findings in the area, your resolution of any ambiguity, the report-file path, the report contract, and the authority and standing rules `delegating-work` puts in every brief. Exact values live in the brief only. Do not hand over the whole plan or the session history. Scripts write the brief and the diff to files: hand over those paths instead of pasting, since pasted text stays in your context for the rest of the session.
3. Name the report after its brief (`task-N-brief.md` gives `task-N-report.md`), so it survives a resume and can be found.
4. Start an implementer in a fresh context with that dispatch, on a model you name. Record its agent identity. It does not start subagents or reviewers of its own; one that did is a defect to report, and that approval counts for nothing.
5. It writes the detail to the report file and returns a status (`DONE`, `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT`, `BLOCKED`). `delegating-work` says how to handle each.
6. **Run** `scripts/review-package <plan> <base> HEAD` (`WORKTREE` in place of `HEAD` when nothing was committed). The package is one file holding the commit list, change summary and full diff. Pass the reviewer the printed path; the diff stays out of your context.
7. Start a task reviewer in a fresh context with the brief, the report, the package and the binding constraints. Reject a review that lacks either verdict: spec compliance and task quality.

Read [worker-contract.md](worker-contract.md) before writing any of these dispatches: it has what the implementer, the reviewer and the re-reviewer must be told and must return.

Do not tell the reviewer what to ignore or how severe something is; if you expect a false positive, let it be raised and rule on it. Items the reviewer could not verify from the diff are yours to check before closing the task.

## Order and batching

Run implementers one at a time in a shared tree. Several small edits of the same kind can go in one brief and one review, checked file by file. Work that needs its own judgment, tests or review surface keeps one dispatch per task.

## Closing a task

Append `Task <N>: complete (<range>, review clean)`, or `(<range>, <K> parked)` when findings were parked at the round cap. Findings that open the fix loop: read [fix-loop.md](fix-loop.md) before every round, even if you read it earlier; memory of it does not survive compaction.

Close a task and start the next only when no serious finding is open, or each open one is parked with a ruling.

## Waiting

Use the host's completion signal instead of tight polling. While a worker runs, do ledger and packaging work. Chase any worker that finished without reporting.
