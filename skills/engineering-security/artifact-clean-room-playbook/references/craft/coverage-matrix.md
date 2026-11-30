# Coverage Matrix: Every Studied Feature Row

Read to find where a feature of the studied tool is covered, or why it is not. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

One row per feature id (CRF-001 to CRF-212; 154 rows). Rows from CRF-090 onward are in [coverage-matrix-rows-090-212.md](coverage-matrix-rows-090-212.md). Status S: **C** covered, **P** partly covered (the rest is excluded or method only, see notes), **X** excluded. Totals: C 140, P 13, X 1.

## Keys (files are in this folder unless stated)

MOD modes-clean-room-vs-deep · BLD build-session-management · EVI evidence-and-memory-protocol · CLM claim-dedupe-honest-report · GIT git-chain-safety-pitfalls (row number) · GAT gates-scans-and-parity · TST testing-and-contribution-standards · LEG legal-and-safety · TFM tool-family-method-map (row id) · INT interfaces-backends-and-plugins · FMT formats-docs-release-examples · PIT pitfall-index (tests) with -L limits-and-parsers, -B building-and-runtime, -D design-and-state, -R design-and-routing, -A agent-tooling. A number after a key is the section. Scripts: PM craft_parity_matrix, CL craft_claim_ledger, GC craft_git_chain_check (rule id), LC craft_licence_allowlist_check, SP secret_path_scan (existing). AS = assets/craft/ (notes = investigation-notes, recipes = workflow-recipes, allowlist, attestation, chain-checklist).

## Notes on P and X rows

- 006: the screens themselves are GUI-only and excluded; the principle (one engine, many views, headless parity) is covered.
- 015: queue defaults and the saved-request file format are product settings, excluded; the method is covered.
- 043, 119: the external claims and pull-request standards were not in the snapshot; the rules are rebuilt from the visible rule lines.
- 054, 055: repository-specific library layout and language code policy are not reproduced; the principle (follow the target repository's policy) is.
- 091, 099: the product's aggregate command and its ICO builder and wasm build are engine-internal and brand assets; excluded.
- 123: toolkit-specific theme and component rules are GUI-only; tokens and measurement practice are covered.
- 143, 187, 201, 207: packaging specifics, example plugin sources and product schemas are engine-internal; the contract or rule is covered.
- 203: icons, fonts and credits files are brand and third-party assets; never reused, and nothing is copied.
- Method only (no helper, cannot be honest): reading CI results and PR state (needs network and a host CLI), merge-result testing (needs the project's suite), real screenshot capture and pixel comparison, forbidden-file and secret-named-variable scans beyond SP, ecosystem licence scanners.

## Rows CRF-001 to CRF-078

| ID | S | Where |
|---|---|---|
| CRF-001 | C | MOD 1 |
| CRF-002 | C | MOD 2 |
| CRF-003 | C | MOD 3, 4; AS allowlist |
| CRF-004 | C | MOD 3, 5 |
| CRF-005 | C | MOD 4; AS allowlist |
| CRF-006 | P | BLD 6 |
| CRF-007 | C | BLD 1 |
| CRF-008 | C | BLD 2 |
| CRF-009 | C | BLD 2 |
| CRF-010 | C | BLD 3; AS notes |
| CRF-011 | C | BLD 3 |
| CRF-012 | C | BLD 4 |
| CRF-013 | C | BLD 4 |
| CRF-014 | C | MOD 2 |
| CRF-015 | P | BLD 5 |
| CRF-016 | C | BLD 5 |
| CRF-017 | C | BLD 5 |
| CRF-018 | C | BLD 5; EVI 5 |
| CRF-020 | C | EVI 1 |
| CRF-021 | C | EVI 2 |
| CRF-022 | C | EVI 3 |
| CRF-023 | C | EVI 4 |
| CRF-024 | C | EVI 5; AS notes |
| CRF-025 | C | EVI 6 |
| CRF-026 | C | EVI 7 |
| CRF-027 | C | EVI 8 |
| CRF-028 | C | EVI 9; AS report, honest-report |
| CRF-029 | C | EVI 10; per-target-playbooks |
| CRF-030 | C | INT 3 |
| CRF-031 | C | INT 4 |
| CRF-040 | C | CLM 1 |
| CRF-041 | C | CLM 2 |
| CRF-042 | C | CLM 3 |
| CRF-043 | P | CLM 4; SC CL; AS claim-ticket |
| CRF-044 | C | CLM 4; GIT 10 |
| CRF-045 | C | CLM 5 |
| CRF-046 | C | CLM 6; SC CL; AS honest-report |
| CRF-047 | C | CLM 7 |
| CRF-048 | C | CLM 3 |
| CRF-049 | C | CLM 8 |
| CRF-050 | C | CLM 4, 5 |
| CRF-051 | C | CLM 9 |
| CRF-052 | C | CLM 8; INT 3 |
| CRF-053 | C | CLM 8 |
| CRF-054 | P | CLM 8 |
| CRF-055 | P | CLM 8 |
| CRF-060 | C | GIT 1; AS chain-checklist |
| CRF-061 | C | GIT 2; SC GC G001 G011; AS chain-checklist |
| CRF-062 | C | GIT 3; AS chain-checklist |
| CRF-063 | C | GIT 4; SC GC G012; AS chain-checklist |
| CRF-064 | C | GIT 5; AS chain-checklist |
| CRF-065 | C | GIT 6; AS chain-checklist |
| CRF-066 | C | GIT 7; AS chain-checklist |
| CRF-067 | C | GIT 8; SC GC G015; AS chain-checklist |
| CRF-068 | C | GIT 9; SC GC G009; AS chain-checklist |
| CRF-069 | C | GIT 10; AS chain-checklist |
| CRF-070 | C | GIT 11; AS chain-checklist |
| CRF-071 | C | GIT 12; SC GC G013; AS chain-checklist |
| CRF-072 | C | GIT 13; AS chain-checklist |
| CRF-073 | C | GIT 14; SC GC G010; AS chain-checklist |
| CRF-074 | C | GIT 15; SC GC G007; AS chain-checklist |
| CRF-075 | C | GIT 16; AS chain-checklist |
| CRF-076 | C | GIT 17; AS chain-checklist |
| CRF-077 | C | GIT 18; AS chain-checklist |
| CRF-078 | C | GIT 19; SC GC G014; AS chain-checklist |
