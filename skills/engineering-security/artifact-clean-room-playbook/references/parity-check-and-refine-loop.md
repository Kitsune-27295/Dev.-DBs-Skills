# Parity Check and Refine Loop

Read at phase 7. Template: [parity-matrix-template.md](../assets/parity-matrix-template.md). Sources: [sources.md](sources.md) · Last verified 2026-11-30

Parity means: for the behaviours the spec lists, the rebuild produces the same measurable outputs as the reference under the same inputs. It never means "looks the same" or "feels right".

## 1. The check contract

1. A check has an id, a dimension, a reference measure (with ledger id), a rebuild measure, a tolerance and a result of **pass**, **fail** or **unknown**.
2. Numbers or exact comparisons decide. Prose, a summary from the builder or a visual impression never turns a check green.
3. If a comparison could not be measured (no instrument, no safe way to run the reference, timing too noisy) the result is `unknown` and the matrix says what would measure it. Unknown is reported, not rounded to pass.
4. Checks come from the spec and the observer's measures, written before the builder's first attempt, and are not edited after a failure except to correct a wrong reference measure, with a note and a ledger row.
5. Every round reruns the whole matrix, so regressions show.

## 2. Choosing dimensions

| Artifact kind | Dimensions to measure |
|---|---|
| Command line tool | Corpus of argument and stdin cases: stdout, stderr, exit code, files written; empty, huge and malformed inputs |
| File format reader or writer | Golden files in and out, round trip, rejection of corrupt files, size and ordering rules |
| Protocol or service client | Replay of captured exchanges against the rebuild's peer, state machine transitions, error replies |
| Web UI | Screens at three widths (390, 768, 1280 pixels), each menu or tab opened one at a time, text, element presence and measured boxes, accessibility tree |
| Desktop or mobile UI | Window or screen states with measured layout and text; keyboard paths |
| Game or simulation | Self-test against the mechanics sheet, replayed input recordings with state hashes, bounds and rates |
| Numeric or data transform | Fixed input corpora, tolerance per column, ordering and rounding rules |

Corpus items are observer captures: scrubbed, hashed, with provenance and licence rows, small enough to ship with the tests. Run browser and UI tests with `playwright-qa-orchestrator`; use `verification-loop` for the red-green discipline.

## 3. The refine loop

Per round:

1. The verifier lists failing checks with the numbers; the builder gets the list, not the artifact.
2. The builder changes the rebuild (never the checks) and states the cause it believes.
3. The verifier reruns everything and records failing before, change made, failing after, regressions.
4. Decide whether to continue.

Stop when any holds: all checks pass; three rounds are used; a round leaves the failing set unchanged; the same check failed twice after a fix; only `unknown` results and failures that need new observations remain. In the last case set `can refine` to no: another builder turn cannot help, so go back to the observer for a new measurement or report the residue.

A time limit applies to each round, and any process the checks start obeys it.

## 4. Honest status

- Never present partial or placeholder behaviour as success, and never report an unrun check as passed.
- Never delete, weaken or skip a check to get green. If a check is wrong, fix its reference and say so.
- A bug fix gets a check that fails without the fix; a crash fix adds the hostile input to the corpus.
- Report counts (passed, failed, unknown), the rounds used, why the loop stopped, and every unknown with what would measure it.

## 5. Interpreting a pass

A pass shows agreement on the measured dimensions only. It does not show equivalence on unmeasured inputs, internal states or timing. State that in the report, in these words if useful: "parity on N checks over corpus X; everything else unmeasured".

## 6. Environment and flakiness

Pin versions of the rebuild's toolchain and the viewport, locale, clock and seed the checks use. A flaky check is fixed or demoted to `unknown`; retrying until green is not a method. Tests must not write into the real configuration folder of the user.
