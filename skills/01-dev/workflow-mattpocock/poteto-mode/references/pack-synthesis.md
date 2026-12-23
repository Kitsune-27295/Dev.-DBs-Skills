# Pack synthesis for `poteto-mode`

Pack additions on top of the pstack `poteto-mode` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Verification share (Lauren Tan, SpaceXSI talk)

Spend most verification effort (the talk cites about 70%) on runtime and formal verification artifacts (`create-verification-skill`, `create-formal-verification-skill`, `statechart`) rather than on reading the diff line by line. For applying this same coordinator → `how`/`why` → `arena` → `interrogate` → observable-verification organization to non-code domains (media, 3D/CAD, docs, vaults, ops), see `skill-creation-workflow` (`references/agent-organization-and-pstack.md`).

## Delegate and keep a dated wiki (mattpocock/skills ea, MIT)

In a long run, keep the main thread for the user: hand each task to a background subagent started with a fresh context window, brief it with pointers (pages, notes, commits, issues) instead of copies, and relay results outcome-first. Run a `reflect` pass roughly every 1-in-5 subagent sessions (prioritizing sessions where friction occurred, including `implement-spec`), and offer a recurring job when a task plainly recurs.

Keep durable memory in a wiki the next session can read: a shared one if it exists (follow its conventions), otherwise a location agreed with the user. An `index.md` lists every page with a one-line summary; each page covers one decision, problem, subsystem or preference and cites its sources without copying them. Ingest every durable fact into all pages it touches; read the index before a decision or a brief; periodically delegate a pass for contradictions, orphans and stale claims. Write history, not the present: date every claim, cite the commit a claim about code was true at, and mark an old claim superseded instead of rewriting it. After friction, offer the environment change (constrained interfaces, data sources, broken conventions) that would have prevented it (`reflect`, `correct`) before the next feature.

## Resumable orchestration and hand-off notes (ideas only, no licence upstream)

`playbooks/pause-safely.md` and `playbooks/session-pickup.md` already own the stop and the pickup. This adds the ledger a multi-step run keeps while it runs, so a fresh session can resume mid-chain without re-deriving anything. Read it when a run chains three or more steps or skills, or may outlive the session.

Keep one plan file per run, outside the repository tree if it holds nothing worth committing, and append to it; never delete an entry. Each entry records:
- **Goal:** one line, confirmed by the user, and the status of the run (`draft`, `approved`, `partial`, `complete`, `aborted`).
- **Steps:** an ordered list; each names the skill or playbook, its status (`pending`, `done`, `failed`, `ambiguous`), and a gap flag when no skill fits.
- **Hand-off per finished step:** what the next step needs (decisions, file paths, ids), with links to the evidence (commit, test output, issue), not copies.
- **Open:** blockers and questions waiting on a person.
- **Next action:** the single first command or step a fresh session runs.

Rules for the run:
- Classify every outcome as success, failure or ambiguous; an ambiguous outcome is asked about, never recorded as success.
- Retry a failed step once with a refined brief, then pause with the options (retry, skip, edit the plan, stop) instead of looping.
- Run steps in order; reorder only through an edit to the plan the user can see.
- On resume, trust the ledger and verify only the step that was in flight; routing the remaining steps to skills is `poteto-help`.

## Spec-to-ticket flow (mattpocock/skills, MIT)

Clarify with `sharpen`, write the spec with the domain vocabulary of `principle-model-the-domain`, cut it into vertical tracer-bullet tickets, implement each with `tdd`, then triage and run a retrospective with `reflect`. For the full flow (issue tracker, triage states, ticket shape), read [spec-to-ticket-flow.md](spec-to-ticket-flow.md).

## Refactoring smell treatments

When running `playbooks/refactoring.md` and selecting minimal behavior-preserving treatments per code smell (plus the stop-before-redesign escalation gate to `architect`), read [smell-to-refactoring-catalog.md](smell-to-refactoring-catalog.md).

## Agent loops: design, review and recovery (ECC v2.2.3 `loop-design-check`, `agent-introspection-debugging`, `santa-method`; MIT, own words)

Before handing a repeating task to a loop, when a loop spins or games its check, or when an autonomous run stalls, read [`agent-loops-design-and-recovery.md`](agent-loops-design-and-recovery.md): the four-condition gate, a decidable goal with a must-not boundary, servo vs regulator, plan/build/judge with an independent judge (two fresh reviewers when no deterministic check exists), damping, five failure modes, and contained recovery of a failing run. The Autonomous run and Hillclimb playbooks keep the drive-to-predicate steps. Provenance: `NOTICE.md` section 20.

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
- [`agent-loops-design-and-recovery.md`](agent-loops-design-and-recovery.md)

## Implementer and reviewer hand-off

When one agent implements and another reviews, read [implementer-reviewer-handoff.md](implementer-reviewer-handoff.md).
