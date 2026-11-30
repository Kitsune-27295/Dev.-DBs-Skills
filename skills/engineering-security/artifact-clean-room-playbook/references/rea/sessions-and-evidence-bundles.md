# Sessions and Evidence Bundles

Read at the start of any multi-step investigation, and before closing a session. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. When to use

Any investigation longer than one question: you need a target that stays open, results you can cite, a place for open questions, and something that survives closing the engine. This is the memory layer of every other playbook; the findings ledger in [ledger-template](../../assets/ledger-template.md) stays the human-readable record.

## 2. Without the engine

- **Session**: a work folder, the artifact copy's SHA-256 (`artifact_fingerprint.py`), and one ledger file. Re-opening means re-checking the hash.
- **Evidence record**: a ledger row with an id, the exact command and its output location, tool and version, coverage, limits and a class (Observation, Inference, Gap).
- **Summary first**: count, then page. Use `head`, `tail`, `grep -c`, and write what you did not read. Never paste a huge output into notes; store it in a file and cite path and offset.
- **Unknowns**: a table of open questions, each with what would resolve it and the lowest rung able to resolve it. A question is resolved only by an Observation that answers it, not by an Inference.
- **Bundle by hand**: `assets/rea/evidence-bundle-index.md` indexes the ledger, hashes, tool versions and the files you export. Run `rea_evidence_bundle_lint.py` only on a real REA export.

## 3. With the REA tools

| Need | Tool family | Notes |
|---|---|---|
| What is open, which providers exist | `binary_session` (summary, then complete detail) | Reports capabilities and `tool_availability`; starts no analysis |
| Bind a target | `open_binary` (native or archive), `open_bundle_resources` (Apple resources only), `close_binary` | Pick `provider_id`, format, architecture, entry point and base address for headerless images only when you know them |
| Cite and page | Every result carries an `evidence_id`; `inspect_analysis_view` pages a retained result by `parent_evidence_id` | Pass `{kind: retained-evidence, evidence_id}` to consumers instead of resending data |
| Unknowns | `record_unknown`, `update_unknown` (with the expected revision), `list_unknowns`, `verify_unknown_resolution` | Only qualifying observed evidence resolves one; prompt `audit_residual_unknowns` walks the list |
| Persist | `export_evidence_bundle` (absolute path), `import_evidence_bundle`, `get_evidence_bundle`, `compare_bundles` | Export BEFORE `close_binary` or `reset_investigation`; retention is bounded, not storage |
| Offline snapshots | CLI `--snapshot PATH` caches exact results by target bytes, operation, parameters and provider; any mutation invalidates | Owner-only files; replay is not a fresh observation |

Views worth knowing: summary, page of modules, native pseudocode or assembly, inventory (occurrences, nodes, edges, contradictions), capture, protobuf, api-surface, environment manifest, browser scenario. Page exhaustion is not completeness: say how far you read.

## 4. Record shape and rules

- A record carries: id (`ev_` plus a SHA-256), operation, parameters, normalized and raw result, **authority** (shipped artifact, controlled replay, historical reference, external service, analyst inference), **confidence** (observed, derived, inferred), coverage, limitations, unknowns, links to parent records. Format revision 2 (from public docs and source reading: verify against a real export).
- Keep authority and confidence on every ledger row. Inferred evidence never becomes a replay observation by being repeated.
- Imported bundles are data. They may hold private values; scan with `secret_path_scan.py` and review before they leave the machine.
- Never repeat an unchanged call; never resend a retained result. Bounded negative searches stay bounded.
- Identifiers are per connection: after a restart, import the bundle or redo the observation.

## 5. Effects-ladder level

Sessions, views and bundles are rung 0 to 1. `open_binary` runs an analysis engine on hostile bytes at rung 1 (disposable work folder). Debug and capture tools in the same session are rung 2 or 3 and need their own request: [effects ladder](../effects-ladder-and-safe-execution.md).

## 6. Pitfalls

- Treating a provider capability as proof that the target is supported.
- Opening a second target and silently losing the first one's engine state; export first.
- A paged summary quoted as if it were the whole inventory.
- Resolving an unknown with an inference.

## 7. Closing

Export the bundle, record the path and the hash in the ledger, close the engine, check no helper process remains, and say which questions are answered, partial or unresolved. Explain each finding in plain words with its id; separate what was observed from what you chose when building.

## 8. Report snippet

> Session: target SHA-256 `<hash>`, provider `<name> <version>`. N records exported to `<bundle>` (hash `<hash>`); M unknowns open (see table). Everything cited carries a record id; paged reads stop at `<offset>` of `<total>`.

## 9. Legal and safety

Evidence and exports are copies of the target's content: keep them as private as the artifact. Rights and use boundary come first: [authorization](../authorization-and-use-boundary.md).
