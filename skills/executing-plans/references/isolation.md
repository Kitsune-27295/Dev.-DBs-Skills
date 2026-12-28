# Isolation: branch, worktree, cleanup

Read when you are on the default branch, when writers will run in parallel, or when a worktree has to be created or removed.

## Reuse what exists first

Check before creating. If `git rev-parse --git-dir` and `git rev-parse --git-common-dir` resolve to different paths, you are already in a linked worktree (unless `git rev-parse --show-superproject-working-tree` prints a path, which means a submodule). Work there.

In a normal checkout, a new branch is usually enough. Create a worktree when two writers must work at once or the user prefers it.

## Creating a worktree

1. Use the host's own worktree action when it has one, so the host can track and remove it.
2. Otherwise `git worktree add <dir>/<branch> -b <branch>`. Take the directory from the user's instructions, then an existing project folder for worktrees, then `.worktrees/`.
3. A directory inside the repository must pass `git check-ignore -q <dir>/`. If it does not, add it to the ignore file first, or the whole tree can end up committed.
4. Confirm the new worktree's HEAD matches the commit you started from. Some tools start from the remote default branch and leave local commits (such as the plan) behind. If the histories diverged, ask before resetting.
5. If the sandbox refuses creation, say so and work on a branch in place.

Then install dependencies the way the project documents and run the baseline tests.

## Removing worktrees

Removal is the one cleanup with no review to catch a mistake, so gate it.

- Remove only worktrees you or this workflow created. The host owns the others.
- Enumerate with `git worktree list`; hand-typed paths miss worktrees.
- Run `git -C <path> status --porcelain -uall` and look for ignored scratch folders (ledgers, notes). Files that were never committed exist nowhere else, so show the list and ask: commit, move, delete or keep. No answer means keep.
- Check that no other session or running process is using it. A "merged" or "stale" label is a hint, not permission.
- Remove with `git worktree remove <path>`, run from outside it, then `git worktree prune`. A refusal means files would be lost; do not add `--force` without the user's answer about those files.
