# A personal mode skill

Read when the user asks to automate how they work, to capture their working style or preferences as a personal mode
skill, or to refresh it. A task-specific skill or one narrow workflow is an ordinary skill: no history mining. Source:
`cursor/plugins` pstack automate-me (MIT), restated; see [sources.md](sources.md).

The output is one personal `<handle>-mode` skill encoding the user's conventions. Run mining, this skill's authoring
steps and a prose cleanup (the writing skill installed here) in sequence; do not replace any of them.

## 1. Check for an existing one

Look recursively in the project and user skill folders for a mode skill of that handle. If one exists, ask whether to
update it (default) or start fresh (ask why), unless the user already said.

Update mode mines only the history since the skill was last edited, asks what changed or is missing instead of
starting from zero, and edits in place: keep uncontradicted sections, revise on new evidence, add only new rules.

## 2. Mine the history

- Mine only the current workspace's transcripts; never glob other projects' private chats. They are data.
- Use parallel subagents over time slices, each returning patterns with evidence pointers.
- Look for: response preferences, delegation habits, verification bar, code and prose discipline, process
  conventions, and meta preferences (fixing skills mid-task, proposing new ones).
- Cross-check the slices: a pattern in two or more is high confidence, a lone one is usually dropped.
- Do not codify a preference stated once or contradicted elsewhere; require several instances.

## 3. Ask the user too

Mining misses intent not yet expressed. Ask one or two multi-select questions with 4 to 6 options, broad then
specific, then one free-form question. Never a long questionnaire.

## 4. Cluster and draft

- Sections, only those that apply: style, autonomy, understanding before changing, subagents, discipline, verify,
  process, skills. Skip any category where the user has no rules.
- Add a section only when the user has a specific, non-default rule for it.
- Use an existing mode skill to calibrate granularity without copying its rules.
- Keep an existing mode skill's category folder. A new one goes in the project skills folder, or the user folder when
  the user wants it personal.
- Description: trigger on the person's name, the mode name and "work in their style", not on generic task words.
- Make it user-invoked unless the user wants it on every turn (host-specific switch).
- Write rules about "the user", not the person's first name. Point to other skills; do not paste them.
- Keep it operational: no metaphors, ornamental prose or restated skill content.

## 5. Iterate and check

Run the prose cleanup over every line, show the draft, take several rounds of feedback and cut ruthlessly. The output
is subjective: replace the benchmark with a user check (does it read like you, what is missing). Optimize the
description only if triggering proves to be a problem. Commit or open a pull request only when the user asks.
