# Pack synthesis for `interrogate`

Pack additions on top of the pstack `interrogate` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Six review axes (dietrichgebert/ponytail review lens, MIT)

Before the adversarial pass, check the diff on six axes: (1) logic and edge cases, (2) safety and trust boundaries, (3) behavior under real load and concurrency, (4) risky code covered by tests, (5) speed, including N+1 queries, (6) dead or speculative code.

## Two-axis review: standards and spec (mattpocock/skills code-review, MIT)

When the change has a spec, add two parallel reviewers, each started with a fresh context window, on the same pinned diff (`git diff --merge-base <base>` plus untracked files; check the base resolves and the diff is not empty before starting them):

- **Standards:** every place the diff breaks a documented repo standard (cite the file and rule; `CODING_STANDARDS.md` or `CONTRIBUTING.md` always included), plus a baseline of Fowler code smells as labelled judgement calls: mysterious name, duplicated code, feature envy, data clumps, primitive obsession, repeated switches, shotgun surgery, divergent change, speculative generality, message chains, middle man, refused bequest. A documented repo standard overrides the baseline; skip what tooling already enforces.
- **Spec:** requirements missing or partial, behavior nobody asked for, and requirements that look implemented but wrongly, each quoting the spec line. Find the spec from issue references in the commits, a path the user gave, or a spec file matching the branch; with no spec, skip this reviewer and say so.

Report the two axes under separate headings without merging or reranking them: code can follow every standard and build the wrong thing, or build the right thing against the conventions.

## Audits that live in this skill's references

- [fundamentals-and-security-audit.md](fundamentals-and-security-audit.md): the read-only five-pillar fundamentals audit, the shipping checklist, the SaaS security audit and STRIDE. Read it to choose which audit method below to run.
- [fundamentals-audit-method.md](fundamentals-audit-method.md), [security-audit-method.md](security-audit-method.md) and [security-attack-classes.md](security-attack-classes.md): the methods themselves.
- [repo-quality-audit.md](repo-quality-audit.md): a one-shot quality audit of a folder, package or whole repo (bugs, risk, scale, missing tests, speed, lean), for when there is no diff to review.

## Additional Guides
- [`common-failure-scenarios.md`](common-failure-scenarios.md)
- [`fundamentals-and-security-audit.md`](fundamentals-and-security-audit.md)
- [`fundamentals-audit-method.md`](fundamentals-audit-method.md)
- [`fundamentals-sources.md`](fundamentals-sources.md)
- [`fundamentals-trigger-evals.md`](fundamentals-trigger-evals.md)
- [`project-foundations-checklist.md`](project-foundations-checklist.md)
- [`repo-quality-audit.md`](repo-quality-audit.md)
- [`security-attack-classes.md`](security-attack-classes.md)
- [`security-audit-eval-notes.md`](security-audit-eval-notes.md)
- [`security-audit-method.md`](security-audit-method.md)
