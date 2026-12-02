# Sources: Git Commits and PRs

One file, one section per origin. Statuses and dates are those recorded when each origin was authored (2026-11-27); the merge did not re-fetch anything.

## Origin: git-atomic-commits (commits, history, pushes, secrets)

Every URL below was checked during skill authoring (re-fetched 2026-11-27).

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://www.conventionalcommits.org/en/v1.0.0/ | 200 OK (WebFetch, 2026-11-27; Firecrawl had no credits) | Header grammar, 16 rules, feat/fix/BREAKING CHANGE, `!`, footers, SemVer mapping, FAQ (multiple types, wrong type, reverts, treat early projects as released) |
| https://cbea.ms/git-commit/ | 200 OK (WebFetch, 2026-11-27) | Seven message rules, imperative test, 50/72 limits, why vs how |
| https://semver.org/ | 200 OK (WebFetch, 2026-11-27) | MAJOR/MINOR/PATCH rules, 0.y.z, pre-release/build metadata, deprecation and accidental-break FAQ |
| https://google.github.io/eng-practices/review/developer/small-cls.html | 200 OK (WebFetch, 2026-11-27) | Why small changes, size guidance, refactor/test separation, splitting strategies, keeping the build working, rejection for size |
| https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project | 200 OK (WebFetch, 2026-11-27) | Commit guidelines, `diff --check`, workflows, rebase plus force on topic branches |
| https://git-scm.com/book/en/v2/Git-Tools-Interactive-Staging | 200 OK (WebFetch, 2026-11-27) | `git add -i`, `add -p` hunk keys, reset/checkout patch modes |
| https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History | 200 OK (WebFetch, 2026-11-27) | amend, rebase -i commands, reorder/squash/split/drop, filter-branch caveat, recovery |
| https://git-scm.com/docs/SubmittingPatches | 200 OK (WebFetch, 2026-11-27) | Separate logical commits, message content, DCO sign-off, trailers, cover letter, iterating by replacement, `--pretty=reference` |
| https://git-scm.com/docs/git-push | 200 OK (WebFetch, 2026-11-27; whole page, fragment ignored) | `--force`, lease forms, `--force-if-includes`, background-fetch mitigations, `+refspec`, `receive.denyNonFastForwards` |
| https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html | 200 OK (WebFetch, 2026-11-27) | Pre-commit detection, revoke/rotate/delete/log order, history squash caveat, Docker ENV/ARG, restart does not revoke |
| https://docs.github.com/en/pull-requests/get-started/about-stacked-prs | 200 OK (WebFetch, 2026-11-27) | Stack definition, same-repo requirement, no cross-fork or GitHub Desktop, bottom-up merge, retargeting, merge methods, protection inheritance |
| https://docs.github.com/en/pull-requests/reference/stacked-prs-cli-commands | 200 OK (WebFetch, 2026-11-27) | `gh stack` commands, force-with-lease pushes, conflict handling, gh 2.0+ and Git 2.36+ requirement |
| https://git-scm.com/docs/git-rebase | 200 OK (WebFetch, 2026-11-27) | `--onto`, `--update-refs` worktree caveat, `--autosquash`/`--fixup`, `--exec`, dropped commits |
| https://git-scm.com/docs/githooks | 200 OK (WebFetch, 2026-11-27) | pre-push arguments and stdin, abort on non-zero, `core.hooksPath`, hooks are not versioned |
| https://git-scm.com/docs/git-worktree | 200 OK (WebFetch, 2026-11-27) | add/list/remove/prune/repair/lock, one-branch-one-worktree guard, shared vs per-worktree state, submodule wording |
| Third-party skills on stacked-PR landing, pre-push checks and worktrees, read locally | Local files, read for ideas only (2026-11-24) | Third-party skill read for ideas, no text reused (licenses not confirmed) |

### Reading limits

WebFetch returns model-condensed summaries, not raw pages; quotes are paraphrased. No scripts or data files exist in this skill. Command examples were not executed. Items labeled "inference" are the author's reasoning.

### Claims not adopted as fact

- Git project branch rule (`maint` for fixes, `master` for features): not re-confirmed on the fetched pages; removed.
- Angular origin of the common non-spec commit types: not on the spec page; stated as a convention only.
- `git stash save` deprecated since a given Git version: not on the book page; flagged as manual knowledge.
- `git filter-repo` usage, `git add -N`, `git diff A...B`, `git restore --staged`, pre-push `--no-verify`: not read from the fetched pages.
- Tags rejecting all updates and branches accepting only commits (push rules): not re-read; removed.
- GitHub stack feature preview status: inferred from a campaign tag; merge-commit shape (per PR or per group) not re-checked.
- Earlier "GitHub CLI 2.90" requirement: contradicted by the CLI reference (2.0 or later); corrected.

## Origin: pr-description (PR text, templates, AI disclosure)

Every URL below was re-fetched on 2026-11-27 (earlier check: 2026-11-24). Statuses are HTTP codes from the fetch; content was then read as extracted text.

| Source | Retrieved status | What it contributed |
|---|---|---|
| https://google.github.io/eng-practices/review/developer/cl-descriptions.html | 200 OK, re-read 2026-11-27 | What and why, first-line rule, body content, bad-description examples, tags, re-read before submit |
| https://google.github.io/eng-practices/review/developer/small-cls.html | 200 OK, re-read 2026-11-27 | Size heuristics, one self-contained change, splitting strategies, separate refactors, tests with code, rollback |
| https://google.github.io/eng-practices/review/developer/ | 200 OK, re-read 2026-11-27 | Index of the author's guide |
| https://www.conventionalcommits.org/en/v1.0.0/ | 200 OK, re-read 2026-11-27 | Title grammar, types, scope, `!` and BREAKING CHANGE, SemVer mapping |
| https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request | 200 OK on 2026-11-27 via redirect to `/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request` | Title and description step, draft option |
| https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue | 200 OK, re-read 2026-11-27 | Closing keywords and syntax for same and other repositories; the PR must target the default branch (added 2026-11-27) |
| https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository | 200 OK, re-read 2026-11-27 | Template file locations, multiple templates, default-branch requirement |
| https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates | 200 OK, re-read 2026-11-27 | Template behavior, draft pull request semantics |
| https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests | 200 OK on 2026-11-27 via redirect to `/en/pull-requests/reference/pull-requests` | Draft pull requests, code-owner review request on ready |
| https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/reviewing-proposed-changes-in-a-pull-request | 200 OK on 2026-11-27 via redirect to `/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request` | Approval dismissal on new commits, request-changes semantics |
| https://ai-declaration.md | 200 OK on 2026-11-27 via redirect to `/en/0.1.2/` | Public example of an AI-involvement disclosure scheme: levels, processes, components; global level is the highest present, unlisted processes count as none |
| Third-party skills read for ideas, no text reused (licenses not confirmed, no paths cited) | Read locally in an earlier pass; not re-read 2026-11-27 | Idea prompts only: separate interface from behavior changes, evidence before and after, merge danger and reversibility, per-stage AI-usage disclosure, keep the description updated. All text here is original |

### Reading limits

- GitHub documentation pages were read as rendered text; labels and options may change over time.
- The Google pages describe a changelist workflow; the advice is generalized to pull requests.
- The size figures (about 100 and 1000 lines) are Google's stated rule of thumb, not a universal threshold.
- Fetched pages were read as extracted text, not rendered; UI labels may differ.
- Conventional Commits grammar details live in `git-atomic-commits`; this skill cites the spec only for the title shape.
- No scripts, SQL or data files exist in this skill; nothing was run.
- AI-DECLARATION was read at version 0.1.2 only; it is one scheme, and many projects require nothing or use their own format.

### Claims not adopted as fact

- The section layout (Motivation, Changes with interface and behavior split, Testing, Risk and rollback, Reviewer guide) is own synthesis, not an official standard.
- "One-way or two-way door" and "blast radius" are common engineering vocabulary used here as own framing, not quotes from a read source.
- No numeric claims from third-party skills (stage percentages, grading ranges) are adopted.

- The Conventional Commits spec does not define types beyond `feat` and `fix`; the longer type list is the Angular-derived convention and is not presented here as part of the specification (corrected 2026-11-27).

## Origin: git-workflow (ECC skill; merged 2026-12-01, ticket 55, no source text copied)

- Licence: not re-checked; idea only. Ficha: ECC-skills-S02.md, section "Deltas MERGE".
- Taken: branching-strategy table by team size and cadence; merge versus rebase with the never-rewrite-published-history rule (SKILL.md block 14).
- "Ja coberto": tidying local commits before merge (interactive squash/fixup on an unshared branch) is already blocks 5-6 and `staging-and-history-rewriting.md`; block 14 only links to it.
- Not adopted: the source note that turns off the co-author trailer (attribution lines come from the session; block 14 covers them). common/git-workflow, pr, prp-commit and the commit-reviewer agent add nothing beyond this.

## Origin: mattpocock/skills `engineering/pr` (merged 2026-12-02)

- Source: [mattpocock/skills](https://github.com/mattpocock/skills), path `skills/engineering/pr/` (`SKILL.md`, `CREDITS.md`); MIT License, Copyright (c) 2026 Matt Pocock; retrieved 2026-12-02 from an extracted copy of the repository (not through the live site).
- Credit carried over from upstream: the Summary section's menu of visuals and its placement guidance come from Dex Horthy (Humanlayer), skill `show-me` (https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md), reproduced by upstream almost word for word. That `show-me` page was not read here; only upstream's own credit note was.
- Taken: the three-section body (Summary, Evidence, Merge Danger), the visual menu and its examples, door and blast-radius wording, in `references/pr-body-visual-summary-template.md`. Near-verbatim by design; prose trimmed.
- Not adopted: upstream frontmatter `metadata.credits` (this pack keeps `name` and `description` only), its `agents/openai.yaml`, and the instruction to read `GLOSSARY.md` as a requirement (kept as "when one exists"). The "S-tier / A-tier" evidence ranking is kept as plain wording (strongest, next).
