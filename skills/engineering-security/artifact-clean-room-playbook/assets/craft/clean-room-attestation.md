# Clean-room attestation

One page, completed by whoever ran each role, kept with the spec. It records facts, not a legal conclusion.

| Field | Entry |
|---|---|
| Target (name, version, hash) | (identity line) |
| Gate outcome and mode | (proceed, static only, outside-only; Deep or not) |
| Right to study | (basis) |
| Observer (who, when, tools and versions) | (names) |
| Builder (who, when) | (names) |
| Verifier (who, when) | (names) |
| Handoff contents | (list: spec, scrubbed ledger, licence table, parity skeleton) |
| Builder never had | (the artifact, its install folder, captures not in the handoff, decompiler output, GPL, LGPL or AGPL source of the original) |
| How that was enforced | (separate account or machine, tool allow-list, where the logs are kept) |
| Contamination check | (search for artifact-only strings and identifiers; match count; result) |
| Assets and fixtures | (provenance table link; brand, icons and fonts of the original not reused) |
| Dependencies | (licence check result: allowed, review, denied counts) |
| Exceptions | (any departure from the above, with reason) |

Statement: the builder wrote the rebuild from the spec and public documentation only; the exceptions above are complete. Signed: (names, date). This lowers risk and documents provenance; it is not a legal defence.
