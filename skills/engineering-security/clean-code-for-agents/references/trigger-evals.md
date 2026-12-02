# Trigger evals: clean-code-for-agents

Last verified 2026-11-27 (mental test against the description; no runs).

Should trigger:
1. "Write a small CSV import module for this repo." Expected: `clean-code-for-agents` (authoring rules).
2. "Clean up this AI-generated PR: too many helpers and comments that repeat the code." Expected: `clean-code-for-agents`.
3. "Before I hand this diff off, self-review it." Expected: `clean-code-for-agents` (section 4 checklist).
4. "Self-review my diff: it mutates the config object passed in and has a vague helper name; also how should I structure a React component?" Expected: `clean-code-for-agents` for the immutability and naming lenses; the framework structure question points to the project or framework docs.

Near-miss (belong to neighbors):
1. "Review my teammate's pull request." Expected: `code-review`.
2. "Should these two services share one schema definition?" Expected: `ssot-and-dry`.
3. "This 3,000-line file needs splitting by layer." Expected: `layered-refactor`.
