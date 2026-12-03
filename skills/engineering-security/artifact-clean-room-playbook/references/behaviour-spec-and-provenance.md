# Behaviour Spec and Provenance

Read at phase 4. Template: [spec-template.md](../assets/spec-template.md); ledger: [ledger-template.md](../assets/ledger-template.md). Sources: [sources.md](sources.md) · Last verified 2026-11-30

A behaviour spec is the only thing that crosses from the person who studied the artifact to the person who rebuilds it. It must be complete enough to build from and clean enough that copying cannot have happened.

## 1. Three documents, one spec

| Document | Holds | Checked by |
|---|---|---|
| Findings ledger | Every claim with class, evidence pointer, tool, coverage, confidence | `ledger_lint.py` |
| Unknowns ledger | Questions with status answered, partial or unresolved and what would resolve them | `ledger_lint.py` |
| Behaviour spec | Behaviours, values with provenance, interfaces, unknowns, out-of-bounds list | `provenance_check.py` |

Class meanings are the ones used across this pack (see `dependency-supply-chain`): **Observation** read directly, **Inference** reasoned from named Observations, **Gap** not established. The spec adds the rule that an Inference never becomes a fact by being cited.

## 2. Writing a behaviour entry

State it as given, when, then: the input or state, the trigger, the visible output and effect. Include error and empty cases that you observed or that the interface contract requires. Describe what a user or a peer program sees, not how the artifact arranges its insides: structure, function boundaries, internal names and algorithms copied in prose are copying by paraphrase.

Rules of thumb:

- Use your own names for concepts; if the outside world sees a name (a command flag, a file field, a message type), it may appear because the rebuild must match it, and it is an interface fact with provenance.
- One behaviour, one entry, one measurable acceptance: the parity matrix will test it.
- Where two readings of a behaviour fit the observations, write both and list the question; do not choose silently.
- Never paste a listing, pseudocode, a decompiler name (`FUN_...`, `sub_...`) or long code block. `provenance_check.py` warns on both.

## 3. Value rows and provenance

Every number, limit, constant, colour, timing, string format or enum goes in a row: name, group, value, unit, provenance, class, note.

| Provenance | Meaning | Class it allows |
|---|---|---|
| `observed:ID` | Seen directly, ledger row ID | Observation |
| `measured:ID` | Measured with an instrument, ledger row ID, tolerance in the note | Observation |
| `documented:REF` | Stated in a public manual, standard or vendor page you name | Observation |
| `estimated` | Reasoned or sampled; say how in the note | Inference |
| `unknown` | Nobody knows yet; the value cell stays empty or `?` | Gap |

Literal presence does not prove use: a constant found in the binary may be dead data, a default overridden elsewhere, or a library artifact. Mark such values `estimated` until a run or a second observation shows they matter. A value with no provenance is a defect, not a draft.

## 4. Unknowns

Keep a short list at the end of the spec and mirror it in the unknowns ledger. For each: the question, the rows that bear on it, what would resolve it and who must authorize that. Builders implement the safest documented behaviour for an unknown and mark the choice so parity can later test it. An unknown scoped to one dimension (timing) does not block the others (output format).

## 5. Provenance of assets and fixtures

Every fixture, sample file, picture, font, sound or dataset used in the rebuild or its tests gets one row: name, author, source, licence, how it was made, date. Fixtures derived from the artifact's outputs are measurements: record the capture id and keep only what the spec needs. Assets of the original (icons, logos, art, music, fonts, text) are never reused; see [licence-allowlist.md](licence-allowlist.md).

## 6. Checks before handoff

1. `ledger_lint.py LEDGER.md` clean; no placeholder cells.
2. `provenance_check.py SPEC.md --ledger LEDGER.md` clean; warnings reviewed.
3. `secret_path_scan.py` over the handoff folder clean.
4. A read-through by someone who has not seen the artifact: can they build every behaviour? Their questions become spec changes, not private explanations.

## 7. Mechanics sheets (games and simulations)

For games and simulators keep a sheet of values (speeds, costs, timers, probabilities), each with a source or an `estimated` flag, and a self-test the rebuild can run against that sheet. Be explicit that agreement on the sheet shows the rebuild follows the spec, not that it matches the original in play.
