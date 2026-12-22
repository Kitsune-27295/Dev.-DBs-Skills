# Pack synthesis for `interrogate`

Pack additions on top of the pstack `interrogate` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Six review axes (dietrichgebert/ponytail review lens, MIT)

Before the adversarial pass, check the diff on six axes: (1) logic and edge cases, (2) safety and trust boundaries, (3) behavior under real load and concurrency, (4) risky code covered by tests, (5) speed, including N+1 queries, (6) dead or speculative code.

- **Boundary-value probing:** at every limit or threshold, test values just below and just above the boundary against the rule the code actually implements, not only the ticket examples.
- **Tracked `shortcut:` exemptions:** do not flag intentional `shortcut:` debt markers in diff reviews unless they introduce a bug, security flaw, or data-loss risk.
- **Crisp review verdict:** end diff reviews with plain-English numbered findings, `Verdict: Ship.` (or blocking items), `Lean: -<N> lines possible.` when bloat is removable, and `Not checked:` for unverified scope.

## Two-axis review: standards and spec (mattpocock/skills code-review, MIT)

When the change has a spec, add two parallel reviewers, each started with a fresh context window, on the same pinned diff (`git diff --merge-base <base>` plus untracked files; check the base resolves and the diff is not empty before starting them):

- **Standards:** every place the diff breaks a documented repo standard (cite the file and rule; `CODING_STANDARDS.md` or `CONTRIBUTING.md` always included), plus a baseline of Fowler code smells as labelled judgement calls: mysterious name, duplicated code, feature envy, data clumps, primitive obsession, repeated switches, shotgun surgery, divergent change, speculative generality, message chains, middle man, refused bequest. A documented repo standard overrides the baseline; skip what tooling already enforces.
- **Spec:** requirements missing or partial, behavior nobody asked for, and requirements that look implemented but wrongly, each quoting the spec line. Find the spec from issue references in the commits, a path the user gave, or a spec file matching the branch; with no spec, skip this reviewer and say so.

Report the two axes under separate headings without merging or reranking them: code can follow every standard and build the wrong thing, or build the right thing against the conventions.

## Consolidated PR review hygiene (the-judge, requesting-code-review, code-review-and-quality)

- **Run deterministic gates before reading:** run the repo's linters, typecheckers, and targeted test suites first; anything caught by automated tooling does not clutter human review comments.
- **Brief reviewers with exact SHAs & fresh context:** pass `[BASE_SHA]`, `[HEAD_SHA]`, intent, and requirements summary cleanly rather than parent conversation logs.
- **Evidence & noise budget:** every internal finding cites a directly read `file:line`; external behavior claims cite fetched primary documentation (`official-docs-research`). Cap low-severity nits inline (e.g., max 5 inline; count overflow in summary) and batch all visible findings into one consolidated review pass (use `COMMENT` rather than `APPROVE`/`REQUEST_CHANGES` when reviewing your own PR due to GitHub API limits).

## Audits that live in this skill's references

- [fundamentals-and-security-audit.md](fundamentals-and-security-audit.md): the read-only five-pillar fundamentals audit, the shipping checklist, the SaaS security audit and STRIDE. Read it to choose which audit method below to run.
- [fundamentals-audit-method.md](fundamentals-audit-method.md), [security-audit-method.md](security-audit-method.md) and [security-attack-classes.md](security-attack-classes.md): the methods themselves.
- [repo-quality-audit.md](repo-quality-audit.md): a one-shot quality audit of a folder, package or whole repo (bugs, risk, scale, missing tests, speed, lean), for when there is no diff to review.
- [owasp-top10-checklist.md](owasp-top10-checklist.md): read when a review or audit must map to the OWASP Top 10 or needs a pass over misconfiguration, cryptography, insecure design, integrity, logging or exception handling (only the delta over the attack-class checklists).

## Additional Guides
- [`common-failure-scenarios.md`](common-failure-scenarios.md): recurring failure modes to scan during fundamentals audits.
- [`fundamentals-sources.md`](fundamentals-sources.md): provenance for the five-pillar fundamentals audit.
- [`fundamentals-trigger-evals.md`](fundamentals-trigger-evals.md): trigger evals for fundamentals/security audits.
- [`project-foundations-checklist.md`](project-foundations-checklist.md): baseline launch readiness checklist.
- [`security-audit-eval-notes.md`](security-audit-eval-notes.md): notes on security audit evaluation scope.
- [click-path-audit.md](click-path-audit.md): a read-only trace of every touchpoint in a bounded UI area (state-action side-effect map, six cancel-out patterns), for when each function works but the screen ends in the wrong state.
