# Sources

Clean-room synthesis (ideas only, pack wording):
- `rust-best-practices` (`apollo-graphql`): borrowing vs `.clone()`, `Cow`, `thiserror` vs `anyhow`, `#[expect(clippy::lint)]`, `PhantomData` typestate, static vs `dyn Trait` dispatch, doc-tests, `TODO(#issue)` discipline.
- `migrate-to-rust` (`google-cloud-skills`): `#![forbid(unsafe_code)]`, `<= 400` LOC module hygiene, `proptest` boundaries, and LLVM PGO build/merge/re-verify sequence (generalized migration workflow moved to `codebase-migration-protocol`).
