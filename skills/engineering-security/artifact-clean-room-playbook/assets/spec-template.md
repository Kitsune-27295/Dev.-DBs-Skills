# Behaviour spec: (target name and version)

Written by the observer. The builder reads this file and the scrubbed ledger and nothing else. Keep behaviour here, never code, decompiler names or pasted listings. Check with `python -I scripts/provenance_check.py SPEC.md --ledger LEDGER.md`.

- Target identity: (line from `artifact_fingerprint.py`)
- Gate outcome: (proceed, with rebuild allowed)
- Observer and date: (who, when)
- Rebuild goal: (what the rebuild must do and for whom)

## 1. Behaviours

One entry per externally visible behaviour. Use neutral names of your own, not the artifact's internal names.

- **B1 EXAMPLE: report totals.** Given a file with three records, when the user runs the summary command, then it prints one line per record and a total line, exit code 0. Provenance: observed:F1. Class: Observation.
- **B2 EXAMPLE: empty input.** Given an empty file, then it prints a total of zero. Provenance: estimated. Class: Inference. Verify in the parity matrix.

## 2. Values

Every number, constant, limit and format detail is one row. Provenance is `observed:ID`, `measured:ID`, `documented:REF`, `estimated` or `unknown`. A value whose provenance is `unknown` leaves the Value cell empty or `?`.

| Name | Group | Value | Unit | Provenance | Class | Note |
|---|---|---|---|---|---|---|
| line_width | output | 80 | chars | observed:F1 | Observation | EXAMPLE: widest line in the sample |
| retry_limit | network | 3 | attempts | estimated | Inference | EXAMPLE: seen twice, not proven |
| timeout | network | ? | s | unknown | Gap | EXAMPLE: needs a rung 2 run |

## 3. Interfaces and formats

Command lines, file layouts, message shapes as the outside world sees them, with one worked sample per format (invented or measured, never pasted from the artifact's own resources).

## 4. Unknowns

List each open question and what would resolve it; link the ledger question ids. The builder must not guess these: it implements the safest documented behaviour and marks the choice.

## 5. Out of bounds for the builder

No reading or running the artifact, its installer, its install folder or its resources. No reuse of its names, text, icons, fonts or sounds. Ask the observer through a change request.

## 6. Change requests

| N | From | Question or defect | Answer | Spec rows changed |
|---|---|---|---|---|
| 1 | builder | EXAMPLE: is the total line right-aligned? | observer measured it, see F4 | line_width |
