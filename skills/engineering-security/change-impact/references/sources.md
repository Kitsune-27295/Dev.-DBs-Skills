# Sources: Change Impact

Last verified 2026-12-01.

## Origin

- The idea (prove the impact surface before editing, reconcile it with the diff afterwards) comes from a catalogue entry in an MIT-licensed third-party agent-skills collection, read only through a short internal summary (a "ficha"). No third-party text, list or example was copied; wording, tables and the worked example are original.
- Neighbor skills read in this pack: `parallel-change-expand-contract` (rollout phases), `verification-loop` (acceptance evidence), `adr-architecture` and `arc42-api-contracts-architecture` (linked for decisions and contracts).

## Licence

Original text. The inspiring source is MIT; nothing of it is reproduced.

## Baseline gaps (admission)

Desk baseline, **not a measured run** (re-run with fresh contexts before release):

1. "Blast radius of this API change?": typically a list of plausible affected modules inferred from names and layout, no search evidence, no `unverified` marking, external consumers not mentioned.
2. "Review this migration plan: can it be rolled back?": typically comments on SQL syntax and ordering, a generic "take a backup" line; rarely demands a compatibility window or a list of irreversible effects, and does not treat their absence as a blocker.
3. "Did the implementation stay in scope?": typically summarizes the diff; does not compare against a surface written earlier, does not check synced docs or test evidence per item.

Admission check: `parallel-change-expand-contract` owns phased rollout and `verification-loop` owns acceptance evidence for one change; neither produces an evidence-based surface or the before/after reconciliation. Overlap is limited to the rollback and compatibility vocabulary, which this skill links instead of repeating.

## Claims not adopted

- Any numeric risk score or severity formula: none is stated; verdicts are proven, unverified or blocker.
- Tooling-specific commands: left to the repository's own search and type checker.
- Automatic generation of ADRs or contracts: out of scope, linked.

## Reading limits

Only the short summary of the original entry was read, not the original skill. No script is shipped.
