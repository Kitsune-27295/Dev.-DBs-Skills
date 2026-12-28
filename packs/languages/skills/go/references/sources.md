# Sources

Synthesised by task in own words; no text or snippet copied. Version facts checked 2026-12-28 against go.dev release history and release notes (1.25, 1.26, 1.27), the `encoding/json` package documentation and the golangci-lint v2 migration guide. No Go toolchain was available, so the Go snippets and commands were not run.

| Path | Contributed | Licence |
|---|---|---|
| `upstream/ecc/skills/golang-patterns/SKILL.md` | errors, concurrency, interface and tooling topics. Corrected: its worker pool deadlocks on unread results, its safe fetch ignores the context in the call, `x := x` is obsolete from 1.22, its lint config is v1 | MIT (`upstream/ecc/LICENSE`) |
| `upstream/ecc/skills/golang-testing/SKILL.md` | table tests, helpers, golden files, fuzz, benchmark and coverage topics. `b.N` replaced by `b.Loop` where available; tutorials and fixed coverage targets dropped | MIT (`upstream/ecc/LICENSE`) |
