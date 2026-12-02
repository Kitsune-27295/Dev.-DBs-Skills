# Sources — Code Review (Two-Axis)

- Upstream base: [mattpocock/skills — `skills/engineering/code-review/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md) (MIT License, Copyright (c) 2026 Matt Pocock; retrieved 2026-11-22, incorporating fresh-context subagent isolation from PR #1341).
- **Lapidação / integration (`Dev.-DBs-Skills`):**
  - Connected Fowler's 12 code smells directly to the deeper rules in `solid-principles`, `defensive-domain-modeling`, `vertical-slice-architecture`, `layered-refactor`, `yagni-evolutionary-architecture`, and `codebase-design`.
  - Added conditional Standards-axis cross-checks for diffs touching auth, money, DB queries, or webhooks (`security-audit`, `fundamentals-audit`, `database-audit`).
  - Preserved sequential isolated-pass fallback note for harnesses without parallel subagent spawning.
- (added 2026-11-24) Second-opinion reference: a third-party MIT skill (cross-modal-review) read for ideas, no text reused; calibrated against Google's public reviewer guide (https://google.github.io/eng-practices/review/reviewer/, standard.html and looking-for.html; all 200 OK via curl, tags stripped, first part of each read). The two-axis method is unchanged.
- (added 2026-11-24) The cost multiplier ("roughly double") is our own estimate, not measured.
- (added 2026-12-01, merge 46) Deltas from ECC v2.2.3 (MIT) observation fichas, ideas only, no text copied: `code-reviewer` agent (ECC-agents.md, "MERGE (deltas)"): three-level verdict, order of work, confidence filter; `common/code-review` rule (ECC-rules.md, "Common - detalhe"): severity-to-action map, fix the cause in the shared function, preconditions to request a review. Not adopted: fixed numeric limits (function/file length, 80% coverage); code-review/review-pr/orch-review commands add nothing further.

## Wave 2 (added 2026-12-02): failure modes

- `references/failure-modes.md` restates, in our own words and as a table, the "Common questions" and "It's working if" sections of the upstream docs page `docs/engineering/code-review.md` (mattpocock/skills, MIT, Copyright (c) 2026 Matt Pocock; retrieved 2026-12-02 from the extracted repository archive, read in full). Also `.out-of-scope/subagent-recursion.md` (upstream's decision that recursion guards belong to the harness).
- Not taken: the plugin-namespace remedies in detail, the third-party links, marketing prose. Original restatement; the sub-agent guard sentence is quoted as a user-side fork workaround, not added to the briefs.
