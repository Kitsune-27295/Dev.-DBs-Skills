# Trigger Evals

> **Scored run, 2026-12-01 (single blind pass).** A haiku-class router saw only the 112 name+description lines and the anonymized prompts of all 15 merged skills. Should-trigger passed 8/8; should-not-trigger passed 4/4 (a pass means the skill was, or was not, among the up to 3 skills chosen). Labels were derived from each case's `Expected` text; a few cases are mislabeled near-misses or sit between two skills, so read misses against the case, not as defects by default. One run per prompt, no train/validation split yet.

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
