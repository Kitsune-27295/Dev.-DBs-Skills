# Evidence bundle index

Fill one per investigation. It indexes the exported evidence (an engine export, or the ledger and files you kept by hand) so a reader can trust, re-check and age it. Check an engine export with `python -I scripts/rea_evidence_bundle_lint.py BUNDLE.json --privacy`; check the human ledger with `python -I scripts/ledger_lint.py LEDGER.md`.

- Investigation: (one line: the question)
- Gate line: (right, purpose, effects allowed, outputs location, outcome)
- Created / last updated: (date)
- Target identity: (name, size, SHA-256, format, architecture)
- Engine and providers: (name and exact version of each; non-default settings; tool-family scope)

## Files

| File | What it is | SHA-256 | Private data? | Who may see it |
|---|---|---|---|---|
| EXAMPLE: evidence.json | engine export, format 2 | (hash) | possible: strings, paths | investigator only |
| EXAMPLE: ledger.md | findings ledger | (hash) | scrubbed | team |

## Records of note

| Record id | Operation | Authority | Confidence | Coverage and limits | Used by (ledger row or question) |
|---|---|---|---|---|---|
| EXAMPLE: ev_0123... | inspect_artifact | shipped-artifact | observed | complete inventory, 1,204 members | F1, Q1 |

Authority values: shipped-artifact, controlled-replay, historical-reference, external-service, analyst-inference. Confidence: observed, derived, inferred. (Names from public docs; verify against a real export.)

## Open unknowns

| Q | Question | Status | What would resolve it | Lowest rung that can |
|---|---|---|---|---|
| EXAMPLE: U1 | Is the update URL fixed? | open | a rung 2 run on a disposable VM | 2 |

## Retention and handoff

- Exported before the engine session was closed: (yes or no, path)
- Identifiers valid only for one connection: (re-import or redo after a restart)
- Scrub check: `secret_path_scan.py` run on (paths), result (clean or findings by rule id)
- Not included on purpose: (raw captures, extracted code, credentials)
