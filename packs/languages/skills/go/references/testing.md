# Go testing (check current docs; 2026-12)

## Shape
- Table tests with `t.Run(tt.name, ..)`; report `got` and `want`. `t.Error` continues, `t.Fatal` stops; call `Fatal` only from the test goroutine.
- `t.Helper()`, `t.Cleanup()`, `t.TempDir()`, `t.Setenv()` (not allowed with `t.Parallel()`).
- Parallel subtests pause until the parent function body returns: release shared resources with `t.Cleanup`, not `defer`.
- Subtests must not depend on each other; `-run Parent/Child` runs one alone.
- Fake at consumer-side interfaces; `httptest.NewRequest`/`NewRecorder` for handlers, `httptest.NewServer` for clients.
- Golden files live in `testdata/`; an `-update` flag rewrites them, so read the diff.

## Time and concurrency
Do not sleep to synchronise. On 1.25+:

```go
synctest.Test(t, func(t *testing.T) {
    ctx, cancel := context.WithTimeout(t.Context(), time.Hour)
    defer cancel()
    time.Sleep(time.Hour) // fake clock
    synctest.Wait()
    if ctx.Err() == nil {
        t.Fatal("deadline not reached")
    }
})
```

Real network I/O does not count as blocked inside the bubble.

## Running
- Passing results are cached: `-count=1` forces a run. `-count=50 -race` to chase flakes; `-shuffle=on` for order dependence.
- `-run` takes a regular expression; "no tests to run" still exits 0.
- `-short` with `testing.Short()` to skip slow tests.

## Fuzz
`func FuzzX(f *testing.F)` with `f.Add` seeds; assert properties (round trip, no panic, invariants). Run `go test -run='^$' -fuzz='^FuzzX$' -fuzztime=30s ./pkg`: one target, one package. Commit failing inputs written to `testdata/fuzz/`.

## Benchmarks
- 1.24+: `for b.Loop() { .. }` keeps setup out of the timing and the work from being optimised away; older code uses `b.N` with `b.ResetTimer()`.
- Compare with `-run='^$' -bench=X -benchmem -count=10` and `benchstat`; one run is noise.

## Coverage
`go test -coverprofile=cover.out ./...` then `go tool cover -func=cover.out`; `-coverpkg=./...` counts cross-package hits. Use the project's threshold.
