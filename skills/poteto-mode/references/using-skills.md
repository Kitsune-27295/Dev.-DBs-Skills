# Using skills and keeping the list

Read at the start of a conversation or multi-step job, when a skill is requested or looks doubtful, or when the host lacks a tool a skill names.

## The skill check

- Check for a matching skill before any response or action, including a clarifying question, a file or git check, or "one thing first".
- A mere question or a quick check also counts as a task that needs the check.
- Load a skill the user asks for by name before doing anything else.
- When the chance a skill applies is small but real, load it; set it aside if it turns out not to fit the situation.
- Apart from trivial edits, "this is simple" or "the skill is overkill" is not a reason to skip it, because simple things grow.
- Follow a loaded skill's workflow unless the user explicitly said to skip it. User and project instructions win over a skill.
- Say which skill or procedure you are using and for what, then follow it. Do this when finishing a branch and when setting up an isolated workspace too.
- A skill already injected by a session-start hook is not loaded a second time.
- If the host's skill loader cannot find an installed skill, read its `SKILL.md` directly.
- Before entering a host's plan mode, run `designing-changes` first if the design has not been done.
- A change of subject starts a new task with a new procedure; do not read it as the next step of the old one.

## The task list

- One item per checklist step of the loaded skill, marked in progress and then completed as you go.
- A step that does not apply stays in the list marked "n/a: reason" instead of being dropped.
- Where the host has no task-list tool, keep a markdown checklist file listing every step, tick each on completion and update it when the plan changes.
- In a long conversation, re-read the task checklist before starting each step.

## When the host differs from the text

- When a tool-mapping table and your actual tool list disagree, trust the tool list.
- Read an old tool name in skill text (such as TodoWrite) as the generic action, here task tracking.
- A step that needs a host-only feature is skipped with a one-line note saying so.
- When an optional capability such as subagents is missing, run the work in order in this session or say it is not installed. Never invent a tool call.
