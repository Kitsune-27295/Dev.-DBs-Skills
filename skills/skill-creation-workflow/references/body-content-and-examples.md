# What goes in the body: content, examples, names and triggers

Read in step 5 while writing the body, and in steps 3 and 4 when naming the skill or choosing trigger words. Spec
limits stay in [skill-spec-and-authoring-rules.md](skill-spec-and-authoring-rules.md). Sources: `obra/superpowers`
`writing-skills` and `cursor/plugins` pstack (MIT), restated; see [sources.md](sources.md).

## Contents
- What a skill is
- Body slots
- Code examples
- Names, triggers and search words
- Size and cross-references
- A skill that writes configuration

## What a skill is

- A reusable technique, pattern or reference; never a narrative of how one problem was solved once (no session dates
  or story).
- One flat namespace (`skills/<name>/`), no nested category folders, so skills are searchable together.
- State the action; give a reason for a flexible step, or where the rule is confusing or gets skipped without one.
- Match the tone of a skill to its scope.

## Body slots

Use the slots that change behavior and drop the rest:

- **When to use:** bulleted symptoms and use cases, and when not to use it.
- **Core pattern** (techniques and patterns): a before and after code comparison.
- **Quick reference:** a table or bullets for scanning common operations.
- **Common mistakes:** what goes wrong and the fix.
- **Real-world impact** (optional): concrete results that were observed.

A decision point says how to tell the cases apart and branches explicitly to the matching workflow. A skill without
code still gets a validation loop: check the draft against a reference checklist, revise, check again, then finish.

## Code examples

- One excellent code example per pattern, in the single language most relevant to the domain; do not ship it in
  several languages, the agent can port one.
- Complete and runnable, taken from a real scenario (never contrived), ready to adapt.
- Comments explain why, not what.
- No fill-in-the-blank template as the example of a technique.
- Examples are concrete, not abstract. Compress a worked exchange to the shortest one that still shows the pattern.
- When a rule has a judgment boundary, two contrasting examples are the exception (`agent-rules-authoring`).

## Names, triggers and search words

- Name the skill for what you do or its core insight (`flatten-with-flags`), not the broad category.
- Aim the description under 500 characters when the triggers fit; the library cap is higher.
- A trigger describes the problem (race conditions, inconsistent behavior), not a language symptom (`setTimeout`).
- Keep triggers technology-agnostic unless the skill is technology-specific; then name the technology.
- Put the words an agent would search for in the body: literal error messages, symptom words (flaky, hanging, zombie,
  pollution), and real tool, command and file-type names.
- Synonyms (timeout, hang, freeze) belong in the body for search; the description keeps one trigger per branch.
- Labels, helper names and steps carry meaning; no `helper1`, `step3`, `pattern4`.

## Size and cross-references

- Keep principles, concepts and code patterns under about 50 lines inline in `SKILL.md`.
- A skill injected at every session start aims for under 500 words.
- Bundle full API docs, examples or data when tasks need them: unread bundled files cost no context.
- For a large reference file, give the search commands that find a specific entry.
- Name a dependency by its skill name and its strength: "Required sub-skill" or "Required background".
- Delegate to another skill by its name; never restate its content.
- Move heavy reference (100 lines or more), reusable scripts and templates into their own files.
- Never `@`-link a skill or its files from a skill: it force-loads them and burns context before they are needed.
- Next to each script's run command, show a sample of its output format.
- When an input can be rendered as an image, render it and have the agent inspect it.

## A skill that writes configuration

- Stamp generated config with a defaults version, so a later run migrates old defaults, keeps the values the user
  chose, and reports each replacement.
- Drop entries for retired roles and tell the user.
- After setup, say which file was written, when it takes effect (for example new sessions) and that rerunning updates it.
- A setup skill offers its related follow-on skill once, and accepts a no.
