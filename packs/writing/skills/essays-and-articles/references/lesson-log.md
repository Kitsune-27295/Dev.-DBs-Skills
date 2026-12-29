# Lesson log

An entry is for the next similar situation, not a diary of this one. Write one only when there was debugging, rework, rollback, a failure or a non-obvious decision; skip typos and routine work.

1. Search existing entries for the cause's keywords. Same root cause with a new symptom: add the symptom to that entry. New cause: new entry.
2. Ask why until the mechanism, not the symptom, is named. If it was not established, say "cause not established"; a guess stored as a lesson misleads later. For an open bug use `principle-fix-root-causes`.
3. Generalise to the class (for example "a changed default broke old behaviour") while keeping the concrete facts.
4. Write it, usually four to eight sentences:

```markdown
## <the pattern, not the event>
Context: what was attempted and what happened.
Cause: the mechanism, with the evidence.
Next time: when I see <signal>, I will <action>.
Related: links to neighbouring entries
```

Checks: the title names the pattern; the signal is something observable; the action is specific; no secrets, credentials or personal data. Without a "next time" sentence there is no lesson yet.

Failures usually teach more than successes. A repeated lesson that could be a test, lint rule or checklist item should become one, since a note enforces nothing. Use the project's existing notes location; do not create a new system unasked.
