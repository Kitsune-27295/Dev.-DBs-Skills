# Skill Admission, Contract Checklist and Baseline-First Authoring

Sources: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices · https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md · https://github.com/obra/superpowers (MIT, writing-skills) · https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models (read 2026-11-30) · Last verified 2026-11-30

## Contents
- Admission questions
- Skill-contract checklist
- Baseline-first method
- Evals and description tuning
- Retiring instructions: the off-switch test
- How an agent should apply this

The creation procedure itself (intent capture, trigger evals, packaging) is in `SKILL.md` (steps 1 to 9) and [creation-workflow-and-degrees-of-freedom.md](creation-workflow-and-degrees-of-freedom.md); this file owns the admission gate and the contract lens.

## Admission questions
A skill's description is resident in every session; its body costs tokens when loaded. Before writing, answer five questions. These are this skill's synthesis, grounded in the best-practices guide ("only add context Claude doesn't already have"; build evaluations before extensive documentation).

1. **Which task fails without it?** Name it and show the failure (see baseline below). "Would be nice" is a no.
2. **What do existing instructions already cover?** If a project file, rule or existing skill does about 80%, extend it; extension adds no new resident description.
3. **Is the trigger evaluable?** Write three phrases that should fire it and one that should not. If you cannot, it is a note, not a skill.
4. **Is it product-specific?** Product procedures belong in that product's docs or instruction file; skills should be reusable across tasks.
5. **What is the resident cost?** Count the description's tokens times the sessions that carry it. A broad description that steals routing from a neighbor costs more than a missing skill.

Choose the kind by who decides: a path-scoped standard is a rule; a stepwise procedure triggered by a request is a skill; isolated-context work returning a summary is a subagent; something that must fire on a tool event deterministically is a hook (enforced, not advisory). Delete a capability no task needs.

## Skill-contract checklist
Review a skill as an execution contract, tracing how an agent enters, loads, delegates and verifies (a lens adapted from third-party review practice; ideas only).

| Stage | Ask |
|---|---|
| **Input** | Does the description say what it does and when, in third person, with task keywords? Are required inputs and assumptions (installed tools, network) stated? |
| **Loading** | Is the body the workflow only, with variants one hop away in named references? Is it under the line limit? (limits: [skill-spec-and-authoring-rules.md](skill-spec-and-authoring-rules.md)) |
| **Delegation** | Is each subagent justified by scope or context isolation, with model and effort chosen per call (`setup-pstack` (`references/model-effort-routing.md`))? Does the lead own the final result? |
| **Validation** | Is there a check on the same surface the skill claims (script, test, rubric)? Is a missing check reported as unverified? |

Findings rank: invalid or missing resources (an agent can follow and fail) first; wasted context or duplicated ownership next; style last.

## Baseline-first method
The best-practices guide prescribes evaluation-driven development: run the task without the skill and note specific failures, write three scenarios for those gaps, measure the baseline, write minimal instructions, iterate against the baseline. The MIT-licensed `writing-skills` skill in the superpowers plugin (credit: Jesse Vincent) frames this as test-driven development for documentation; the method is restated here in new words:

1. **RED:** run pressure scenarios with no skill; record exactly how the agent fails or rationalizes.
2. **GREEN:** write the smallest skill that closes those gaps; rerun and confirm compliance.
3. **REFACTOR:** find new loopholes, plug each and rerun.

That skill lists when not to create a skill: one-off solutions, practices already well documented elsewhere, project-specific conventions (they belong in the instruction file), and mechanical constraints a regex or validator can enforce (automate those).

## Evals and description tuning
The `skill-creator` skill in the public Anthropic skills repository runs each test case twice in the same turn, with the skill and against a baseline (no skill for a new skill, a snapshot of the old version when improving), and warns against running the baselines later. It has a separate description-optimization step because Claude tends to undertrigger skills: about 20 realistic queries mixing should-trigger and near-miss cases, split into train and held-out sets, with the best description picked by held-out score. Its folders (`agents`, `scripts`, `eval-viewer`, `references`) were read from its `SKILL.md`. Treat its details as upstream behavior and read them there; the pack's own trigger-eval procedure is in [description-writing-and-trigger-evals.md](description-writing-and-trigger-evals.md).

## Retiring instructions: the off-switch test
Instructions written for an older model can become dead weight for a newer one ("hobbling": the model already knows how, and the harness gets in the way). Anthropic reports removing over 80% of Claude Code's system prompt for the Claude 5 generation with no measurable loss on its coding evaluations, and says it was also over-constraining through CLAUDE.md files and skills; `/doctor` in Claude Code applies its rightsizing rules (blog post above). Test, do not purge:
1. Pick three or more real tasks the skill or instruction is meant for.
2. Run each twice in fresh sessions with the same model and effort: skill on, skill off (Claude Code's `/skills` menu can switch one off; check your version).
3. Compare the same tasks on a fixed rubric: pass or fail, errors, corrections you had to make, time. With few tasks, report "inconclusive", not a verdict.
4. Decide: off equal or better means drop; on clearly better means keep; mixed means trim to the lines that earn their cost, each with its scope and reason.
5. While reading, flag emphatic directives (`NEVER`, `ALWAYS`, capitals) given without a reason, explanations of what the model already knows, and cautions whose cause no longer exists.
Repeat after every model change. It is an experiment, not a cleanup: remove, measure, bring back only what is missed.

## How an agent should apply this
- Run the five admission questions first; stop at the first honest "no".
- Capture the baseline failure before writing; keep the skill to those gaps.
- Walk the four contract stages and report findings by severity.
- For an edit to an existing skill, compare against a snapshot of the old version.
- Test with the models you will actually route to (the guide suggests Haiku, Sonnet and Opus).
- After a model upgrade, run the off-switch test on each skill and instruction file before keeping it.
