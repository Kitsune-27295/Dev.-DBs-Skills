# Pack synthesis for `poteto-mode`

Pack additions on top of the pstack `poteto-mode` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Verification share (Lauren Tan, SpaceXSI talk)

Spend most verification effort (the talk cites about 70%) on runtime and formal verification artifacts (`create-verification-skill`, `create-formal-verification-skill`, `statechart`) rather than on reading the diff line by line.

## Delegate and keep a dated wiki (mattpocock/skills chief-of-staff, MIT; unfinished upstream)

In a long run, keep the main thread for the user: hand each task to a background subagent started with a fresh context window, brief it with pointers (pages, notes, commits, issues) instead of copies, and relay results outcome-first.

Keep durable memory in a wiki the next session can read: a shared one if it exists (follow its conventions), otherwise a location agreed with the user. An `index.md` lists every page with a one-line summary; each page covers one decision, problem, subsystem or preference and cites its sources without copying them. Ingest every durable fact into all pages it touches; read the index before a decision or a brief; periodically delegate a pass for contradictions, orphans and stale claims. Write history, not the present: date every claim, cite the commit a claim about code was true at, and mark an old claim superseded instead of rewriting it. After friction, offer the environment change that would have prevented it (`reflect`, `correct`).

## Spec-to-ticket flow (mattpocock/skills, MIT)

Clarify with `sharpen`, write the spec with the domain vocabulary of `principle-model-the-domain`, cut it into vertical tracer-bullet tickets, implement each with `tdd`, then triage and run a retrospective with `reflect`. For the full flow (issue tracker, triage states, ticket shape), read [spec-to-ticket-flow.md](spec-to-ticket-flow.md).
