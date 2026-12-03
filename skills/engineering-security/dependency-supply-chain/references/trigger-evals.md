# Trigger Evals

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 8/8 (train 5/5, validation 3/3); should-not-trigger 4/4 (train 2/2, validation 2/2). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

Neither origin shipped evals; these hand-written prompts were added by the merge (not run against a host).

## Should trigger `dependency-supply-chain`: versions and locks mode

1. "Add axios to this project; how should I pin it and what do I commit?"
2. "Two of my dependencies need different versions of the same package; how do I resolve it?"
3. "CI keeps rewriting package-lock.json; make installs deterministic."

## Should trigger `dependency-supply-chain`: supply-chain mode

1. "Generate an SBOM for this release and say what it does and does not prove."
2. "Harden our GitHub Actions workflows against supply-chain attacks."
3. "A scanner flags a vulnerable transitive package; how do I fix it?"

## Should trigger: between the two modes (new)

1. "I want to add a new package; check that it is safe, licensed acceptably and pinned right." (one merged intake list)
2. "Upgrade lodash because of an advisory." (bump rules plus the vulnerable-dependency order)

## Near-misses (expected skill in brackets)

1. "Is CVE-2025-1234 actually reachable in our service?" [`vulnerability-triage`]
2. "Audit this third-party repository before we adopt it." [`oss-deep-audit`]
3. "Our tests are flaky in CI." [`ci-test-reliability`]
4. "Write the commit message for this lockfile bump." [`git-commits-and-prs`]

---

## Merged from `oss-deep-audit` (2026-12-03)

# Trigger evals

Last verified 2026-11-27 (mental test of the description; no runtime trigger run).

Should trigger `oss-deep-audit`:

1. "Is this GitHub library safe to adopt in our service? Here is the repo URL."
2. "Explain how this unfamiliar open-source project works internally before we copy its approach."
3. "Compare these two OSS projects and tell me which to build on."

Near misses (expected skill):

1. "Audit my own SaaS app for IDOR and leaked keys." -> `security-audit`
2. "Reverse engineer this shipped Electron app and explain the feature." -> REA (`reverse-engineer-anything`), not this skill
3. "Which version range and lockfile policy should we use for this dependency?" -> `dependency-supply-chain`
