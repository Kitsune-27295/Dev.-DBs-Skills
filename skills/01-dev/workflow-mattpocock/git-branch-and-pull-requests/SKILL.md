---
name: git-branch-and-pull-requests
description: "Deliver clean Git commits, pull request metadata, stacked PRs, and finished branches safely: write Conventional Commits from staged diffs, fill repository PR templates without overriding required headings or pushing unasked, rebase stacked branches with --force-with-lease, run the full test suite before offering merge/PR/keep choices, and never delete uncommitted files or worktrees when wrapping up. Not for diff or vulnerability inspection (`interrogate`), GitHub Actions YAML hardening (`github-actions-security-and-ci`), or editing release notes prose (`technical-writing`). Use when writing a commit message, preparing pull request title/body files, rebasing stacked branches, or finishing and integrating a completed development branch."
---

# Git, PR, and Branch Delivery

One idea: **verify the real branch tests first, preserve every uncommitted file, match repo commit/PR conventions cleanly, and require explicit authorization before pushing, merging, or deleting work.**

> **Scope boundaries:** code review: `interrogate`. Workflow security: `github-actions-security-and-ci`. Impact audit before risky changes: `blast-radius`.

## 1. Author Conventional Commits from real diffs

Inspect `git diff --cached` (or `git diff`) and match the repo's recent commit log style (`git log -n 10 --oneline`):
- Format: `<type>(<optional-scope>): <imperative subject>` (`feat`, `fix`, `docs`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`).
- Subject line `<= 72` chars, lowercase type, imperative mood ("add", not "added"), no trailing period.
- Body (only when the *why* is non-obvious): explain motivation and constraints, never copy raw file lists.
- Never include secrets, untracked scratch files, or fabricated test claims (`principle-prove-it-works`).

## 2. Draft PR titles and bodies from the repo template

1. Inspect `git diff <base>...HEAD` and `.github/pull_request_template.md` (if present).
2. Keep every template heading intact; do not replace template sections with ad-hoc headings.
3. State real motivation, risk, out-of-scope items, linked issues (`Fixes #<n>`), and exact **verified checks** (mark OS/environments not tested as untested — never mark CI green before running).
4. Prefer the `gh` CLI (`gh pr create`, `gh pr view`, `gh pr checks`) for PR operations, and **do not push or create a remote PR unless the user explicitly authorized it**.

## 3. Stacked PR hygiene (`gh` + rebase)

When PRs form a chain (`main <- branch-1 <- branch-2`):
1. Merge the bottom PR cleanly (squash/merge via `gh pr merge` once authorized).
2. Advance the next branch onto updated `origin/main` while dropping merged parent commits:
   ```bash
   git fetch origin
   git rebase --onto origin/main <merged-parent-branch> <next-branch>
   ```
3. Push the rebased branch only with `--force-with-lease` (never bare `--force`), update its PR base to `main` (`gh pr edit <n> --base main`), and stop on conflicts for manual resolution.

## 4. Finish a development branch safely

1. **Test gate first:** run the full project test suite on the branch; stop if anything fails.
2. **Never delete uncommitted work:** run `git status --porcelain -uall` before any merge or worktree cleanup. Files never committed exist nowhere else in git history — never run `rm`, `git clean`, `git stash`, or `git worktree remove --force` on them without the user's explicit instruction on that file list.
3. **Present explicit integration options** rather than guessing:
   - Merge locally into `<base-branch>` (checkout base -> pull -> merge -> re-run tests on merged result before deleting branch).
   - Push and open PR (keep worktree for review follow-ups).
   - Keep branch/worktree as-is.
   - Discard work **only** when the user explicitly requests discard and confirms the exact branch/commit summary.

## Quick Decision Checklist

- [ ] Full test suite verified green on the branch before finishing?
- [ ] Uncommitted/untracked files checked and preserved (`git status --porcelain -uall`)?
- [ ] Commit/PR text follows repo template and states only actually-run checks?
- [ ] User explicitly approved before any `push`, PR creation, local merge, or branch/worktree deletion?

## Deep references

- [references/pr-review-loop.md](references/pr-review-loop.md): read when running or resuming an end-to-end PR review-and-thread-resolution loop (`ponytail-task-to-pr`).
- [references/sources.md](references/sources.md): synthesis provenance from external Git/PR workflow skills. Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
