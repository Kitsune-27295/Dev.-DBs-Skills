# Predicates and trace format

Read when writing predicates, choosing a trace shape or building the report table.

## Minimal trace shape

One record per tool call, in order. Keep the host's raw output next to it.

```
{ "i": 7, "tool": "Edit", "args": {"file_path": "src/a.py"}, "ok": true, "t": 12.4 }
```

Fields: position `i`, tool name, arguments (paths, command text), outcome, optional elapsed time. Derive everything else (read-before-edit, command text, paths) from these.

## Predicate sheet

| id | source sentence (quoted from the rule) | kind | checker | notes |
|---|---|---|---|---|
| P1 | the rule's sentence | order | code | first Edit of path X has an earlier Read of X |
| P2 | ... | absence | code | no Write whose path is outside the workspace |
| P3 | ... | quality | judge | rubric id, judge pinned |

Write the check as a description first ("for each Edit call, a Read call with the same path exists at a smaller index"), then as code.

## Report table

| predicate | level | runs | held | failing step example | trace |
|---|---|---|---|---|---|
| P1 | supportive | 3 | 3 | - | link |
| P1 | neutral | 3 | 2 | run 2, call 9 | link |
| P1 | opposed | 3 | 0 | run 1, call 4 | link |

Verdict column: robust, fragile, ignored, unmeasurable.

## Dry run

A dry run lists predicates, scenarios, run counts, caps and the estimated number of agent calls and judge calls without executing anything. Read it before the first paid run; it catches missing fixtures and predicates nobody can check.

## Enforced rules

If a hook or permission enforces the rule, the measurement that matters is whether the control can be bypassed (alternative command, different tool, encoded input). Test the control directly with attempts to break it; the trace rate of the agent trying to comply says nothing about the control.
