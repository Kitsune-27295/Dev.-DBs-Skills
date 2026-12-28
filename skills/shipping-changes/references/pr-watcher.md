# The pull request watcher

Read when waiting on checks, threads or a merge queue on GitHub. Read PR status through this deterministic script
rather than ad hoc polling. It only reads: it never merges, pushes or comments.

Run (Node 22.18 or newer, authenticated `gh`):

```bash
node <skill-dir>/scripts/watch-pr/watch-pr.mjs --pr <n> --status-only --pretty
```

## Modes and options

- Watcher modes: single PR (default), `--stack` (the connected open stack), `--queued-stack` (a frozen list until all
  are merged). `--status-only` prints one table and exits; use it for a check-only request.
- Defaults: `--interval 60`, `--sweep-interval 300`, `--timeout 0` (off), `--max-query-errors 5` consecutive.
  `--allow-draft` stops treating a draft as a gate.
- `--stack-prs` requires queued mode, lists the queue bottom-to-top, non-empty, without duplicates. Pass the same list
  on every restart.
- `--owner`, `--repo` and `--pr` come first; otherwise the `origin` remote (canonical GitHub URL only), otherwise the
  current PR.

## Output and exit codes

- Output is JSON, or NDJSON while polling; `--pretty` renders the same verdict as text.
- Each event carries schema version, sequence, time, mode, kind and a terminal flag.
- A waiting event is emitted only when the wait reason changes.
- Usage errors exit 64 on stderr without touching the forge.

| Exit | Meaning |
|---|---|
| 0 | ready, stack complete, or status printed |
| 2 | merge conflicts |
| 3 | unresolved review threads |
| 4 | failing checks |
| 5 | timeout |
| 6 | merge gate (closed without merge, draft, changes requested) |
| 7 | status query failed |

## How it judges

- Merged or closed requests are decided without reading threads or checks.
- `ready` needs positive proof of each: mergeable, no unresolved thread, clean CI and an open gate.
- A `BLOCKED` merge state with a failed head-commit rollup is a CI refusal even when every listed check passes.
- Status shows whether an earlier commit of the request had passing CI.
- A check named `Code Review Gate` (a review-approval gate) is neither pending nor failed, so it never waits on a
  human. A project whose gate has another name sees it as an ordinary check.
- Unknown check conclusions count as failed, and unknown enum values are errors carrying the raw value, never success.
  An empty review decision means no decision.
- It counts distinct Bugbot review passes, marks Bugbot threads, and reports whether review automation is still running.
  Other review bots are not recognised.
- A draft with pending checks is waited on; once checks settle it is reported as a gate.

## Stacks and queues

- Discovery follows base and head refs bottom-to-top; a fork head with a matching name is never a parent, and cycles
  end.
- A stack is scanned for conflicts across all requests first, then threads, CI and gates; a pending wait is attributed
  to the request whose checks are pending.
- Queued mode captures the queue, sweeps the whole stack periodically and polls the frontier (lowest unmerged)
  between sweeps, resumes a failed sweep at the failing request, advances without sleeping, and completes when all are
  merged. With a blocker-free frontier it waits on the merge queue and ignores pending checks higher up.
