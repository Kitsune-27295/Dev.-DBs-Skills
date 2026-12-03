# Trigger evals: clean-code-for-agents

Last verified 2026-11-27 (mental test against the description; no runs).

Should trigger:
1. "Write a small CSV import module for this repo." Expected: `clean-code-for-agents` (authoring rules).
2. "Clean up this AI-generated PR: too many helpers and comments that repeat the code." Expected: `clean-code-for-agents`.
3. "Before I hand this diff off, self-review it." Expected: `clean-code-for-agents` (section 4 checklist).
4. "Self-review my diff: it mutates the config object passed in and has a vague helper name; also how should I structure a React component?" Expected: `clean-code-for-agents` for the immutability and naming lenses; the framework structure question points to the project or framework docs.

Near-miss (belong to neighbors):
1. "Review my teammate's pull request." Expected: `code-review`.
2. "Should these two services share one schema definition?" Expected: `ssot-and-dry`.
3. "This 3,000-line file needs splitting by layer." Expected: `layered-refactor`.

---

## Merged from `simplification-audit` (2026-12-03)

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

---

## Merged from `change-impact` (2026-12-03)

# Trigger Evals: change-impact

Last verified 2026-12-01. Check the description against these before editing it. Held-out near-misses are marked.

## Should trigger

1. "What is the blast radius of renaming this public API field?" -> `change-impact`
2. "Review this migration plan: can it be rolled back?" -> `change-impact`
3. "Did what we implemented stay inside the planned scope?" -> `change-impact`
4. "Before I refactor the auth middleware, list everything it could affect." -> `change-impact`

## Near misses (another skill owns it)

1. "How do I roll out a column rename with no downtime, in phases?" -> `parallel-change-expand-contract`
2. "Prove this fix meets its acceptance criteria before I say done." -> `verification-loop`
3. "Write an ADR for choosing this queue." -> `adr-architecture`
4. (held out) "Review this diff for bugs." -> `code-review`
5. (held out) "Which tables are slow in this database?" -> `postgres-diagnostics`
