# Pack synthesis for `recall`

Pack additions on top of the pstack `recall` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Fan-out hygiene

Start each fan-out subagent with a fresh context window: some harnesses fork the parent conversation by default, which leaks the current chat into the slice.

## Handoff note

Recall reads past sessions; the note that hands the current session to a fresh agent is the reverse direction, and its shape lives in `poteto-mode` (reference `spec-to-ticket-flow.md`, section "Handoff").
