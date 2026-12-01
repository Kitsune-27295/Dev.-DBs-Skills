# Trigger Evals

> **Scored run, 2026-12-01 (single blind pass).** A haiku-class router saw only the 112 name+description lines and the anonymized prompts of all 15 merged skills. Should-trigger passed 5/5; should-not-trigger passed 6/6 (a pass means the skill was, or was not, among the up to 3 skills chosen). Labels were derived from each case's `Expected` text; a few cases are mislabeled near-misses or sit between two skills, so read misses against the case, not as defects by default. One run per prompt, no train/validation split yet.

Last verified 2026-11-27 for the inherited prompt; the others were added in the 2026-12-01 re-cut and have not been run against a host. Prompts to check this skill's description; expected skill in brackets.

## Should trigger
1. "Our agent's context fills up on multi-hour refactors. Should I use compaction, notes or sub-agents?" [context-and-harness-engineering]
2. "Our prompt cache hit rate collapsed after we started trimming old messages. What invariants should the trimming code keep?" [context-and-harness-engineering]
3. "The agent keeps repeating the same lint mistakes. What guides and sensors should the harness have?" [context-and-harness-engineering]
4. "Audit what our agent loads on every turn and rank it by token cost." [context-and-harness-engineering]
5. "Our MCP tool definitions cost 30k tokens on the first turn. How do we trim them?" [context-and-harness-engineering]

## Near misses (belong to neighbors)
1. "What is the maximum length of a SKILL.md name and does it allow double hyphens?" [skill-creation-workflow]
2. "We host third-party skills in our agent framework. How should approval, caching and script execution work?" [skill-creation-workflow]
3. "Walk me through creating, testing and packaging a new skill, and tune its description." [skill-creation-workflow]
4. "Create a skill that audits our always-loaded context." [skill-creation-workflow to build the skill; the audit method comes from this skill]
5. "Which model and effort level should each subagent use for this task?" [model-effort-routing]
6. "Design the hybrid RAG pipeline and tool contracts for our support agent." [agentic-rag-architecture]
