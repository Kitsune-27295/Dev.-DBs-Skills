# Delegated mode: implement, review, fix

Read when a subagent implements each task. The controller coordinates and keeps the ledger; it does not fix findings itself, since that fills its context and skips review.

## Per task

1. Record the base.
2. Write the brief to a file: the plan's binding constraints, the task's full text, interfaces and rulings from earlier tasks, the report-file path, the report contract, and the authority and standing rules `delegating-work` puts in every brief. Exact values live in the brief only. Do not hand over the whole plan or the session history.
3. Start an implementer in a fresh context with that brief. It does not start subagents or reviewers of its own.
4. It writes the detail to the report file and returns a status (`DONE`, `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT`, `BLOCKED`), the commits or changed files, a one-line test summary and concerns. `delegating-work` says how to handle each.
5. Write a review package to a file: commit list, change summary and full diff of this task only, against the base recorded before it started, so earlier tasks' edits are not reported as extra work. Include new untracked files.
6. Start a task reviewer in a fresh context with the brief, the report, the package and the binding constraints copied verbatim. It returns two verdicts: matches the request (nothing missing, nothing extra) and is well built (tests assert behavior, errors handled, clear structure), with file and line per finding. The report is a claim to check, not evidence.

Do not tell the reviewer what to ignore or how severe something is; if you expect a false positive, let it be raised and rule on it. Items the reviewer could not verify from the diff are yours to check before closing the task.

Run implementers one at a time in a shared tree. Several small edits of the same kind can go in one brief and one review, checked file by file.

## Fix loop

Enter it for a spec gap, a serious finding, or a confirmed unverifiable item. Minor findings go to the ledger as deferred and stay out of the loop. A finding that contradicts what the plan requires needs a ruling before anyone fixes it.

- Each round starts a new implementer in a fresh context with the brief, the report file (which records what was tried) and the open findings verbatim.
- The fixer re-runs the covering tests and appends command and output to the report file.
- A re-reviewer in a fresh context marks each finding addressed or not and checks only the fix diff for new breakage. Other observations are deferred.
- Append `Task <N>: fix round <R> (<x> addressed, <y> open)` to the ledger.
- The same finding failing twice means testing the premise behind both attempts; failing three times means stopping and escalating it. The loop has at most 5 rounds in total.

At the cap, rule on each open finding: the reviewer is wrong (record why), it is real but nothing builds on it (defer it), or later tasks depend on it (escalate, or make the smallest change that unblocks them and record it).

## Waiting

Use the host's completion signal instead of tight polling. While a worker runs, do ledger and packaging work. Chase any worker that finished without reporting.
