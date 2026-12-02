# Trigger Evals

Last verified 2026-11-27 (mental check against the description; not a measured run).

## Should trigger (`simplification-audit`)

1. "Find dead code and unused config keys in this repo and tell me what is safe to delete."
2. "Which flags and states in the order service are only there out of habit? Rank removal candidates."
3. "Should we keep the old import path, or can we drop it? Check who uses it."

4. "Clean up the dead code in this module: classify the risk of each item and remove the safe ones, testing after every deletion."

## Near-miss (belongs to a neighbor)

1. "Should I add an interface here now or wait for a third case?" -> `kiss-yagni-aha`
2. "Migrate all callers off the old API without breaking consumers." -> `parallel-change-expand-contract`
3. "Audit this third-party repository before I depend on it." -> `oss-deep-audit`

## Added 2026-12-02 (review and repo-audit procedures)

Should trigger:

5. "Review this diff for over-engineering: abstractions with one implementation, config nobody sets, helpers the repo already has."
6. "Audit the whole repo and rank what is wrong: bugs, security, behavior under load, missing tests, slow paths, and what to delete or merge. Report only, change nothing."

Near miss:

4. "Review this PR against our coding standards and the ticket's spec." -> `code-review`
