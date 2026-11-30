# Parity matrix: (rebuild name) against (reference)

The verifier owns this file. A check decides by a number, a byte comparison or a fixed assertion, never by a description. Anything that could not be measured is `unknown`, never `pass`. Reference measures come from the observer's scrubbed captures, each with a ledger id.

- Spec version: (hash or tag)
- Rebuild version: (commit)
- Round limit: 3. Stop early when a round leaves the failing set unchanged, or the same check fails twice after a fix.

## Checks

| Check | Dimension | Reference measure | Rebuild measure | Tolerance | Result | Round | Note |
|---|---|---|---|---|---|---|---|
| P1 | EXAMPLE: output of sample 1 | 214 bytes, sha256 prefix 9f2c | 214 bytes, sha256 prefix 9f2c | exact | pass | 1 | observed:F1 |
| P2 | EXAMPLE: layout at 390 px width | header height 64 px | header height 71 px | plus or minus 2 px | fail | 1 | builder asked to fix |
| P3 | EXAMPLE: timing under load | not measured | not measured | - | unknown | 1 | needs a rung 2 run |

Result is `pass`, `fail` or `unknown`. Dimensions to consider: output corpus, file round trip, protocol replay, screens at several widths and opened states, numeric tolerances, error and empty cases.

## Rounds

| Round | Failing before | Change made | Failing after | Regressions | Continue |
|---|---|---|---|---|---|
| 1 | P2 | (what changed in the rebuild) | P2 | none | yes, cause differs |

Stop reasons: all checks pass; only unknown and unfixable failures remain (set can_refine to no); round limit reached; no change in the failing set; same check failed twice.

## Summary

Passed N, failed N, unknown N. List every unknown with what would measure it. Never state parity beyond what the passed checks cover.
