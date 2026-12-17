# Trigger evals: prose-revision

Prompts that should and should not select this skill. Read when editing its description. Not machine-run: a reader checks the description against each line and its neighbours (`scene-drafting`, `prose-revision`, `story-critique`, `fact-placement`, `canon-query`, `chapter-workflow`, `source-ingest`).

| Prompt | Expected |
|---|---|
| Tighten chapter 3 and remove the AI-sounding phrases, keep every fact. | this skill |
| Line-edit this scene without changing what happens. | this skill |
| The prose feels flat and repetitive, smooth it out. | this skill |
| Write a new fight scene for chapter 9. | not this skill: use `scene-drafting` |
| Does chapter 4 have a structure problem? | not this skill: use `story-critique` |
