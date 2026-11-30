# Scripts and Assets Index

Read when you need to know which helper script or template fits a phase, or how to run them. Sources: [sources.md](sources.md) · Last verified 2026-11-30

## 1. Running the scripts

Read-only, Python standard library (the chain check also calls the `git` program). Run, do not read: use `python -I scripts/NAME.py --help`. Each has `--json`, exits 0 clean, 1 findings, 2 usage error, and never executes, imports or extracts the artifact it is given. Tests:

```
python -B -I scripts/test_scripts.py
python -B -I scripts/tests_rea/test_rea_scripts.py
python -B -I scripts/tests_craft/test_craft_scripts.py
```

## 2. Scripts by phase

| Script (scripts/) | Phase | Use |
|---|---|---|
| `artifact_fingerprint.py` | 2 | Hashes, format, architecture, entropy, archive summary |
| `archive_inventory.py` | 2, 3 | Member listing with zip-slip, link, encryption and size-bomb flags |
| `ledger_lint.py` | 3, 8 | Classes, evidence, search boundaries, open questions |
| `provenance_check.py` | 4 | Spec values lacking provenance, inference promoted to fact, pasted code |
| `exposure_checks.py` | own build | Fixed-id release-exposure checks |
| `secret_path_scan.py` | 8 | Home paths and token shapes; matched bytes never printed |
| `rea_string_triage.py` | 3 | Printable strings sorted into leads (URLs, hosts, paths, keys) |
| `rea_sourcemap_inspect.py` | 3 | Source map v3 summary and one position lookup |
| `rea_apk_manifest_summary.py` | 3 | APK manifest fields and member list, nothing extracted |
| `rea_macho_header_summary.py` | 3 | Mach-O slices, platform, UUID, load commands |
| `rea_version_diff_inventory.py` | 3 | Two versions compared by member path, size and SHA-256 |
| `rea_evidence_bundle_lint.py` | 3, 8 | Structure and privacy check of an exported evidence bundle |
| `rea_obligation_ledger_lint.py` | 7 | No obligation closed on thin proof |
| `craft_parity_matrix.py` | 7 | Reference versus rebuild: pass, fail or unknown per check; round cap |
| `craft_claim_ledger.py` | 6, 8 | Work-claim registry and completion-report lint |
| `craft_git_chain_check.py` | 6, 8 | Branch, remote and tested-commit checks before commit, push or merge |
| `craft_licence_allowlist_check.py` | 6 | SPDX expressions against an allow-list policy |

## 3. Assets

| Folder | Templates |
|---|---|
| `assets/` | spec, ledger, report, parity matrix |
| `assets/rea/` | evidence-bundle index, reconstruction obligation ledger, version comparison report, per-target quick checklist, bounded capture plan, CI static check |
| `assets/craft/` | claim ticket, honest report, parity matrix with example inputs, chain-safety checklist, clean-room attestation, clean-room allow-list and licence-list example, investigation notes, workflow recipes |

Copy a template into your own report folder and delete its example rows; never edit the originals. Every template keeps the Observation, Inference, Gap vocabulary of [assets/ledger-template.md](../assets/ledger-template.md).
