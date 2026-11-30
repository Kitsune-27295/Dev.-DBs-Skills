# Honest completion report

Write it from the table below, not from memory of the chat. Check it with `python -I scripts/craft_claim_ledger.py report REPORT.md`. Delete the example rows.

## Status

State exactly one: Implemented, Validated, Partially validated, Blocked. Never promote. Vocabulary for single capabilities: Verified (ran on real input), Partial (runs, incomplete in a known way), Fixed (was broken, repaired and rechecked), Unverified (written, not runnable here), New (added, only unit-tested).

## What ran

| Check | Status | Command | Result |
|---|---|---|---|
| EXAMPLE lint | passed | `ruff check .` | exit 0, 0 findings |
| EXAMPLE unit tests | failed | `pytest -q` | 2 failed in module x; also fail on the default branch, run linked |
| EXAMPLE device test | not-run | - | no device available here |
| EXAMPLE live site check | unverified | - | needs the owner's sign-in; asked, not granted |

Passed 1, failed 1, not run 2.

## What this does not show

- (Caps and truncation: how many items were examined, how many exist, which list was cut.)
- (Environments not tried; versions not matched to the report that named them.)
- (Anything inferred rather than observed.)

## Next step and authority

(One action, and who may approve it.)
