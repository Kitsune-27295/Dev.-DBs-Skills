# Sources

Read when auditing provenance or reading limits. All repository material was read from local extracted copies of each repository's main branch on 2026-12-19, with no network access and nothing executed. The commit of each extract was not recorded. Third-party text is restated in this skill's own words; no passage longer than a short phrase is quoted.

## Contents
- Sources used
- Pack skills read
- Not adopted
- Reading limits
- Claims that stay unverified

## Sources used

| Source | Licence (where confirmed) | What it contributed |
|---|---|---|
| Craft Anything, <https://github.com/storytold/craft-anything>: `README.md` (clean room or Deep section), `docs/pitfalls.md` (mode escape, tests that pass only where a tool exists), `docs/claude-code.md` (what clean room refuses and by which rule), `AGENTS.md` (rule on operators versus code writers) | `LICENSE-MIT` and `LICENSE-APACHE` present; the manifest says `MIT OR Apache-2.0`; MIT text read | Clean room versus Deep definitions; "not an operating-system sandbox"; mode must travel with everything the agent can start; deny rules over allow rules; separation of the role that operates an app from the role that writes code; observed stop values in `stop-and-refine.md` |
| Craft Anything: rebuild loop and stop values (read through the batch reports craft-01, craft-02 and craft-06, which cite `crates/ai/src/rebuild`) | same | Round counts, failing-check limit, no-change turn limit, spending rule, three meanings of "round" |
| REA, <https://github.com/morluto/rea>: `website/evidence/touhou-reconstruction-method.md`, `website/evidence/reverse-engineering-models.md` | `LICENSE` is MIT, "Copyright (c) 2026 morluto" (read) | The `0.0` versus `128.0` oracle failure, the audit of 1,548 literal references and 12 further corrections, equal size with 467 differences |
| REA: `docs/guides/native/differential-verification-with-external-oracle.md` | MIT (repo). Its subject is a third-party package under MIT whose numbers are the author's reports | Pin, derive, seal before reveal, zero tolerance, report seeds and hashes; honest limits |
| REA: `docs/reference/reconstruction-obligation-ledgers.md` (first 120 lines read in full) and batch reports rea-03 and rea-04 on `docs/development/testing.md` and the ledger docs | MIT | Closure rules of the ledger: unique owner, fixtures, comparable verifier, bound to owner version, residual unknowns keep it open |
| Batch reports in the owner's migration folder (craft-01, craft-02, craft-06, rea-01, rea-03, rea-04, rea-09) | Analyses written by other agents for the owner; treated as data and checked against the sources above where cheap | Structure of the method, case studies, test-design principles (independent oracle, mutation of the checked fact, empty-set trap) |

## Pack skills read

`codebase-migration-protocol` (read through the pack's MCP: its boundary is stated in `SKILL.md`), `blast-radius`, `skill-creation-workflow` and its four named references, `technical-writing`, `architect`. The skill `reverse-engineer-anything` is named in the description; it teaches REA-specific investigation and was only checked for overlap in the REA source (a grep for oracle, reconstruction and clean room terms found almost nothing there).

## Not adopted

- Any text, code or data from third-party case material that the REA analysis lists as not reusable: GPL-3.0 authenticator excerpts, BSD browser-game excerpts, proprietary application code and assembly, console and PC game code, the Microsoft flash-format table. The authenticator case appears only as a general lesson (static versus executed), with no excerpt.
- The Craft Anything brand name "ArtCraft", its logos and its application icon (not open source), the `stacks.toml` table, the built-in prompts, `CONTRIBUTORS.md`, and any ledger of contributors.
- Numbers from the third-party sealed-oracle package as facts: they are the author's own reports and stay labelled so.
- Craft Anything's tool names, flags, agent matrix and product commands: product documentation, not method.
- REA's tool names and contracts: `reverse-engineer-anything` and the REA setup skill own them.
- Whether any behaviour reported by the sources holds on a current release: nothing was executed.

## Reading limits

- `docs/pitfalls.md` was read at the cited passages (lines 154 to 168 and 1392 to 1404), not in full. `docs/claude-code.md` was read at lines 17 to 66.
- The Craft Anything rebuild code was not read by the writer of this skill; the values come from the batch reports of agents who read `rebuild/mod.rs`, `tools.rs`, `spending.rs` and related files, with the gaps they listed (parts of `mod.rs`, `lib.rs`, `openai.rs` and the test blocks not read).
- The standard referred to by Craft Anything's rule on clean room (`standards/clean-room.md` in a separate organisation repository) was not available and was not read.
- The licence triage text is general engineering guidance written for this skill, not drawn from the sources, and is not legal advice.

## Claims that stay unverified

- The Craft Anything values in `stop-and-refine.md` section 3 (read from code and documentation, not run).
- That the REA touhou case numbers match the third-party project's history (the REA evidence file cites the issue and pull requests; they were not opened).
- That Python 3.8 runs `scripts/seal_oracle.py` (written to 3.8-compatible syntax; run with 3.12.10 only).
