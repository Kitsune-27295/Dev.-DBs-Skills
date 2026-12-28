# Testing (check current crate docs; 2026-12)

## Layout
- Unit tests in `#[cfg(test)] mod tests` can reach private items. Files under `tests/` are separate crates that see only the public API, so a binary-only crate needs a `lib.rs` to be integration tested.
- Shared helpers go in `tests/common/mod.rs`; `tests/common.rs` would be run as its own test file.
- Tests run in parallel threads: environment variables, the current directory, fixed ports and fixed file names are shared. Inject them, bind port 0, use a temp directory.

## Assertions
- Match the variant: `assert!(matches!(parse(""), Err(ParseError::Empty)));`, not `is_err()`.
- Tests may return `Result<(), E>` and use `?`.
- `#[should_panic]` only with `expected = ".."`, else any panic passes.
- Red first: a new test must fail for the intended reason (`todo!()` panics, which proves little by itself).
- A filter that matches nothing exits 0. Read the "running N tests" line.

## Async
- `#[tokio::test]` uses a current-thread runtime; bugs that need parallelism need `flavor = "multi_thread"`.
- For timers use `#[tokio::test(start_paused = true)]` (needs Tokio's `test-util` feature) instead of real sleeps.

## Tools, only if the project has them or agrees to add them
- `rstest` for case tables; a plain loop over a slice of cases is often enough.
- `proptest` for round trips, ordering and parser robustness. Commit the `proptest-regressions/` files it writes on failure.
- `mockall` for traits at I/O boundaries; prefer a small hand-written fake for stateful behaviour.
- `trybuild` for compile-fail guarantees (typestate, macros).
- Miri (`cargo +nightly miri test`) for code with `unsafe`; it cannot run most FFI. Installing a nightly toolchain is the user's call.
- `criterion` benchmarks need `harness = false` on the `[[bench]]` target; wrap inputs in `std::hint::black_box`.
- `cargo llvm-cov` for coverage; doc-test coverage needs nightly. Use the project's threshold; do not invent one.

## Doc tests
- Examples in `///` blocks compile and run. `no_run` compiles only; `ignore` does neither, so it rots; `compile_fail` passes on any compile error, so keep the snippet minimal.
- Public fallible, panicking and unsafe functions document `# Errors`, `# Panics`, `# Safety`.
