# Pitfall Index: Naming, Layers, Routing and Engines

Read when a plan crosses layers, picks a transport or backend, moves addresses between engines, or lays out a screen. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

Hub: [pitfall-index.md](pitfall-index.md). State and secrets: [pitfall-index-design-and-state.md](pitfall-index-design-and-state.md).

## Naming, layers, routing and engines

| Class and symptom | Cause | Fix |
|---|---|---|
| Tool ids with dots rejected by clients | Contract fixed before checking | Check external constraints first (letters, digits, underscore, hyphen) |
| A tool planned in a layer that cannot reach what it needs | Layer ownership | Check which crate owns the call; add a registration path |
| An event queue drained mid-run | A step cleared it to "start fresh" | Only the owner of results drains; steps tag events |
| Preflight checked a different transport | Selection duplicated | Share selection between preflight and execution |
| A config route ignored by the installed version; a side door to a service the main path avoided | Version differences; one command lacked the flag | Confirm a live run reached the server; give every call to a program the same flag |
| "Can it start here?" used for "is it a program?" | One check answered two questions | Separate predicates; test other systems' files |
| Request keywords honoured on some paths; a default given as an order | Brief ambiguity | The person's words come first; run the real flow |
| Several ways to build the engine | Each entry made its own | One builder function per app |
| A best-effort step hid its errors; created the folder another tool must create | `.is_ok()` swallowed | Say why a step failed; create a parent only right before its tool |
| Two engines, two address spaces | Image bases differ | Move addresses by base and label which space |
| Installer downloaded what was there | Found only on PATH | Search known roots; reuse a found copy |
| A strict tool sent an AI to write its own | One file per call; no folder creation | Tools make what they can and take sets; read transcripts for tools given up on |
| An option that offered nothing new | No sentence on what it adds | Write one sentence first; measure on real data |
| Analysis found nothing because it never saw the code (a jump-table bound read from reachability) | The fix leaned on the thing it was fixing | Ask whether the fixed thing is why the analysis found nothing; test on a real program, not one built for the test |
| A helper script for an analysis tool refused to load | A helper named like a reserved method; hidden folders in project paths | Compile helpers against the tool's libraries before a live run; use plain temp prefixes |

## GUI layout lessons (summary)

Measure in frames, not on faith: a size used a frame late flickers (re-layout when it changes); siblings are sized together; library defaults (scroll fades, minimum heights, thin bars) are checked in both themes; long content belongs inside the scroll area; a close button on something unrecoverable is a delete; nested scroll areas get their own space; test the smallest window at the largest zoom and render frames to look.
