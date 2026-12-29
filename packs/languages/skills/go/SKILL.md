---
name: go
description: "Use when writing, reviewing, debugging or testing Go: goroutine leaks, deadlocks, data races, context and timeout handling, error wrapping, nil interface or slice surprises, HTTP servers, flaky or table tests, golangci-lint setup. Covers ownership of goroutines, errors, resource cleanup, fuzzing, benchmarks, version-dependent behaviour and verify commands. Not for planning a port from another language."
---

# Go

One idea: every goroutine, resource and error has an owner that ends, closes or handles it.

> **Kind:** procedure, model-invoked. **Role:** implementer or reviewer; the module's conventions win.

## 1. Read the module

Read `go.mod`: the `go` line selects language semantics and `toolchain` the compiler. Read CI and lint config. Supported releases at 2026-12 are 1.27 and 1.26; check current docs.

| Behaviour or API | From |
|---|---|
| Loop variables are per iteration (`x := x` no longer needed); method and wildcard patterns in `ServeMux` | 1.22 |
| Unstopped timers are collected; timer channels unbuffered; range over functions | 1.23 |
| `t.Context()`, `b.Loop()`, `os.Root` | 1.24 |
| `testing/synctest`, `wg.Go`, `GOMAXPROCS` follows Linux cgroup CPU limits | 1.25 |
| `errors.AsType[E](err)`, `new(expr)` | 1.26 |
| Generic methods; `encoding/json/v2` | 1.27 |

Under a `go` line older than 1.22, loop closures still share the variable.

Done when: the `go` version is noted and no newer feature is used.

## 2. Handle errors and values

- Wrap with `%w` and the operation (`fmt.Errorf("load user %s: %w", id, err)`); match with `errors.Is`/`As`. `%w` makes the inner error part of your API: use `%v` to keep it private.
- Handle an error once: log or return. Never discard one without a reason, including `Close` on a written file.
- A typed nil pointer returned as `error` is not `nil`: return the literal `nil`.
- `append` may write into the caller's array: copy, or cap with `s[a:b:b]`, before keeping or returning a sub-slice.
- Writing to a nil map panics. A struct holding a `sync.Mutex` must not be copied (pointer receivers; `go vet` flags copies).
- Define small interfaces where they are consumed; return concrete types. No package-level mutable state for dependencies.
- `panic` is for programmer errors; recover only at a goroutine or request boundary that can report it.

Done when: every error path in the diff is handled or wrapped, and no sentinel is compared with `==`.

## 3. Own goroutines and resources

Read [references/concurrency.md](references/concurrency.md) when the code starts goroutines, uses channels, locks or `context`, serves HTTP, or when something hangs or leaks.

Done when: each goroutine has a way to stop and someone who waits, every network call has a deadline, and every `Body`, `Rows` and `Tx` is closed or rolled back.

## 4. Test

Read [references/testing.md](references/testing.md) when writing tests, fuzz targets or benchmarks.

Done when: the new test failed for the intended reason, and `-race` ran on concurrent code.

## 5. Gate

Run the project's commands; with none defined:

```bash
gofmt -l .
go vet ./...
go test -race ./...
go mod tidy -diff   # 1.23+; prints drift without writing
```

`gofmt -l` exits 0 even with files listed: fail on any output. `-race` needs cgo and finds only races the run exercises. Run `govulncheck ./...` and the linter if installed.

golangci-lint v2 changed the config: `version: "2"`, settings under `linters.settings`, formatters (`gofmt`, `goimports`) under `formatters`, and `gosimple` is part of `staticcheck`. A v1 file needs `golangci-lint migrate`.

Done when: commands ran and passed, or the report names what was not run.

## Gotchas

- `defer` runs at function return, not loop iteration: wrap the body in a function.
- Map iteration order is random.
- `len(s)` counts bytes; `for i, r := range s` yields runes.
- `json` ignores unexported fields. v1 accepts duplicate keys; use `DisallowUnknownFields` or v2 where input is untrusted.
- Adding a dependency or raising the `go` line affects every consumer: keep it out of unrelated changes.

## Quick Decision Checklist

- [ ] `go` version read?
- [ ] Every goroutine can exit, including on the early-return path?
- [ ] Timeouts on server, client and database calls?
- [ ] Errors wrapped once, `vet` and `-race` tests passed?

Provenance: [references/sources.md](references/sources.md), read when auditing where a rule came from.
