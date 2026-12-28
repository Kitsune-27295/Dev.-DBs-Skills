# Keeping large tool output out of the context

Read when a command, query or tool reply can be large and you are deciding what the model sees.

Ideas from `context-mode` (Elastic License 2.0): behaviour only, own words, no code or text.

## Shape of the reply

- **Store, then point.** Keep the full output in a file or table under a short id. Reply with a
  bounded preview and the exact call that returns the rest.
- **Cut on whole units.** Never split a line or record. Let the single best match exceed the budget
  rather than truncate it. Keep the original order.
- **Say what was left out.** State the total and that more exists. A silent cap reads as "that was
  all".
- **Digest structured data.** For record lists and logs: counts, then the rare records the question
  names.

## Do not lose what matters

- Small outputs and explicit ranged reads pass whole.
- Keep stderr and the exit code, especially when the command succeeded with warnings.
- If the model reads most of a cut output back, stop cutting that source.

## Safety

- A wrapper that runs commands or reads files bypasses the host's permission rules unless it applies
  them itself: check shell, file-read and network rules, not only one of them. Test a denied case.
- Running code as the user with the full environment is not a sandbox. Do not call it one.
- A stored output can hold secrets: redact before writing, and set a retention limit.

## Measure the right thing

Bytes removed from tool results is not session cost. Compare paired runs with and without the change:
total session tokens, cost and whether the task still succeeded. Report the losses too: follow-up
calls can cost more than the bytes saved.
