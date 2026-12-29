# Sources

Synthesised by task in own words; no text or snippet copied. Version facts were written 2026-12-28.

| Path | Contributed | Licence |
|---|---|---|
| `archive/skills/01-dev/engineering-security/rust-best-practices/SKILL.md` | borrowing, `Cow`, error split, `#[expect]`, typestate, dispatch, lint commands, PGO outline. Its `<= 24` byte pass-by-value figure was not traced to a source and was left out | MIT (repository `LICENSE`) |
| `archive/skills/01-dev/engineering-security/rust-best-practices/references/sources.md` | provenance only: PGO build, merge, re-verify idea | MIT (repository `LICENSE`) |
| `archive/skills/01-dev/engineering-security/rust-best-practices/references/trigger-evals.md` | wording of real requests for the description | MIT (repository `LICENSE`) |
| `upstream/ecc/skills/rust-patterns/SKILL.md` | ownership, enums, newtypes, channels, unsafe and visibility topics. Its `fetch_all` that panics on a task failure and its builder tutorial were not adopted | MIT (`upstream/ecc/LICENSE`) |
| `upstream/ecc/skills/rust-testing/SKILL.md` | test layout, rstest, proptest, mockall, doc tests, coverage topics. `criterion::black_box` replaced by `std::hint::black_box`; fixed coverage targets not adopted | MIT (`upstream/ecc/LICENSE`) |

## Executed 2026-12-29

Image `rust:latest` (Rust 1.100.1, Tokio 1.55.1).

- Ran: fmt, clippy `-D warnings` and test commands; the lock-scope block inside a spawned task; the four PGO lines (`llvm-tools-preview`); `cargo tree -d`. No correction needed.
- Not run: `cargo audit`, `cargo deny`, `cargo llvm-cov`, Miri.
