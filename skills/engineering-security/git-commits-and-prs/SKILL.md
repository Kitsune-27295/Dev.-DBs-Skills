---
name: git-commits-and-prs
description: "Turn a working-tree diff into atomic, reviewable commits, keep shared history safe, and write the pull request that carries them: when to split, Conventional Commits 1.0.0 types, scopes and breaking-change footers with SemVer effect, message craft, git add -p staging, rewriting only unpushed history, --force-with-lease, stacked PRs, pre-push checks, secrets in a commit; then PR title, motivation, interface versus behavior changes, testing evidence, risk and rollback, reviewer guide, templates, a diagram or diff-sketch summary, an AI-involvement line only if required. Drafts text only. Not for judging a diff (use code-review) or answering review comments (use receiving-code-review). Use when about to commit, split or squash a diff, word a commit message, clean up a branch, decide whether history may be rewritten, recover from a committed secret, open a pull request, write a PR body or pull request description, repair a PR body, fill a PR template, or a PR is too large to describe."
---

# Git Commits and Pull Requests

One idea: a commit is the unit of **review, revert, bisect and blame**; a PR description is a **permanent public record** of what changes and why. Each commit is one logical change that builds and passes tests; history is polished only while private. Sources and claims: [references/sources.md](references/sources.md).

Boundaries: judging a diff is `code-review`; acting on reviewer comments is `receiving-code-review`; proof the work is done is `verification-loop`; consent card for destructive operations is `ops-safety`; red/green/refactor cadence is `tdd`; running a ticket end to end is `implement`; breaking multi-step migrations are `twelve-factor-cloud-native` (each step its own commit); architecture decisions are `arc42-api-contracts-architecture`; deep secret and exposure audits are `security-audit` and `database-audit`; trust boundaries are `never-trust-the-client`.

## Which block do I need

| Task or symptom | Block or reference |
|---|---|
| Diff mixes refactor, fix and feature | Commit block 1, [atomic-and-small-changes.md](references/atomic-and-small-changes.md) |
| Word a commit, pick a type, mark a break | Commit blocks 2-3, [message-craft.md](references/message-craft.md), [conventional-commits-and-semver.md](references/conventional-commits-and-semver.md) |
| Stage hunks, amend, rebase, fixup | Commit blocks 4-5, [staging-and-history-rewriting.md](references/staging-and-history-rewriting.md) |
| Push rewritten history | Commit block 6, [force-push-safety.md](references/force-push-safety.md) |
| Choose a branching strategy, rebase or merge a branch | Block 14 |
| Secret was committed | Commit block 8, [secrets-hygiene.md](references/secrets-hygiene.md) |
| Dependent PRs, second checkout, pre-push checks | [stacked-prs-landing.md](references/stacked-prs-landing.md), [worktrees-for-isolation.md](references/worktrees-for-isolation.md), [proportional-pre-push-checks.md](references/proportional-pre-push-checks.md) |
| Write or fix a PR body | PR blocks 10-13, [description-anatomy-and-title.md](references/description-anatomy-and-title.md); picture-first short body: [pr-body-visual-summary-template.md](references/pr-body-visual-summary-template.md) |
| PR too big to describe | PR block 12, [size-splitting-and-ai-disclosure.md](references/size-splitting-and-ai-disclosure.md) |

## Commit mode

### 0. Guard rails (read first)

- **Do not commit, push, amend, rebase or force-push unless the user asked.** Proposing a message or split is fine; history-changing commands need an explicit request.
- Rewrite only commits not yet pushed (`git status -sb`, `git log @{u}..`). Never rewrite a shared branch (main, release, anything others fetched) without approval naming that branch.
- Never `--no-verify`, bare `--force` or `git add -A` on autopilot: stage by path or hunk, then read `git diff --cached`.
- A committed secret is an incident: revoke first, then clean.

### 1. Split or keep together

| Signal | Decision |
|---|---|
| Subject needs "and" or two verbs | Split |
| Refactor, rename or format plus behavior change | Refactor commit first, behavior second |
| Bug fix plus unrelated cleanup | Separate (fix stays small, cherry-pickable) |
| New API plus its first caller; logic plus its tests | Keep together |
| Generated files, lockfile churn | With the change that caused them, or separate `chore` when mechanical |
| Mechanical bulk change | Own commit, name the command used |
| A revert would undo half | Split along that line |

Atomic test: each commit builds, passes its tests, reverts alone. Size: about 100 lines comfortable, about 1000 too big; unsure, go smaller.

### 2. Message format

```
<type>[(scope)][!]: <imperative subject, <=50 chars, no period>

<body, wrapped ~72: why, and old versus new behavior>

<footers: Refs: #123 / BREAKING CHANGE: ... / Co-authored-by: ...>
```

Subject completes "If applied, this commit will ___" (hard stop 72). Blank line, then a body that says why and why this approach, not how. Never leave a chat or mailing-list thread as the only explanation. Trailers go in the footer, one per line. Subject-only is fine for trivial changes.

### 3. Type, scope, SemVer

| Type | Meaning | SemVer |
|---|---|---|
| `feat` | new capability | MINOR |
| `fix` | bug correction | PATCH |
| `feat!`, `fix!` or `BREAKING CHANGE:` footer | incompatible public change | MAJOR |
| `docs` `style` `refactor` `perf` `test` `build` `ci` `chore` `revert` | allowed, not defined by the spec (convention) | none unless breaking |

Scope is one noun in parentheses; keep the list short and agreed per repo. `BREAKING CHANGE` is uppercase; `!` may replace the footer but the description must state the break. In `0.y.z` anything may change, yet Conventional Commits advises treating it as released. If the repo does not use Conventional Commits, follow its style.

### 4. Staging

`git status` and `git diff`; stage the first logical change with `git add -p` (`y`/`n`, `s` split, `e` edit); `git diff --cached` and `git diff --check`; run relevant tests; commit; repeat. Unstage with `git restore --staged -p`; `git restore -p` and `checkout -p` discard work irreversibly.

### 5. When history may be rewritten

| Situation | Allowed | Tool |
|---|---|---|
| Last unpushed commit: message or forgotten file | Yes, if asked | `git commit --amend [--no-edit]` |
| Several unpushed commits: reorder, squash, reword, split, drop | Yes | `git rebase -i <base>` |
| Late fix belongs to an earlier unpushed commit | Yes | `git commit --fixup <sha>`, then `git rebase -i --autosquash` |
| Personal topic branch pushed, nobody else uses it | Yes, with lease | `git push --force-with-lease` |
| Shared branch | No without approval; prefer revert | `git revert <sha>` |
| Released or tagged history | No | revert, new fix |

Before a rewrite note the tip (`git rev-parse HEAD`); recover with `git rebase --abort` or `git reflog`.

### 6. Pushing rewritten history

Never bare `--force`: use `--force-with-lease --force-if-includes` on one branch (background fetches can defeat a bare lease).

### 7. Pre-commit checklist

- [ ] `git diff --cached` read line by line; one logical change
- [ ] No secrets, tokens, `.env`, keys, dumps (run the scanner or hook if present)
- [ ] No build output, editor files, unrelated lockfile churn, debug prints, commented-out code
- [ ] `git diff --check` clean; tests cover the unit
- [ ] Message: type and scope right, imperative subject, why in the body, break footed
- [ ] Not committing or pushing unless asked

### 8. Secrets in history

Order: **revoke, rotate, delete, then optionally purge**. Purging does not un-leak a secret. Prevent with pre-commit scanning and `.gitignore`.

### 9. Sending a series

Send a clean ordered series on one topic branch, rebased, with a cover note; details in the history guide.

## PR mode (drafts text only)

Never run `gh pr create`, push or post unless the user asks for that exact action.

### 10. Title

`<type>[(scope)][!]: <imperative summary>` unless the project template says otherwise. Types, scopes, `!` and `BREAKING CHANGE` are owned by the commit block above (sections 2-3); the specification defines only `feat` and `fix`. Specific enough to stand alone in a history list (`fix(export): handle empty row list`, not `fix bug`). Squash-merge usually turns the title into the commit subject, so write it as that.

### 11. Sections (keep the project template's headings if one exists)

| Section | Must say |
|---|---|
| Motivation | Problem or goal, why now, why this approach; linked issues |
| Changes | Grouped by idea, not file; **Interface changes** and **Behavior changes** listed separately ("None" is valid) |
| Testing | Commands, results, scenarios, what was not run |
| Risk and rollback | One-way or two-way door, blast radius, exact rollback, ordering, known weaknesses |
| Reviewer guide | Where to start, mechanical versus judgment, follow-ups |
| Links | Issue keywords and context that survives dead links |
| AI involvement | Only if required (block 13) |

Interface = public functions, CLI flags, config keys, env vars, routes, schemas, formats, event names (who depends on it). Behavior = defaults, output, timing, ordering, errors, side effects, data written. A claim with no test or observation goes under "not verified". Breaking changes: say so in the title or first lines, name who is affected, point to the migration path.

Testing is evidence, not assertion: copyable commands plus results; for a bug fix the failing reproduction before and the result after; where it ran; before and after screenshots or numbers (with machine, data size, runs) for visible or performance changes; for refactors, how "no behavior change" is shown. List only checks that ran this session (`verification-loop`); do not paste whole logs.

### 12. Size and splitting

One self-contained change per PR with its tests, leaving the system working. Size heuristics and split strategies (by layer, by slice, stacking, refactor apart) are in commit block 1 and the references. If the PR cannot get a short title plus two sentences of motivation, propose a split. Each split PR gets its own description of its own diff, names siblings and states merge order. Large mechanical or generated PRs can stand when the reviewer only confirms: say what generated them and how to reproduce.

### 13. AI disclosure, attribution lines, and the external `pr` skill

- Project AI-disclosure: check `CONTRIBUTING`, the PR template and `AGENTS.md`/`CLAUDE.md`. If required, follow that exact format honestly and specifically; if not requested, add nothing. The human author stays responsible.
- Harness-mandated attribution lines (the `Co-Authored-By` trailer on commits and the generated-with line on PR bodies, set by the session) are separate from project AI-disclosure: neither replaces the other; apply each where its source requires it.
- A separately installed external `pr` skill ("Use when writing a PR body") is folded in here as [pr-body-visual-summary-template.md](references/pr-body-visual-summary-template.md) (summary visual, before/after evidence, door and blast radius). Which wins: the project's own template and rules first, then this skill's PR block for structure and evidence, with that reference only supplying a compact picture-first layout it does not contradict.

Keep it true: re-read before requesting review and after each round; add new evidence rather than silently overwriting; mark draft until ready; use closing keywords (`Fixes #123`) only when the PR really resolves the issue and targets the default branch, else `Refs`. Remove secrets, local paths and internal hostnames. Avoid: `Fix bug`/`WIP` titles, file-by-file lists, marketing prose, "tests pass" without detail, claims the diff does not support, links without context.

## Branching and integration (any mode)

### 14. Branching strategy and integrating a branch

Pick the lightest strategy the release cadence allows; follow the repo's existing one if it has one.

| Team and cadence | Strategy |
|---|---|
| Solo or 2-3 people, deploys on every merge | Trunk-based: short-lived branches (about a day or two) off the main branch, merged often; unfinished work behind a flag |
| Small to mid team, continuous delivery, review required | GitHub-flow style: one topic branch per change, PR to main, deploy from main |
| Scheduled or versioned releases, several supported versions | Release branches cut from main; fixes land on main first, then are cherry-picked back |
| Long-lived parallel lines, slow certification | Heavier flows with a develop branch only when a real need justifies the overhead |

Integrating: **rebase** your own unshared topic branch onto the updated main for a linear, readable history; **merge** (or squash-merge) when the branch is shared, long-lived, or the merge commit itself is worth keeping. Rule for both: never rewrite published history; rebase only commits not yet pushed; a branch already pushed follows block 6, and only when the user asks (block 5, block 6). Tidying a private branch before merge (fixup, squash, reword) is block 5. Do not add or drop the `Co-authored-by` or generated-with attribution lines to match a style note: the session or project sets those (block 13).

## Merged checklist

1. User asked me to commit or push? If not, stop at proposing.
2. One logical change per commit; refactor apart from behavior; tests with logic?
3. Staged diff reviewed, no secrets or generated files?
4. Message imperative, subject <=50, why in the body, break marked, SemVer effect right?
5. Unpushed only for rewrites, else revert; pushing rewritten work uses lease plus `--force-if-includes`, one branch.
6. PR title `type(scope): summary`; motivation, interface and behavior split, evidence, door and rollback, reviewer guide present?
7. Strategy matches team size and cadence; rebase only unshared work, merge shared work, never rewrite published history?
8. PR is one self-contained change; AI disclosure only as the project requires; no secrets; nothing published without the user's request.

## Deep references

- [conventional-commits-and-semver.md](references/conventional-commits-and-semver.md): read when choosing types, scopes, `!`, BREAKING CHANGE or version bumps.
- [message-craft.md](references/message-craft.md): read when wording subject, body or trailers.
- [atomic-and-small-changes.md](references/atomic-and-small-changes.md): read when deciding how to split or size a diff.
- [staging-and-history-rewriting.md](references/staging-and-history-rewriting.md): read for `git add -p`, amend, `rebase -i`, fixup/autosquash, series.
- [force-push-safety.md](references/force-push-safety.md): read before any push of rewritten history.
- [secrets-hygiene.md](references/secrets-hygiene.md): read to prevent, detect or respond to committed secrets.
- [stacked-prs-landing.md](references/stacked-prs-landing.md): read when landing dependent PRs.
- [proportional-pre-push-checks.md](references/proportional-pre-push-checks.md): read before pushing, to pick minimal checks.
- [worktrees-for-isolation.md](references/worktrees-for-isolation.md): read when a second checkout is needed.
- [description-anatomy-and-title.md](references/description-anatomy-and-title.md): read when writing the title, opening paragraph, Motivation or Changes.
- [evidence-risk-and-interface-vs-behavior.md](references/evidence-risk-and-interface-vs-behavior.md): read for Testing, Risk and Rollback, interface versus behavior.
- [size-splitting-and-ai-disclosure.md](references/size-splitting-and-ai-disclosure.md): read for large PRs, templates, draft status, AI disclosure.
- [pr-body-visual-summary-template.md](references/pr-body-visual-summary-template.md): read to write a short PR body led by a diagram, diff sketch or tree, with before/after evidence and merge danger (door, blast radius).
- [atomic-commits-and-safe-history-guide.md](references/atomic-commits-and-safe-history-guide.md): read for the full original commit guide.
- [pr-description-guide.md](references/pr-description-guide.md): read for the full original PR guide.
- [sources.md](references/sources.md): read for statuses, reading limits, claims not adopted.
- [trigger-evals.md](references/trigger-evals.md): read when tuning the description or checking neighbors.
