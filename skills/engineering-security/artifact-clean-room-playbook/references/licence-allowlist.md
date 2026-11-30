# Licence Allowlist and Asset Provenance

Read before choosing dependencies, fonts, images or fixtures for a rebuild. Sources: [sources.md](sources.md) · Last verified 2026-11-30

Not legal advice: licences have conditions and jurisdictions differ; confirm with the owner or counsel when a product ships. For ecosystem mechanics (lockfiles, SBOM, scanners) see `software-supply-chain-security` and `dependency-management-and-versioning`; this file is only the policy a clean-room rebuild needs.

## 1. Allowlist for code linked into the rebuild

| Licence family | Verdict | Condition to keep |
|---|---|---|
| MIT, BSD-2, BSD-3, ISC, 0BSD, Zlib | Allowed | Keep the copyright and licence text in the distribution |
| Apache-2.0 | Allowed | Keep the licence and NOTICE; mark changes; patent grant terms apply |
| MIT OR Apache-2.0 (dual) | Allowed | Choose one and say which |
| Unlicense, CC0 | Allowed | None, but record the source |
| MPL-2.0 | Allowed with care | File-level copyleft: changes to those files stay open |
| LGPL | Review first | Dynamic linking and replaceability duties; avoid in static or closed builds |
| GPL, AGPL, SSPL, strong copyleft | Not linked into the rebuild | May be a separate program you only run, never embed or link |
| Source-available or non-commercial (BUSL, Elastic, CC BY-NC) | Not allowed | Not open source for this use |
| No licence file | Not allowed | All rights reserved by default |

A program you merely run as a separate process (a compiler, a converter) may have any licence, provided you do not ship it or its output under its terms. Dependencies of dependencies count: audit the resolved tree, not the top level.

## 2. Traps

- **A code licence is not a brand licence.** Names, logos, wordmarks and app icons of a project are usually excluded from its code licence and limited by trademark terms; never reuse them.
- **Assets differ from code.** Fonts (SIL OFL allows bundling with conditions, but not selling the font alone), icon sets, sounds, art, sample data and models each have their own licence.
- **Vendored and patched copies keep their own licence** and should carry a change note and the original licence text.
- **Test fixtures need provenance**: a screenshot or sample file from the artifact is the artifact's expression, not yours.
- **"Free to use" is not "free to copy".** Public availability, a README line or a forum post grants nothing by itself.
- **Model weights and datasets** have usage terms that can forbid your use.
- **Dual licences**: record the choice. **Copied snippets**: a short snippet from a permissive project still needs its notice.
- **Generated code** from an assistant has no guaranteed provenance: keep the spec as the origin record and review for verbatim matches.

## 3. Provenance table

One row per asset, fixture, vendored copy or dataset, committed in the same change that adds it.

| Item | Author | Source | Licence | How made or obtained | Date | Notes |
|---|---|---|---|---|---|---|
| icon-set | (name) | (URL or "own work") | ISC | downloaded, unmodified | 2026-11-30 | notice file kept |
| sample-input-1 | own | measured from the reference, capture id | n/a (own measurement) | observer run, scrubbed | 2026-11-30 | contains no original text |

Rows with an empty licence or an unknown source fail review. Every row is data you can check; there is no script for this table because its columns vary by project, but `secret_path_scan.py` should run over the folder that holds it.

## 4. Copyleft and the clean room

A GPL-licensed original does not make a clean-room rebuild GPL; copying its code would. That is why the builder never sees the original code: the allowed outcome is a rebuild under your own licence, describing the same behaviour. If you decide to reuse code instead, the licence of that code governs the whole result, and the clean-room route is not the one you are on.

## 5. Allowlist as a gate

Record the allowlist in the project (a licence checker config in CI, a table in the repository) and run it on every dependency change. A new licence family is added only by a deliberate, recorded decision, never by a build failing and someone silencing it.
