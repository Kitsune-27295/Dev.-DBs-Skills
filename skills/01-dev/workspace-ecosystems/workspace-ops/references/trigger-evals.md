# Trigger evals for `workspace-ops`

## Should trigger
1. "Check workspace manifest parity, uv.lock sync, and safe branch/worktree ops in Novo."
2. "Audit cross-package imports and workspace tooling configuration in capability-ecosystem."

## Should NOT trigger (near-miss)
1. "Write a Conventional Commit message and rebase a stacked PR in any repo." -> `git-branch-and-pull-requests`
2. "Run only the verify-cap feature verification suite." -> `verify-cap`
