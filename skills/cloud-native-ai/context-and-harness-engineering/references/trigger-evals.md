# Trigger Evals

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 6/6 (train 3/3, validation 3/3); should-not-trigger 5/5 (train 4/4, validation 1/1). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

Last verified 2026-11-27 for the inherited prompt; the others were added in the 2026-12-01 re-cut and have not been run against a host. Prompts to check this skill's description; expected skill in brackets.

## Should trigger
1. "Our agent's context fills up on multi-hour refactors. Should I use compaction, notes or sub-agents?" [context-and-harness-engineering]
2. "Our prompt cache hit rate collapsed after we started trimming old messages. What invariants should the trimming code keep?" [context-and-harness-engineering]
3. "The agent keeps repeating the same lint mistakes. What guides and sensors should the harness have?" [context-and-harness-engineering]
4. "Audit what our agent loads on every turn and rank it by token cost." [context-and-harness-engineering]
5. "Our MCP tool definitions cost 30k tokens on the first turn. How do we trim them?" [context-and-harness-engineering]
6. "My agent has 40 tiny tools and keeps looping on errors like 'failed'. How should the tool set, results and errors be shaped?" [context-and-harness-engineering]
7. "How much context do I have left in this session?" [context-and-harness-engineering: native command only, no file reads]
8. "Score our harness 0-10 so the same commit always gets the same result, and say how to judge a harness change." [context-and-harness-engineering, pointing to eval-bench in the capability-ecosystem repo]
9. "For this one-off migration, build a throwaway harness with a pass/fail gate; when is it worth turning into a skill?" [context-and-harness-engineering]

## Near misses (belong to neighbors)
1. "What is the maximum length of a SKILL.md name and does it allow double hyphens?" [skill-creation-workflow]
2. "We host third-party skills in our agent framework. How should approval, caching and script execution work?" [skill-creation-workflow]
3. "Walk me through creating, testing and packaging a new skill, and tune its description." [skill-creation-workflow]
4. "Create a skill that audits our always-loaded context." [either skill is acceptable: skill-creation-workflow to build the skill, this skill for the audit method]
5. "Which model and effort level should each subagent use for this task?" [model-effort-routing]
6. "Design the hybrid RAG pipeline and tool contracts for our support agent." [agentic-rag-architecture]

## Added 2026-12-02 (always-on rule injection hooks; not run against a host)

Should trigger:
10. "Write SessionStart and UserPromptSubmit hooks that keep my coding rules on at a level I can switch by typing, keep that level after compaction, and reach subagents." [context-and-harness-engineering]

Near miss:
7. "Add a hook that blocks the commit when the message contains filler phrases." [text-quality-gate]
