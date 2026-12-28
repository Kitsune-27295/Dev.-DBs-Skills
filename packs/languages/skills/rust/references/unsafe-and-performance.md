# Unsafe, FFI and performance (check current docs; 2026-12)

## Unsafe
- `unsafe` does not switch off the borrow checker; it lets you do operations whose soundness you now prove. Never use it to get around a borrow error or to `transmute` between types without a layout guarantee.
- Keep it in a small module behind a safe API that no safe caller can misuse. Fields the proof depends on stay private.
- `// SAFETY:` above each block; `/// # Safety` on each `unsafe fn`. `#![forbid(unsafe_code)]` where the crate needs none.
- Check: alignment, initialisation, aliasing (`&mut` must be unique), lifetime of returned references, `Send`/`Sync` of manual impls.
- FFI: `#[repr(C)]` for shared structs; do not let a panic cross an `extern "C"` boundary (it aborts), so catch with `catch_unwind` and return a code; pair each allocation with the same side's free; `CString::new(..)?.as_ptr()` in one expression dangles if the pointer is stored.

## Measure first
- Only `--release` (or the bench profile) numbers count. Profile to find the hot spot before changing code.
- Usual wins: allocation in loops (`with_capacity`, reuse buffers, avoid intermediate `collect`), buffered I/O (`BufReader`/`BufWriter`, and `flush` before drop to see errors), a large enum variant boxed (`clippy::large_enum_variant`), a better algorithm or data structure.
- Release profile levers: `lto`, `codegen-units = 1`, `panic = "abort"` (changes unwinding behaviour), `strip`. `-C target-cpu=native` makes a binary that may crash on other CPUs.

## PGO, after the cheaper levers
`llvm-profdata` ships in the `llvm-tools-preview` rustup component (installing it is the user's call), under `$(rustc --print sysroot)/lib/rustlib/<host>/bin`, not on `PATH`. Use an absolute profile directory and the same source and flags in both builds.

```bash
RUSTFLAGS="-Cprofile-generate=/abs/pgo" cargo build --release --target <triple>
# run representative workloads with the built binary
llvm-profdata merge -o /abs/pgo/merged.profdata /abs/pgo
RUSTFLAGS="-Cprofile-use=/abs/pgo/merged.profdata" cargo build --release --target <triple>
```

`--target` keeps the flags off build scripts and proc macros. Then rerun the tests on the optimised build and compare timings; an unrepresentative training run can make real workloads slower.

## Supply chain
`cargo tree -d` shows duplicate versions; `cargo audit` or `cargo deny check` report advisories when installed. `cargo update` changes the lockfile: keep it out of unrelated diffs.
