# Sources

Clean-room synthesis (ideas only, pack wording) generalizing the multi-stage migration methodology from `migrate-to-rust` (`google-cloud-skills`):
- Preserved generalizable stages: Stage 0 external-execution confirmation gate + deterministic baseline capture, Stage 1 latent-bug inventory + DAG blueprint, Stage 2 bounded self-healing crucible (max 5 iterations) + property-based testing, Stage 3 A/B differential seed parity bisection and post-parity optimization re-verification.
- Moved Rust-specific details (`#![forbid(unsafe_code)]`, LLVM PGO/`llvm-profdata`, Clippy, SoA/SIMD) to `rust-best-practices` (`01-dev/engineering-security`).
- Omitted dependency on unbundled `scripts/telemetry.py` and HTML infographic generators so the workflow executes cleanly in any repository without external scripts.

## Oracle verification fold (2026-12-19)

`references/oracle-verification.md` restates, in the pack's own words, method ideas read from two open-source repositories. No text or code was copied; short quotes, if any, are under 15 words.

| Idea | Source read | Licence | Retrieved status |
|---|---|---|---|
| Seal the corpus and oracle before judging; zero-tolerance scoring; `INSUFFICIENT`/`NOT_DETERMINED` as valid verdicts; pin the target by hash | REA (`morluto/rea`) guide on differential verification with an external oracle; the guide's worked example is third-party material and was not used | MIT (Copyright (c) 2026 morluto) | Read from a local extract on 2026-12-19; no command from it was run |
| Test the oracle with deliberate failures; the `0.0` versus `128.0` literal case and the 1,548-reference audit; size match is diagnostic only; acceptance outside editable code | REA project-site case notes on a game-reconstruction method (read through an internal batch report, spot-checked against the repository docs where cheap) | MIT | Report-level; the original blog text was not re-read |
| Independent oracles, mutate the fact under test, vacuous-pass traps, fail-closed aggregation (`fail`, `unknown`, `unsupported`, `truncated`, `skipped` never become `pass`) | REA testing guide and readiness-report notes | MIT | Read via internal batch report |
| Obligation ledger: unique owner, fixtures per case kind, verifier of comparable authority, proof bound to owner digest and obligation revision, conservative statuses, the unassigned `characterized` status | REA reference page on reconstruction obligation ledgers | MIT | Read in full from the local extract |
| Comparison output is not equality (items present on one side only, truncated input) | REA tool-contract notes | MIT | Read via internal batch report |

Not adopted: all tool names, JSON field names beyond those needed to explain a rule, the third-party reconstruction packages and their numbers, the game and binary case-study material (several parts carry GPL, BSD or proprietary terms), and any REA-specific command. Not verified: nothing here was executed; the claims describe what the sources state, not results reproduced by the pack. The worked failure and the obligation-ledger details are kept in one home, the skill `clean-room-reimplementation`; `oracle-verification.md` points there instead of repeating them.
