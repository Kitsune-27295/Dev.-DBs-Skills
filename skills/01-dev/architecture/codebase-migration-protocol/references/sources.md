# Sources

Clean-room synthesis (ideas only, pack wording) generalizing the multi-stage migration methodology from `migrate-to-rust` (`google-cloud-skills`):
- Preserved generalizable stages: Stage 0 external-execution confirmation gate + deterministic baseline capture, Stage 1 latent-bug inventory + DAG blueprint, Stage 2 bounded self-healing crucible (max 5 iterations) + property-based testing, Stage 3 A/B differential seed parity bisection and post-parity optimization re-verification.
- Moved Rust-specific details (`#![forbid(unsafe_code)]`, LLVM PGO/`llvm-profdata`, Clippy, SoA/SIMD) to `rust-best-practices` (`01-dev/engineering-security`).
- Omitted dependency on unbundled `scripts/telemetry.py` and HTML infographic generators so the workflow executes cleanly in any repository without external scripts.
