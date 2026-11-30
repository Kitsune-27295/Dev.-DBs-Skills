# Modes: Outside-Only (Clean Room) versus Deep, and the Four-Stage Loop

Read when a request says "recreate", "rebuild" or "clone", before the first byte of the target is read. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

Two ideas from the studied tool, restated: a rebuild runs as Study, Build, Check, Ready with a gate between stages; and the person picks, in writing, how far inside the target the study may go. Do not confuse this "outside-only" mode with the observer and builder split of [observer-builder-separation.md](../observer-builder-separation.md): the split governs who may see what; the mode governs what the observer may touch at all.

## 1. The loop and its gates

| Stage | Produces | Gate to leave it | Out of bounds |
|---|---|---|---|
| Study | Capture folder, ledger rows, spec | Authorization line written, mode recorded, every claim labelled observed, derived or inferred | Building, running anything not approved |
| Build | Rebuild in its own folder | Spec and scrubbed ledger exist; stack taken from the person's words; builder holds nothing else | Writing outside the rebuild folder; reading the capture folder as anything but evidence |
| Check | Numbers per check, rerun in full each round | Matrix rerun, unknowns listed with what would measure them | Editing a check to pass; judging by the builder's summary |
| Ready | Something the person can open, run or preview, plus the honest report | Report written from the matrix, effects not exercised named | Calling it done with failing or unknown checks unsaid |

A write by the builder into the evidence folders stops the run and is reported: those records are read-only evidence. The person is asked only about real choices (stack, scope, anything irreversible), never about what the evidence can settle.

## 2. Round budget

- Cap the rounds before the first build (this skill uses three; the studied tool defaulted to one build plus up to six refinements in its app and two on the command line). Say the number in the brief.
- Stop earlier when two consecutive turns change nothing, or when the same check fails twice after a fix. Failing checks that need new observations send the work back to Study, not to another build turn.
- A retry never resets the budget: keep the count with the project record and reset it only for a new request. Deciding what is left comes from what the project recorded, not from which button restarted the run.
- The builder may run the same checks during its own turn; a check whose inputs did not change is not rerun, and a failed round is never kept as the new baseline.

## 3. The two modes

| | Outside-only (default) | Deep |
|---|---|---|
| Evidence | What a visitor or user sees: screenshots, visible text, measured layout, colours, fonts, spacing, opened menus, pictures and words the person supplied | Adds reading code and files with static tools, pages' scripts, traces of a run |
| Builder duty | Build from the measured description | Produce a mechanics sheet first (every constant with its provenance), then build |
| Switch | A written decision by the person, per project, recorded on every capture and session record | Only for software the person owns or may examine; never to defeat DRM, logins or anti-cheat |
| Refusal | A tool outside the list returns a refusal with the reason; say that Deep is needed and stop | n/a |

Both are rules about what is offered, not an operating-system sandbox: the agent still acts with the person's rights, so keep logs and do not describe the mode as a wall. Never work around a refusal by reaching the same data another way (a different tool, the install folder, a cached copy).

Mode travels with data: a capture or session made in Deep is resumed only in Deep, and Deep-derived evidence never feeds an outside-only builder. Records of unknown mode count as Deep.

## 4. Allow-list as default deny

Keep a fixed list of capabilities allowed in outside-only mode (template: [clean-room-allowlist.md](../../assets/craft/clean-room-allowlist.md)). A new capability is Deep-only until someone adds it with a reason. This beats a deny-list because a forgotten tool fails closed.

## 5. Deep mode duties

Decompile or read before building, record constants with how you got them, and remember that a literal found in code proves presence, not use. Pair each rebuilt value with `measured:`, `observed:` or `estimated`, as in [behaviour-spec-and-provenance.md](../behaviour-spec-and-provenance.md). A game or other program rebuilt from a Deep study is for private use unless the owner allows more; say so in the project's credits note.

## 6. Mapping to this skill

Outside-only is "proceed, outside evidence only" at the gate, rung 0 limited to what is displayed. Deep is "proceed" with rungs 0 and 1 and the rest of the ladder per [effects-ladder-and-safe-execution.md](../effects-ladder-and-safe-execution.md). Handoff, matrix and report follow the main skill. Practical project mechanics (kinds, stacks, folders): [build-session-management.md](build-session-management.md).
