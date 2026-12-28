# Trigger Evals — `agent-rules-authoring`

> Historical record. Skill names written without code formatting are archived under `archive/skills/` and are no longer served.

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
2. "Which skills should apply to this task, and in what order?" [poteto-help]
3. "Choose which model tier and reasoning effort each subagent should use for this refactor." [setup-pstack]
4. "Our agent's context window fills up during long multi-file refactors; design compaction and prompt caching." [`context-and-harness-engineering`]
5. "Set up Husky pre-commit hooks with Prettier and typecheck." [`setup-pre-commit`]
6. "Review this third-party npm package for supply-chain risks before installing it." [interrogate]

## Output eval of `prompt-patterns.md` (2026-12-18, smoke test, run: no separation)

Prompt: rewrite "Be careful with the database. NEVER touch migrations. Write good tests." into usable rules.

| Assertion | Without | With |
|---|---|---|
| Each kept constraint states what to do instead and why, in the same line | Mostly met (the migrations rule gives reason and alternative) | Alternative given, reasons moved to the change notes |
| The tests rule names a check that proves done | Met ("run the narrowest test that would fail on a regression") | Met, same wording |

Neither assertion separated the arms: the baseline already wrote observable rules. The reference did not change the result on this prompt; keep it as a checklist, not as proven uplift. A harder prompt (a long, contradictory rule file) was not tried. Limits: one run per arm, haiku, text only; prompts and assertions written by the same author and graded by the author (not blind); both arms inherited the session's project rules, so some project terms appear in both answers. Read it as an indication, not proof.

## 2026-12-28: after the descriptions dropped the archived neighbours

Simulated router with only the two active descriptions, small model, 3 independent runs of the same 12 plain-language
prompts (4 expected for each skill, 4 for neither). Prompts that must pick this skill: fix an ignored commit rule, add a first AGENTS.md, trim the rules folder. Every run matched the expectation on all 12.

Limits: a roster of two, prompts written by the editor of the descriptions, no held-out set, no real host.
