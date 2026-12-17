---
name: rust-best-practices
description: "Idiomatic Safe Rust engineering: ownership vs borrowing (&T, &str, &[T], Cow), avoiding redundant .clone() and intermediate .collect(), Result/error hierarchies (thiserror for libraries vs anyhow for binaries, zero production unwrap/expect), #[expect(clippy::...)] with clippy --all-targets -D warnings, compile-time Type State with PhantomData, static generics vs dyn Trait dispatch, LLVM PGO tuning, and doc tests. Not for TypeScript (`typescript-best-practices`), .NET (`dotnet-csharp-patterns`), or language-agnostic migration planning (`codebase-migration-protocol`). Use when writing, reviewing, optimizing, or refactoring Rust code."
---

# Rust Best Practices

One idea: **encode invariants in the ownership and type system at compile time, handle fallible paths explicitly without `unwrap()`, and prove zero-warning safety with `clippy` and tests.**

## 1. Borrowing, Ownership, and Zero-Cost Discipline

- Pass `&str` instead of `&String` and `&[T]` instead of `&Vec<T>` on function boundaries.
- Prefer `&T` over `.clone()` unless the API or thread boundary genuinely needs owned data; reach for `Cow<'_, T>` when borrowing vs ownership depends on runtime branches.
- Pass small `Copy` values (`<= 24` bytes) by value rather than reference.
- Chain iterators cleanly instead of intermediate `.collect::<Vec<_>>()` allocations inside hot paths; use `.iter()` over `.into_iter()` when borrowing slices.
- Watch oversized enum variants (`clippy::large_enum_variant`): box the heavy variant instead of inflating every enum value on the stack.

## 2. Error Handling and Panic Hygiene

- Return `Result<T, E>` cleanly and propagate with `?`; never ship `.unwrap()` or `.expect()` in production library/binary paths outside tests.
- Use `thiserror` for structured, matchable library errors; use `anyhow` at application/CLI binaries where callers format errors for humans.
- Enforce `#![forbid(unsafe_code)]` at crate root unless FFI or hardware intrinsics strictly require an audited `unsafe` seam with `// SAFETY:` proofs.

## 3. Compile-Time Invariants, Generics, and Testing

- **Type State (`PhantomData<State>`):** model lifecycle states (e.g., `Connection<Disconnected>` -> `Connection<Connected>`) as distinct zero-sized marker types so illegal calls fail compilation instead of panicking at runtime.
- **Dispatch:** default to static generics (`impl Trait` / `<T: Trait>`) on hot paths; use `dyn Trait` only when heterogeneous collections are needed, boxing at API boundaries rather than inside tight loops.
- **Testing & Linting:** run `cargo clippy --all-targets --all-features --locked -- -D warnings`, `cargo test --all-targets`, and `cargo test --doc`. Prefer `#[expect(clippy::lint)]` with an explanation over `#[allow(...)]`. Pair `///` doc comments (and `#![deny(missing_docs)]` on public libraries) with runnable doc-tests and `// TODO(#issue): ...` links.
- **Performance & Rust Ports (`codebase-migration-protocol`):** benchmark only `--release` builds (`benchmark-checklist`); for LLVM PGO, build with `-Cprofile-generate`, exercise representative workloads, merge via `llvm-profdata`, and rebuild with `-Cprofile-use` + `lto = "fat"` while re-verifying all tests.

## Quick Decision Checklist

- [ ] Function args accept `&str` / `&[T]` / `&T` rather than owned clones?
- [ ] Zero `.unwrap()` / `.expect()` in non-test code; library errors typed (`thiserror`)?
- [ ] `cargo clippy --all-targets --all-features --locked -- -D warnings` and `cargo test --doc` pass?
- [ ] Heavy enum variants boxed; unsafe forbidden or documented with `// SAFETY:` invariants?

## Deep references

- [references/sources.md](references/sources.md): synthesis notes (`apollo-graphql` Rust Best Practices Handbook concepts + `migrate-to-rust` Safe Rust / PGO notes). Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
