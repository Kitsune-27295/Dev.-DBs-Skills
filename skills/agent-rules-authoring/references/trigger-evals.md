# Trigger Evals — `agent-rules-authoring`

> Historical record. Skill names here belong to earlier versions of the library: archived under `archive/skills/` or since renamed. None of them is served.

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

## 2026-12-28: three skills, with a held-out split and an output eval against no skill

**Trigger.** Simulated router that saw only the three active descriptions, alias `haiku`, 3 independent runs of 30
plain-language prompts: 8 per skill and 6 for none; 18 train, 12 held out; nothing was tuned after the runs. All 90
answers matched, 36 of them held out. Prompts that must load this skill:

| # | Split | Prompt |
|---|---|---|
| 2 | train | Set up instruction files so every coding agent knows how to run our tests. |
| 6 | train | The agent keeps ignoring our rule about not touching migrations. Fix it. |
| 10 | train | Our rules folder is way too big, trim it. |
| 14 | train | We have CLAUDE.md and AGENTS.md saying different things. |
| 18 | train | Make the CSS rules apply only when editing the web app. |
| 20 | held | Add a GEMINI.md to this monorepo. |
| 24 | held | Promote my habit of asking for small diffs into a permanent rule. |
| 28 | held | Which of these should be a hook and which should stay written guidance in our agent rules? |

**Output, against no skill.** Task: write `AGENTS.md` and a path-scoped rule for a small monorepo. 7 criteria, 2 runs per arm.
With the skill 6 and 6; without 6 and 6. **No measurable gain on this task**: a mid-size model already does it.
By the retirement rule, the next step is a harder task (audit of a drifted rule set) before keeping or cutting it.
Criteria frozen before any output was read, workers on alias `sonnet`, one judge on alias `opus` that saw anonymised
files. Limits: 2 runs per arm, one task, criteria written by the skill's editor, a judge that can be influenced by
style, no real host and no repeat after a model change.

## 2026-12-28: on a real host

Claude Code 2.1.354, `claude-sonnet-5-6`, only these three skills plus the host's built-ins, no MCP, user instruction
files excluded. Trigger runner: `scripts/trigger_eval.mjs` over `evals/triggers.tsv`.

**Trigger.** See the runner above; its prompts are the `A` rows of `evals/triggers.tsv`.

**Output.** Audit of a repository with 8 planted defects, 3 runs per arm, blind judge: with 8, 8, 8 found; without
7, 7, 7; no false claim in either. The difference is one defect: a force-push ban written only as prose was reported
as needing enforcement in 3 of 3 runs with the skill and 0 of 3 without. The easier writing task before this showed
no difference. The skill loaded by itself in 3 of 3.
