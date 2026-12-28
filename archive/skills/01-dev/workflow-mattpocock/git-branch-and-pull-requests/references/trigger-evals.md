# Trigger evals for `git-branch-and-pull-requests`

## Should trigger
1. "Write a Conventional Commit message for my staged changes and prepare the PR body from the repo template."
2. "Tests are passing on my feature branch — walk me through merging or cleaning up the worktree safely."
3. "We merged PR #12 in a 3-PR stack; rebase PR #13 onto main cleanly using gh and git."
4. "Check for any untracked files before removing this temporary git worktree."

## Should NOT trigger (near-miss)
1. "Review this PR diff for security bugs and logic edge cases." -> `interrogate`
2. "Harden our GitHub Actions workflow YAML against script injection." -> `github-actions-security-and-ci`
3. "Analyze blast radius before migrating callers of this internal API." -> `blast-radius`
4. "Write release notes for the App Store and Google Play under 500 chars." -> `product-launch-and-store-notes`
