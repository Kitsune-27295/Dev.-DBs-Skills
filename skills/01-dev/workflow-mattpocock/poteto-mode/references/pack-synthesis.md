# Pack synthesis for `poteto-mode`

Pack additions on top of the pstack `poteto-mode` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Verification share (Lauren Tan, SpaceXSI talk)

Spend most verification effort (the talk cites about 70%) on runtime and formal verification artifacts (`create-verification-skill`, `create-formal-verification-skill`, `statechart`) rather than on reading the diff line by line. For applying this same coordinator → `how`/`why` → `arena` → `interrogate` → observable-verification organization to non-code domains (media, 3D/CAD, docs, vaults, ops), see `skill-creation-workflow` (`references/agent-organization-and-pstack.md`).

## Delegate and keep a dated wiki (mattpocock/skills ea, MIT)

In a long run, keep the main thread for the user: hand each task to a background subagent started with a fresh context window, brief it with pointers (pages, notes, commits, issues) instead of copies, and relay results outcome-first. Run a `reflect` pass roughly every 1-in-5 subagent sessions (prioritizing sessions where friction occurred, including `implement-spec`), and offer a recurring job when a task plainly recurs.

Keep durable memory in a wiki the next session can read: a shared one if it exists (follow its conventions), otherwise a location agreed with the user. An `index.md` lists every page with a one-line summary; each page covers one decision, problem, subsystem or preference and cites its sources without copying them. Ingest every durable fact into all pages it touches; read the index before a decision or a brief; periodically delegate a pass for contradictions, orphans and stale claims. Write history, not the present: date every claim, cite the commit a claim about code was true at, and mark an old claim superseded instead of rewriting it. After friction, offer the environment change (constrained interfaces, data sources, broken conventions) that would have prevented it (`reflect`, `correct`) before the next feature.

## Spec-to-ticket flow (mattpocock/skills, MIT)

Clarify with `sharpen`, write the spec with the domain vocabulary of `principle-model-the-domain`, cut it into vertical tracer-bullet tickets, implement each with `tdd`, then triage and run a retrospective with `reflect`. For the full flow (issue tracker, triage states, ticket shape), read [spec-to-ticket-flow.md](spec-to-ticket-flow.md).

## Refactoring smell treatments

When running `playbooks/refactoring.md` and selecting minimal behavior-preserving treatments per code smell (plus the stop-before-redesign escalation gate to `architect`), read [smell-to-refactoring-catalog.md](smell-to-refactoring-catalog.md).

## Additional Guides
- [`playbooks/authoring-a-skill.md`](../playbooks/authoring-a-skill.md)
- [`playbooks/autonomous-run.md`](../playbooks/autonomous-run.md)
- [`playbooks/autopilot-full.md`](../playbooks/autopilot-full.md)
- [`playbooks/autopilot-stack.md`](../playbooks/autopilot-stack.md)
- [`playbooks/babysit.md`](../playbooks/babysit.md)
- [`playbooks/bug-fix.md`](../playbooks/bug-fix.md)
- [`playbooks/eval.md`](../playbooks/eval.md)
- [`playbooks/feature.md`](../playbooks/feature.md)
- [`playbooks/hillclimb.md`](../playbooks/hillclimb.md)
- [`playbooks/investigation.md`](../playbooks/investigation.md)
- [`playbooks/multi-phase-plan.md`](../playbooks/multi-phase-plan.md)
- [`playbooks/opening-a-pr.md`](../playbooks/opening-a-pr.md)
- [`playbooks/pause-safely.md`](../playbooks/pause-safely.md)
- [`playbooks/perf-issue.md`](../playbooks/perf-issue.md)
- [`playbooks/prototype.md`](../playbooks/prototype.md)
- [`playbooks/refactoring.md`](../playbooks/refactoring.md)
- [`playbooks/runtime-forensics.md`](../playbooks/runtime-forensics.md)
- [`playbooks/session-pickup.md`](../playbooks/session-pickup.md)
- [`playbooks/shipping.md`](../playbooks/shipping.md)
- [`playbooks/trace-forensics.md`](../playbooks/trace-forensics.md)
- [`playbooks/visual-parity.md`](../playbooks/visual-parity.md)
- [`playbooks/worktree-cleanup.md`](../playbooks/worktree-cleanup.md)
- [`bugbot-triage.md`](bugbot-triage.md)
- [`spec-to-ticket-flow.md`](spec-to-ticket-flow.md)
- [`smell-to-refactoring-catalog.md`](smell-to-refactoring-catalog.md)
- [`worker.md`](../worker.md)
