# Version comparison report

Fill one per comparison. Method: `references/rea/version-and-artifact-comparison.md`. Inventory numbers come from `python -I scripts/rea_version_diff_inventory.py OLD NEW --json`.

- Question: (what you want to know, for example "which build fixed the crash")
- Gate line: (right, purpose, effects allowed, outputs location)
- Old: (name, size, SHA-256, source: store, vendor, backup)
- New: (name, size, SHA-256, source)
- Same tools on both sides: (names and versions; settings)

## Inventory

| Group | Count | Notes |
|---|---|---|
| Unchanged (same digest) | | |
| Added | | |
| Removed | | |
| Changed (digest differs) | | |
| Rename candidates (same digest, new path) | | |
| Unknown (unhashed or size-only) | | |
| Ignored by rule | | (globs used, and why) |
| Skipped (links, unsafe names) | | |

## Changed members of interest

| Member | Tier of evidence | What differs (structure, exports, strings, body) | Ledger row | Candidate behaviour change |
|---|---|---|---|---|
| EXAMPLE: app/main.js | digest, then structure | new handler for `update:check` | F12 | adds an update check (candidate, static) |

Evidence tiers, strongest first: content digest, structural identity (exports, imports, manifest keys, source-map identity), name match. A name match alone is a lead.

## Function or member matching (native, managed, WASM)

- Pairing rule: (unique symbol, then identical bytes; relocations masked?)
- Paired: (n), unpaired old: (n), unpaired new: (n). Unpaired means unpaired, not removed or added.

## Behavioural confirmation (optional, needs a rung 2 request)

| Case | Old result | New result | Environment | Conclusion |
|---|---|---|---|---|

## Conclusions

- Established (observed): (list with ledger ids)
- Candidates (static only): (list)
- Unknown: (list, with what would resolve each)
- Not claimed: cause, intent, security impact unless the evidence shows them.
