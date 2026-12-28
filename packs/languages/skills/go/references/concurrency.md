# Goroutines, context and HTTP (check current docs; 2026-12)

## Goroutine exit
- A send or receive with no partner blocks forever. The classic leak: the caller returns on error or timeout while workers still send. Give the channel room for every send, or `select` on `ctx.Done()`. The work itself must take the context, or it runs on after cancel.
- Only the sender closes a channel; with several senders, close after `wg.Wait()`. Sending on a closed channel panics.
- Wait and consume must run concurrently: with unread, unbuffered results, `wg.Wait()` before the reader deadlocks.

```go
go func() { wg.Wait(); close(results) }()
for r := range results { handle(r) }
```

- `wg.Add` goes before `go`, never inside the goroutine.
- Use `errgroup.WithContext` (module `golang.org/x/sync`) for fail-fast groups, with `SetLimit` to bound them. Its context is cancelled when `Wait` returns: do not reuse it afterwards.
- A panic in any goroutine kills the process; HTTP middleware recovery does not cover goroutines a handler starts.
- A plain map written concurrently crashes. Guard with a mutex; `sync.Mutex` is not reentrant.

## Context
- First parameter, not a struct field. Always `defer cancel()`.
- A request context ends when the handler returns: background work needs `context.WithoutCancel` (1.21+) plus its own timeout and owner.

## HTTP and SQL
- `http.DefaultClient` and a zero `http.Server` have no timeouts. Set client `Timeout` or a context deadline; set `ReadHeaderTimeout`, `ReadTimeout`, `WriteTimeout`, `IdleTimeout` (streaming needs different write handling).
- `defer resp.Body.Close()` after the error check; a non-2xx status is not an error. Limit bodies (`http.MaxBytesReader`, `io.LimitReader`).
- Shutdown: `signal.NotifyContext`, then `Shutdown` with a new deadline context; `ListenAndServe` returns `http.ErrServerClosed` immediately, so wait for `Shutdown` to finish before exiting. It does not wait for hijacked connections.
- After `BeginTx`, `defer tx.Rollback()`. After iterating, check `rows.Err()`. Use the `*Context` methods and placeholders.

## Diagnosing
`-race` for data races; `SIGQUIT` or `/debug/pprof/goroutine?debug=2` for stacks (never expose pprof publicly); the `goroutineleak` profile is generally available from 1.27.
