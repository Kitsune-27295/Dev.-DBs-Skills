# Chain safety checklist

Tick before each step of a commit, push, PR and merge chain. Run each step alone and read its output. Method for every item: [git chain safety](../../references/craft/git-chain-safety-pitfalls.md). Read-only helper: `python -I scripts/craft_git_chain_check.py REPO`.

Before commit
- [ ] `git branch --show-current` names my branch, not the default branch
- [ ] `git status` read in full; new files are meant, nothing scratch or agent-tool related
- [ ] a manifest change is staged with its lockfile
- [ ] scripted edits: `git diff` read; line endings unchanged (`git ls-files --eol -m`)
- [ ] hooks and formatters ran with the project's toolchain, formatting last

Before push
- [ ] push by name: `git push origin <branch>`; never force-push anything but my own PR branch, and ask first
- [ ] the PR is still open (a check that fails the chain, not one that prints a state)

Before merge
- [ ] the commit that a green run tested is the commit being merged (match the head sha)
- [ ] check conclusions read, not mergeability; skipped jobs are not passes
- [ ] if another PR merged first: tested the merge result, not each branch alone
- [ ] squash message written to a file with real line breaks; PR number taken from the create output
- [ ] tables merged row by row; duplicate first-column names searched

After merge
- [ ] full checks on the default branch once more
- [ ] generated and status docs updated in the same change
- [ ] stale worktrees, build folders and stashes cleaned up (`git stash list`, disk space)
