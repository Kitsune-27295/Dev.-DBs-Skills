# Async and concurrency (Tokio assumed; check current docs, 2026-12)

## Blocking
- On an async worker, do not call `std::thread::sleep`, sync file or network I/O, or long CPU loops. Use the async API, `spawn_blocking` for blocking calls, and a bounded pool (for example `rayon`) for heavy CPU.
- A running `spawn_blocking` closure cannot be aborted; runtime shutdown waits for it unless a shutdown timeout is used.

## Task ownership
- Dropping a `JoinHandle` detaches the task; it keeps running and its panic goes unobserved.
- `JoinSet` aborts its tasks when dropped and yields results as they finish; match the `JoinError` (panic or cancel) instead of unwrapping.
- `join_all` or one spawn per input item is unbounded. Cap with a `Semaphore`, `buffer_unordered(n)` or a fixed set of workers.

## Cancellation
- Any future can be dropped at an `.await`: by `timeout`, `select!`, `abort`, or a client disconnect in a web server. Code after that await never runs, so cleanup belongs in `Drop` guards, and multi-step writes need a transaction or must be resumable.
- In a `select!` loop, the losing branches are dropped each turn. `mpsc::Receiver::recv` is safe to drop; `read_exact`, `read_line` and `write_all` are not (partial data is lost). Create such a future once, `tokio::pin!` it and poll `&mut fut`, or move it into its own task.
- `select!` picks among ready branches at random unless `biased;`.
- Shutdown: signal with a `CancellationToken` or `watch` channel, stop accepting, then await workers under a deadline.

## Locks
- Prefer `std::sync::Mutex` for short critical sections with no await inside; use `tokio::sync::Mutex` only when the guard must live across an await.
- A `std` guard held across `.await` makes the future `!Send`, so `tokio::spawn` rejects it; in `block_on` or a `current_thread` setup it can deadlock instead. Close the guard's scope with braces before awaiting (some cases are not fixed by `drop(guard)` alone).
- A panic while holding a `std` mutex poisons it. Decide: propagate, or `unwrap_or_else(|e| e.into_inner())` when the data cannot be half-updated.
- `RwLock`: taking a second read lock on the same thread can deadlock when a writer is waiting.
- A temporary guard in a `match` scrutinee lives until the end of the `match`; bind the value first, then match.

```rust
let next = {
    let mut q = queue.lock().unwrap_or_else(|e| e.into_inner());
    q.pop_front()
}; // guard gone before any await
```

## Channels
- `unbounded_channel` hides backpressure; give a bound and decide what a full queue means (wait, drop, reject).
- A receive loop ends only when every sender is dropped: drop the original after cloning it into workers.
- A task that awaits `send` on a full channel whose reader awaits that task is a deadlock.

## Diagnosing a hang
Look for, in order: a sender never dropped; a lock held across await or taken twice; a blocking call starving workers; a bounded channel cycle. `tokio-console` shows task state if the project already enables it.
