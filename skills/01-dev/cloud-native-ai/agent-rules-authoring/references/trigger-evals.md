# Trigger Evals — `agent-rules-authoring`

Added 2026-12-03 (not yet run against a host). Expected skill in brackets.

## Should trigger
1. "Create a new `.agents/rules/frontend-style.md` rule in Antigravity that only loads when editing `.tsx` files." [`agent-rules-authoring`]
2. "Why is my Antigravity rule with `trigger: modelDecision` being silently ignored?" [`agent-rules-authoring`]
3. "We hit the 20,000-token rules budget in Antigravity and some `always_on` rules stopped inlining. How should we split them across `AGENTS.md`, `glob` rules, and `.agents/skills/`?" [`agent-rules-authoring`]
4. "My `command(git)` rule is in `Allow`, why does Antigravity still ask for confirmation when `command(*)` is in `Ask`?" [`agent-rules-authoring`]
5. "Generate a `.agents/rules/rule-authoring.md` meta-rule template for our workspace so the agent validates future rules." [`agent-rules-authoring`]
6. "How do we map `.agents/rules/*.md` triggers to `.claude/rules/` and `.cursor/rules/` for a multi-IDE team?" [`agent-rules-authoring`]
7. "Audit our `CLAUDE.md` and add an `AGENTS.md` without duplicating them." [`agent-rules-authoring`]

## Near misses (belong to neighbors)
1. "Scaffold a new Agent Skill `SKILL.md` with bundled scripts and run trigger evals for its description." [`skill-creation-workflow`]
2. "Which skills should apply to this task, and in what order?" [`poteto-help`]
3. "Choose which model tier and reasoning effort each subagent should use for this refactor." [`setup-pstack`]
4. "Our agent's context window fills up during long multi-file refactors; design compaction and prompt caching." [`context-and-harness-engineering`]
5. "Set up Husky pre-commit hooks with Prettier and typecheck." [`setup-pre-commit`]
6. "Review this third-party npm package for supply-chain risks before installing it." [`interrogate`]

## Output eval of `prompt-patterns.md` (2026-12-18, designed, not run)

Description unchanged, so no trigger eval was rerun. Planned prompt: rewrite a three-line CLAUDE.md rule block ("Be careful with the database. NEVER touch migrations. Write good tests.") into usable rules, one fresh run without the reference and one reading it.

Assertions both runs are expected to meet (dropped when confirmed): removes the filler line, keeps the migrations boundary. Two assertions expected to separate them:

| Assertion | Without | With |
|---|---|---|
| Each kept constraint states what to do instead and the reason in the same line | Expected: negative-only, no reason | Expected: alternative plus reason |
| The "tests" rule names a command or check that proves done | Expected: still a quality adjective | Expected: a runnable check |

Limits: not executed yet, no outcome recorded; a result needs two isolated runs graded against these assertions.
