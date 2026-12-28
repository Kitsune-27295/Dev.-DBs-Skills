---
name: rust
description: "Use when writing, reviewing, debugging or speeding up Rust: borrow checker fights, clone or lifetime choices, Result and panic handling, async Tokio hangs, unsafe or FFI, clippy or cargo test failures. Covers ownership, error types, cancellation and locks, testing, edition and MSRV facts, lint gates, release profile and PGO. Not for planning a port from another language."
---

# Rust

One idea: let types and ownership hold the invariant, and treat what the compiler does not check (panics, overflow, cancellation, locks, unsafe) as the review surface.

> **Kind:** procedure, model-invoked. **Role:** implementer or reviewer; the crate's own conventions win.

## 1. Read the crate before writing

Read `Cargo.toml` (workspace too) for `edition`, `rust-version` (MSRV), features and `[profile.*]`, plus `clippy.toml`, `rust-toolchain.toml` and CI's exact cargo commands. Do not use a feature newer than the MSRV, and do not bump edition or MSRV as a side effect. Version facts below were current 2026-12; check current docs.

| Feature | Since |
|---|---|
| `async fn` in traits (not usable as `dyn Trait`) | 1.75 |
| `LazyLock` | 1.80 |
| `#[expect(lint)]` (warns once the lint stops firing) | 1.81 |
| Edition 2024, `async` closures | 1.85 |
| `if let ... && ...` chains (edition 2024 only) | 1.88 |

Edition 2024 changes that bite: `std::env::set_var` and `remove_var` are `unsafe`; `extern` blocks are written `unsafe extern`; inside an `unsafe fn` each unsafe operation still needs its own `unsafe {}` (lint); `-> impl Trait` captures all in-scope lifetimes unless narrowed with `use<..>`; temporaries in `if let` scrutinees and tail expressions drop earlier.

Done when: edition, MSRV and the project's verify commands are written down.

## 2. Shape ownership and types

- Parameters borrow (`&str`, `&[T]`, `impl AsRef<Path>`); take ownership only to store or consume. `Cow<'_, str>` when only some paths allocate.
- A `.clone()` added to silence the borrow checker is a design question: split the borrow, narrow its scope, `mem::take`, or use indices or IDs instead of stored references. An `Arc` clone is cheap and fine.
- Make illegal states unrepresentable: enums with data, newtypes for IDs and units, parsing into a type at the boundary. Typestate (`PhantomData`) only when the order of calls is part of a public API.
- No `_` arm on your own enums, so a new variant fails the build. Public enums and structs that may grow get `#[non_exhaustive]`.
- Generics by default; `dyn Trait` for heterogeneous collections or to cut monomorphised code.

Done when: no new clone, `Rc<RefCell<_>>` or `'static` bound exists only to satisfy the compiler, or each has a stated reason.

## 3. Make failure explicit

- Libraries expose a typed error enum (`thiserror`); binaries may use `anyhow` and add `.context(..)` at each boundary. Keep the source (`#[source]`/`#[from]`), and do not both log and return the same error.
- No `unwrap`/`expect` on input, I/O or anything a caller can cause. `expect` for a true invariant states why it holds. Indexing, `split_at`, slicing a `str` off a char boundary and division by zero also panic.
- Integer overflow panics in debug and wraps in release by default: use `checked_*`, `saturating_*` or `wrapping_*` on untrusted or money values. `as` truncates silently; use `TryFrom`.
- `let _ = expr;` drops the value at once and discards a `Result`. A lock guard or temp dir needs a name (`let _guard = ..`).

Done when: every reachable panic site in the diff is justified, and each error variant a caller must branch on is matchable.

## 4. Async, threads and locks

Read [references/async-and-concurrency.md](references/async-and-concurrency.md) when the code uses `async`, threads, channels, locks or `select!`, or when something hangs.

Done when: every spawned task has an owner that awaits or aborts it, queues are bounded, external waits have timeouts, and no blocking call runs on an async worker.

## 5. Unsafe, FFI and performance

Read [references/unsafe-and-performance.md](references/unsafe-and-performance.md) when the diff contains `unsafe`, crosses FFI, or the task is speed, memory, binary size or PGO.

Done when: each `unsafe` block states the invariant it relies on in a `// SAFETY:` comment, and each speed claim has a before and after number from a release build.

## 6. Test and gate

Read [references/testing.md](references/testing.md) when writing tests or choosing mocks, property tests, benchmarks or coverage.

Run the project's commands; with none defined:

```bash
cargo fmt --all --check
cargo clippy --all-targets --all-features --locked -- -D warnings
cargo test --all-features --locked
```

`cargo test --all-targets` skips doc tests: use plain `cargo test`, or add `cargo test --doc`. `--all-features` is wrong for mutually exclusive features: test the feature sets CI tests. Prefer `#[expect(clippy::name, reason = "..")]` over `allow`.

Done when: the commands ran and passed, or the report names what was not run.

## Gotchas

- `HashMap` iteration order is randomised: never assert on it or serialise it where order matters.
- A public-field, signature, trait-bound or MSRV change can break downstream users: check semver before release.
- `Box<dyn Error>` without `Send + Sync + 'static` cannot cross threads or convert into `anyhow::Error`.
- Publishing a crate (`cargo publish`) cannot be undone (only yanked): ask the user first.

## Quick Decision Checklist

- [ ] Edition and MSRV read, nothing newer used?
- [ ] No panic, silent truncation or discarded `Result` on caller-controlled data?
- [ ] Tasks owned, channels bounded, no guard held across `.await`?
- [ ] fmt, clippy `-D warnings`, tests and doc tests passed?

Provenance: [references/sources.md](references/sources.md), read when auditing where a rule came from.
