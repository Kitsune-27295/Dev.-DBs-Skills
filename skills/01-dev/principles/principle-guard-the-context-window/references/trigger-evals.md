# Trigger evals for `principle-guard-the-context-window`

Written 2026-12-22 when the description gained the resident-cost, compaction and retrieval clause. Not yet run on the simulated router: unverified.

## Should trigger
1. "How much of my context window do all these skills, rules and MCP servers eat before I type anything?"
2. "I want to add five more MCP servers, do I have room?"
3. "When should I compact this session, now or after the refactor?"
4. "The subagent keeps missing the right files; how do I brief it so it finds them?"

## Should NOT trigger (near-miss)
1. "Trim our CLAUDE.md, it is too long." -> `agent-rules-authoring`
2. "Which model and effort should each agent role use?" -> `setup-pstack`
3. "Why doesn't my skill trigger in a large install?" -> `skill-creation-workflow`
4. "Who calls this function and what breaks if I change it?" -> `knowledge-map`

## Provenance

Ideas from affaan-m/ECC v2.2.3 `skills/context-budget`, `skills/strategic-compact` and `skills/iterative-retrieval` (MIT, Copyright (c) 2026 Affaan Mustafa; mirror `upstream/ecc/`, commit `c05b2d6`), read in full (strategic-compact from its rationale to its optimization patterns), restated in own words. Not adopted: the ECC hook script and its token thresholds, the per-tool and per-skill token figures, the version-specific claim that a given host release removed task tools (not verified), the session-file byte counter, named third-party optimizer tools, and code samples.

## Run of 2026-12-22 (iteration 1)

- Trigger: 3 of 3 should-trigger pass in both versions; 0 false activations (`benchmark-checklist`, `recall`).

- Output (context audit plus compaction plan): the new version meets 6 assertions the previous one does not: flags a skill installed in two scopes, ends with what was not measured and changes nothing until the user picks cuts, says what survives compaction, gives the compaction a one-line focus, compacts after an abandoned approach, caps subagent-brief retrieval at three cycles. The previous version had one useful point the new reference lacks: change MCP servers between sessions, not mid-session, to keep the cached prefix.

- Limits: 20 prompts (3 should-trigger, 2 near-miss per skill under test, written independently of the skill author), 22-skill roster, 3 runs per version with a `haiku` router. The router also saw skills outside the roster installed in the host (`loop-design-check`, `living-docs-governance`); a pick of those counted as a miss. 5 prompts per skill is a small set.
- Limits: one prompt per skill and one run per arm; arms were `sonnet` at medium effort, graded by one reader who did not know which arm was which (labels were randomized) using assertions taken from the new reference, so this measures how closely the answer follows the new content, not general quality. Assertions that both arms met were dropped.

