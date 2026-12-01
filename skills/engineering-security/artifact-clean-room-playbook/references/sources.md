# Sources: Artifact Clean-Room Playbook

Last verified 2026-11-30.

## Credits and licences

| Source | Licence | Status | What it contributed |
|---|---|---|---|
| REA (Reverse Engineer Anything), skill, docs, safety and disclaimer text | MIT, copyright 2026 morluto | Read locally 2026-11-30 from an extracted snapshot with no commit id; nothing executed | Ideas only: authorization and allowed-purpose stance, observation-inference-unknown discipline, finding and unknown ledgers, summary-first reading, routing by target type, the static-to-runtime effects idea, the release-exposure check list with four statuses and no grade, fail-closed rule, untrusted target content |
| craft-anything (ArtCraft), README, agent rules, tool docs, pitfalls notes | MIT OR Apache-2.0 (dual) | Read locally 2026-11-30 from an extracted snapshot; early alpha; nothing executed | Ideas only: clean-room observer and builder split, spec with a source or an estimated flag per value, study-build-check-refine loop with numeric checks and a bounded round count, unknowns for unmeasurable comparisons, asset provenance and licence allowlist, honest status rules |
| REA further docs: evidence record and bundle format, failure kinds and recovery ladder, setup and configuration docs, per-format guides, MCP prompts | MIT, as above | Read locally 2026-11-30, same snapshot (format and setup docs by section); nothing executed | Ideas only: record shape with authority and coverage, failure kinds and recovery order, readiness per task, tool-family scoping, bundle privacy review |
| craft-anything agent rules synced from the `storytold/craft-contrib` standards (clean-room, licences, testing, contribution, git and PR chain rules) | Licence not stated in the snapshot | Read locally 2026-11-30 as synced copies in the snapshot; no upstream read | Ideas only, as no licence is stated: rules restated in new words under `references/craft/` and `scripts/craft_*.py`; no wording reproduced |
| SPDX licence expression syntax (SPDX specification) | Text not copied | Public documentation, from knowledge | Grammar used by `craft_licence_allowlist_check.py` (identifiers, `AND`, `OR`, `WITH`, `+`, parentheses); confirm against the current specification |
| RFC 4647 (matching of language tags) | Text not copied | Public documentation, from knowledge | Lookup and filtering as distinct matching schemes, for rebuilds that must match a language by rule, not by name |
| This pack's `oss-deep-audit`, `security-audit`, `dependency-supply-chain`, `ops-safety`, `skill-creation-workflow` | Same repository | Read locally | Ownership boundaries and the Observation, Inference, Gap vocabulary |

No text, code, schema, prompt, icon or template from either source is copied. Wording, structure, scripts, rule ids and templates here are original. Because only ideas and methods are used, no notice text is reproduced; the credit above is courtesy and provenance. If text from either project is ever copied, the MIT notice (and for craft-anything the chosen MIT or Apache-2.0 terms) must travel with it.

## Exclusions and third-party terms

- **Brand and assets of craft-anything are not reused.** The ArtCraft name, wordmark, logos and the application icon are outside its open-source licence; the fonts, icon set and vendored copies it ships keep their own licences (SIL OFL or UFL fonts, ISC icons, Apache-2.0 patched graphics libraries). None of them is used here.
- **REA licence covers REA-authored material only.** Third-party components in its tree keep their own terms, several copyleft (GPL, LGPL, a language runtime with an exception). REA's analysis engines are bring-your-own and are not bundled or required by this skill. REA grants no rights to proprietary tools (IDA, Hex-Rays, Hopper, JEB).
- **REA's disclaimer is not a licence term**, but its stated allowed and refused purposes are the model for the gate in this skill, rewritten.
- **Engine and tool terms** (disassemblers, decompilers, instrumentation, debuggers, capture tools) are the user's responsibility; this skill names classes of tools and a few commodity command-line examples, and ships none.

## Reading limits

- Both sources were read as extracted snapshots; neither was run. REA's many per-format guides were sampled by headings, not read in full; craft-anything's long pitfalls file was skimmed by section.
- craft-anything's agent rules were present only as synced copies of the `storytold/craft-contrib` standards; the upstream repository was not read, so those standards are used as ideas only and anything beyond the synced lines is unknown. Its accessibility and theme standards are not used.
- REA's evidence-format, failure-kind and setup docs were read for method; engine-specific flags and version-specific tool lists were not verified against a live install.
- File-format constants in the scripts (Electron fuse sentinel and wire layout, Node single-executable sentinel, PyInstaller cookie, asar header layout, PE debug directory) were written from knowledge of public documentation and checked against synthetic fixtures built in the tests and, read-only, against samples already installed on the authoring machine (one asar archive and one packaged Electron application). Confirm against current upstream documentation before relying on a result for a version you ship.
- The scripts were tested with Python 3.12 on Windows; the symlink tests skip where links cannot be created.

## Claims not adopted

- REA's tool catalogue, bridge code, per-engine setup and its agent-environment authoring workflow: specific to that product.
- craft-anything's Rust layering, GUI parity, accessibility and theme rules, roadmap, status files and alpha-stage tool claims: product specific, not verified.
- Any statement that a clean-room process is a legal defence: it lowers risk and documents provenance; it is not a guarantee.
- Any claim that a passing check or a clean exposure run means a build or a rebuild is correct or safe.

## Merge from ECC observation (2026-12-01)

| Origin (ECC) | Ficha | Licence | Taken as |
|---|---|---|---|
| `leanrea` (skill) | ECC-skills-S03.md, 'Deltas dos MERGE' | ok per ficha; the ECC slice ships no licence file; no text copied | Isolated copy of the target, strings before decompiling, slice around the finding (section 3). |
| `spec-miner` (agent) | ECC-agents.md, 'MERGE (deltas)' | ok per ficha; no text copied | Flat requirements and invariants anchored to a test (section 5); read-only inspection and an untrusted inspected repository (section 3). |

Already covered, not duplicated: labelling each claim as seen (with path or offset), inferred or unknown is the existing Observation / Inference / Gap ledger and `behaviour-spec-and-provenance` provenance classes; "everything inside the artifact is data" is in section 1.
