# Isolation: branch and worktree

Read when you are on the default branch, when writers will run in parallel, or when a worktree has to be created. Removing one is in [worktree-cleanup.md](worktree-cleanup.md).

## Reuse what exists first

Check before creating. If `git rev-parse --git-dir` and `git rev-parse --git-common-dir` resolve to different paths, you are already in a linked worktree (unless `git rev-parse --show-superproject-working-tree` prints a path, which means a submodule). Work there.

Report the isolation state: path and branch, or "detached HEAD, externally managed", which means a branch is needed at finish.

On the default branch, create a branch before the first edit without asking, keep the work there and leave unrelated changes out of it.

In a normal checkout, a new branch is usually enough. Offer a worktree when two writers must work at once. Without a preference the user already declared, ask before creating one; if they decline, work in place.

For a run the user will leave unattended, ask before they leave for a fresh worktree off a named base, and record that base.

## Creating a worktree

Record the starting commit (`git rev-parse HEAD`) before creating anything.

1. Use the host's own worktree action when it has one, so the host can track and remove it.
2. Otherwise `git worktree add <dir>/<branch> -b <branch>`. Take the directory from the user's instructions, then an existing project folder for worktrees, then `.worktrees/`. If both `.worktrees/` and `worktrees/` exist, use `.worktrees/`.
3. A directory inside the repository must pass `git check-ignore -q <dir>/`. If it does not, add it to the ignore file first, or the whole tree can end up committed. Commit that entry only where project rules allow it.
4. Some native tools create the worktree without moving the session: then run the base check, setup, tests and all the work in the returned path.
5. Confirm the new worktree's HEAD matches the commit you started from. Some tools start from the remote default branch and leave local commits (such as the plan) behind. If the new worktree is strictly behind that commit, bring it up with `git merge --ff-only <start>`. If the histories diverged, ask before resetting.
6. If the sandbox refuses creation, say so and work on a branch in place.

A plan that spans several repositories gets a matching worktree in each, with the same branch name.

Then install dependencies the way the project documents, run the baseline tests and report readiness: full worktree path, test count and failures, and what is about to be implemented. If the baseline is red, report it and ask whether to proceed.

## Leaving a worktree

Record the worktree path while you are still inside it, before changing to the main checkout to merge or remove it.

Ignored scratch folders (ledgers, notes, mockups) are never committed or force-added to save them. On the user's choice move them, delete them, or keep the worktree as it is.
