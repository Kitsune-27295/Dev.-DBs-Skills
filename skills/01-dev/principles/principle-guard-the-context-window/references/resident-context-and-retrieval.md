# Resident context, compaction points and iterative retrieval

Read when asked how much context the setup itself costs, before adding more skills, agents, rules or MCP servers, when choosing when to compact, or when writing a subagent brief whose needed files are unknown. Instruction-file wording and size rules belong to `agent-rules-authoring`; skill-listing budgets belong to `skill-creation-workflow`; model and effort per role belong to `setup-pstack`.

## Contents
- 1. Measure with the host's meter first
- 2. Static audit of resident cost
- 3. Classify and cut
- 4. Report shape
- 5. Compact at phase boundaries
- 6. Iterative retrieval for subagent briefs

## 1. Measure with the host's meter first

The host's own context and usage commands are the only source of what is loaded now and what it costs. A file scan estimates what *could* load; it does not show the active window, remaining room or billing. Say which of the two a number came from.

## 2. Static audit of resident cost

Run only when asked, and keep it read-only. Inventory every always-loaded or per-call component and estimate its tokens (about characters / 4 for code-heavy text, about words x 1.3 for prose; label the result an estimate):

| Component | Loaded | Flag when |
|---|---|---|
| Instruction files (user, project, nested) | every turn | the chain is long, repeats itself, or holds rules a hook or lint should enforce |
| Rule files | every turn or by glob | one rule restated in several files |
| Agent definitions | the description on every delegation | long descriptions; very long bodies spawned often |
| Skill descriptions | every session (listing) | descriptions far over what triggering needs; near-duplicate skills |
| MCP servers | every tool schema, every turn | many tools per server; a server that only wraps a CLI the agent can already run |
| Copies | twice | the same skill installed in two scopes |

MCP tool schemas are usually the largest resident cost; one large server can outweigh every skill description combined.

## 3. Classify and cut

Sort each component: **always needed** (referenced by the instruction files, backs a command in use, matches the project), **sometimes needed** (domain-specific: load on demand), **rarely needed** (no reference, overlaps another, no project match: remove or lazy-load). Cut in order of tokens saved per risk, and after removing anything confirm nothing still references it.

## 4. Report shape

Total estimated resident tokens and the share of the window; a table per component type (count, tokens); issues ranked by savings; the top three changes with their estimated saving; what was not measured. Changes nothing until the user picks which cuts to apply.

## 5. Compact at phase boundaries

Automatic compaction fires at arbitrary points. Prefer to compact at a boundary, after writing the state down:

| Transition | Compact? |
|---|---|
| Research done, plan written to a file | yes |
| Plan done, implementation starting | yes |
| Debugging done, next task unrelated | yes |
| After abandoning an approach | yes, to drop the dead-end reasoning |
| Implementation to testing of the same code | only if switching focus |
| Mid-implementation | no: names, paths and partial state are lost |

What survives compaction: instruction files, files on disk, memory files, git state. What is lost: intermediate reasoning, file contents read earlier, verbal preferences not written down. A task list may not survive (or may not exist on a given host): write the plan to a file before compacting. Give the compaction a one-line focus for the next phase.

## 6. Iterative retrieval for subagent briefs

A fresh subagent does not know which files matter, the codebase's vocabulary or its patterns. Sending everything overflows it, sending nothing starves it, guessing misses. Loop instead, at most three cycles:

1. **Dispatch** a broad search from the task's intent (paths, keywords, exclusions).
2. **Evaluate** each hit: directly implements the target, related pattern or type, tangential, irrelevant. Note what context is still missing.
3. **Refine** with the vocabulary the hits revealed (the codebase may say "throttle" where the task says "rate limit"), drop confirmed-irrelevant paths, and target the named gaps.
4. **Stop** when a few highly relevant files cover the task and no named gap remains, or after the third cycle; pass the subagent file paths and the vocabulary, not file contents.

Three highly relevant files beat ten loosely related ones. Where a code map exists, ask it first (`knowledge-map`).
