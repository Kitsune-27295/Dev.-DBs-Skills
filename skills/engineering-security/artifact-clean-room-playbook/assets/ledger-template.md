# Findings ledger

Delete the example rows and keep the header lines. Check with `python -I scripts/ledger_lint.py LEDGER.md`.

- Target identity: (paste the line printed by `artifact_fingerprint.py`)
- Gate: (right, purpose, effects allowed, where outputs live, outcome: proceed, static only, study only)
- Tools and versions used: (name and exact version of each)

Classes: **Observation** is read directly (evidence = path, offset, command and its output). **Inference** is reasoned (evidence = `basis:` followed by row ids, at least one an Observation). **Gap** is not established (Coverage and limits must say `resolve:` and what would close it). An absence claim needs `scope:` or `searched:` in Coverage and limits. Confidence: High, Medium, Low, Unknown.

## Findings

| ID | Claim | Class | Evidence | Tool and version | Coverage and limits | Confidence |
|---|---|---|---|---|---|---|
| F1 | EXAMPLE: the installer imports a network library | Observation | imports table, entry 14 | objdump 2.42 | scope: main executable only | High |
| F2 | EXAMPLE: it probably checks for updates | Inference | basis: F1 | - | scope: static reading, no run | Medium |
| F3 | EXAMPLE: the update URL is chosen at run time | Gap | - | - | resolve: observe one run in a disposable machine (rung 2) | Unknown |

## Questions

| Q | Question | Status | Rows | Needed to resolve |
|---|---|---|---|---|
| Q1 | EXAMPLE: does it contact the network? | partial | F1, F2, F3 | a rung 2 run with a network policy |

Status is `answered`, `partial` or `unresolved`. An answered question rests on at least one Observation and on no Gap.
