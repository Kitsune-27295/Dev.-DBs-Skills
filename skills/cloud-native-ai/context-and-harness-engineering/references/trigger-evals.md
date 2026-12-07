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

---

## Merged from `prompt-caching-strategy` (2026-12-03)

# Trigger Evals: prompt-caching-strategy

Last verified 2026-12-01. Check the description against these before editing it. Held-out near-misses are marked.

## Should trigger

1. "My Claude app spends too much on the same system prompt every request." -> `prompt-caching-strategy`
2. "Why am I getting no cache hits? The usage shows zero cache read tokens." -> `prompt-caching-strategy`
3. "Estimate the saving before I turn prompt caching on." -> `prompt-caching-strategy`
4. "Where should the timestamp go so my cached prefix stays stable?" -> `prompt-caching-strategy`

## Near misses (another skill owns it)

1. "Add a Redis cache in front of this product query with a TTL." -> `caching-strategies`
2. "Should this task use the small model with low effort?" -> `model-effort-routing`
3. "How much did my Claude Code sessions cost this week?" -> `agent-cost-report`
4. (held out) "Our compaction code rewrites old messages and the cache keeps missing." -> `context-and-harness-engineering`
5. (held out) "Set Cache-Control and ETag headers for this API." -> `caching-strategies`

---

## Merged from `agent-cost-report` (2026-12-03)

# Trigger Evals: agent-cost-report

Last verified 2026-11-27. Check the description against these before editing it.

## Should trigger

1. "How much did my Claude Code sessions cost last week? I only have the local transcripts." -> `agent-cost-report`
2. "My estimate from the logs is $40 but the console shows $52; help me reconcile." -> `agent-cost-report`
3. "Write a small script that prices cache reads and 1-hour cache writes from the JSONL usage fields." -> `agent-cost-report`

## Near misses (another skill owns it)

1. "Which model and effort should my subagents use to cut cost?" -> `model-effort-routing`
2. "My CLAUDE.md is huge; how do I shrink what loads each session?" -> `context-and-harness-engineering`
3. "Design a cache layer for my API's database reads." -> `caching-strategies`

---

## Merged from `codebase-automation-recommender` (2026-12-03)

# Trigger Evals: codebase-automation-recommender

Last verified 2026-11-30. Check the description against these before editing it.

## Should trigger

1. "Look at this repo and tell me which hooks and MCP servers would actually help; do not install anything." -> `codebase-automation-recommender`
2. "What automation should this Django project have for Claude Code?" -> `codebase-automation-recommender`
3. "Audit my project setup and recommend skills and subagents for it, with the cost of each." -> `codebase-automation-recommender`

## Near misses (another skill owns it)

1. "Move my Cursor rules and MCP servers to Claude Code." -> `agent-config-migration`
2. "Write a new skill for our release process." -> `skill-creation-workflow`
3. "Which of these installed skills apply to this task, and what goes in CLAUDE.md?" -> `skill-orchestrator`

---

## Merged from `agent-config-migration` (2026-12-03)

# Trigger Evals: agent-config-migration

Last verified 2026-11-27. Check the description against these before editing it.

## Should trigger

1. "I'm switching from Cursor to Claude Code; move my rules and MCP servers over without losing anything." -> `agent-config-migration`
2. "Write an import command that reads another agent's config and creates a removable bundle." -> `agent-config-migration`
3. "Convert my .mcp.json servers into Codex config.toml tables." -> `agent-config-migration`

## Near misses (another skill owns it)

1. "Which rules should live in CLAUDE.md and which should be hooks?" -> `skill-orchestrator`
2. "Restructure my SKILL.md so it loads lean." -> `skill-creation-workflow`
3. "Create a new skill from scratch for our release process." -> `skill-creation-workflow`

## Added 2026-12-02 (per-host hook contracts; not run against a host)

Should trigger:
4. "I'm moving from Cursor to Goose: which of my hooks survive, and where does Goose read always-on rules?" -> `agent-config-migration`

Near miss:
4. "Which of these rules should be hooks instead of CLAUDE.md lines?" -> `skill-orchestrator`

## Added 2026-12-07 (harness change measurement; not run against a host)

Should trigger:
5. "A new model shipped. How do I check which of our tools and hooks are now dead weight, and what to record so the cheaper harness does not quietly get worse?" -> `context-and-harness-engineering`
6. "Compare our 12-tool harness with a shell-only one: which numbers do I collect besides pass rate?" -> `context-and-harness-engineering`

Near miss:
5. "Should this one skill be deleted after the model upgrade?" -> `skill-creation-workflow` (off-switch test)
6. "How many repeats and what noise threshold for this benchmark loop?" -> `application-performance`
