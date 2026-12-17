# Trigger evals for `revision-pass`

## Should trigger
1. "Use revision-pass to run its primary workflow in this repository."
2. "Apply revision-pass checklist and constraints to this task."

## Should NOT trigger (near-miss)
1. "Create or refactor a generic Agent Skill SKILL.md." -> `skill-creation-workflow`
2. "Review code diff for security bugs and edge cases." -> `interrogate`
