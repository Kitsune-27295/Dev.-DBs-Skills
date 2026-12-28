# Cleaning up worktrees

Read when worktrees have to be removed or disk space reclaimed. No review catches a wrong deletion, so these gates are the review.

## Audit first (read-only)

1. Record disk usage before cleanup.
2. **Run** `bash <skill-dir>/scripts/worktree-audit.sh [-b <pr-base-ref>] [-f] [repo-path]`. It lists every worktree from git itself and shows size, age, merged, uncommitted work, remote, PR state, last session and a suggested bucket. The audit never deletes anything; deletion is a separate step the user gates.
3. Check "merged" against the branch the PRs actually target, which `-b` sets; the default is only the remote's default branch.
4. A squash-merged branch is not an ancestor of its base, so the PR state is the merge signal for it, not ancestry.

| Bucket | Meaning |
|---|---|
| `hold-wip` | tracked, uncommitted edits |
| `hold-scratch` | untracked files that exist nowhere else |
| `hold-open-pr` | its PR is open or draft |
| `verify-recent-session` | a session mentioned it in the last 4 days |
| `safe` | merged, or it has a PR that is closed or merged |
| `review` | none of the above |

## Check who is using it

The bucket is advice, not permission.

- Get the user's list of pinned and active sessions and cross-check every removal candidate; a pinned worktree beats `safe`.
- For a doubtful one, verify use from the session records before deleting, including trees that background subagents of an active session created. A subagent can read the transcripts and report back.
- `-` under LAST_SESSION without `SESSIONS_DIR` means not measured, not unused.

## Remove

- Remove only worktrees this work created, or ones the user named after seeing the list. Host-managed ones go through the host.
- Run `git -C <path> status --porcelain -uall` and look for ignored scratch folders, which status omits and removal deletes without warning. Uncommitted tracked edits and files never committed exist nowhere else: show them and ask whether to commit, move, delete or keep. No answer means keep. Tests and integration may go ahead while removal waits for that answer.
- Take each path from `git worktree list`, never typed by hand, and run both checks again right before removing it.
- Remove with `git worktree remove <path>`, run from outside it. A refusal means files would be lost: no `--force` and no manual delete without the user's answer about those files.
- Then `git worktree prune`, confirm the space reclaimed and list the worktrees again. Report what was removed and why each other one was kept.

## Other disk reclaimers

When the goal is disk space, also inventory simulators, build output, editor state and package caches. Delete only what the user approved, item by item.
