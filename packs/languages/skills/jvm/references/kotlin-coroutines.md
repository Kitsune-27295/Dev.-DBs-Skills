# Kotlin idioms, coroutines and Flow

## Language

- `!!` hides a missing decision; use `?:` with a throw or a default that is truly valid. A made-up fallback such as a placeholder email is a bug.
- Java return values are platform types: the compiler does not check their nullness. Declare the type at the boundary.
- `require` reports a bad argument (`IllegalArgumentException`), `check` a bad state (`IllegalStateException`); a business refusal is not a bad argument, so model it (sealed result).
- A sealed `when` without `else` makes a new subtype a compile error; adding `else` throws that away.
- `data class` `copy()` is shallow and skips no `init` checks; a `private constructor` is still reachable through `copy` on older Kotlin versions (check current docs).

## Coroutines

- No `GlobalScope`. A scope has an owner that cancels it.
- In `coroutineScope`, one failing child cancels the others, even if you wrap `await()` in `try`. For independent children use `supervisorScope`, and handle each: a failing `launch` there still reaches the uncaught-exception handler (which crashes an Android app); a failing `async` waits for `await`.
- Never swallow cancellation:

```kotlin
try { load() } catch (e: CancellationException) { throw e } catch (e: IOException) { fallback() }
```

- `ensureActive()` needs a scope or context: in a plain `suspend fun` write `currentCoroutineContext().ensureActive()`. CPU loops without a suspension point never cancel otherwise.
- Suspending cleanup in `finally` after cancellation needs `withContext(NonCancellable)`.
- `withTimeout` throws a `CancellationException` subtype: caught by mistake or left unhandled it can silently end the coroutine. Prefer `withTimeoutOrNull`.
- Blocking calls go to `Dispatchers.IO`, CPU work to `Default`; bound fan-out with `limitedParallelism` or a `Semaphore`. In multiplatform code `Dispatchers.IO` exists on JVM and, since kotlinx.coroutines 1.7, Native, not JS (check current docs).

## Flow

- `catch` ends the flow it guards. To keep a search stream alive, catch inside the inner flow:

```kotlin
query.debounce(300).distinctUntilChanged()
    .flatMapLatest { q -> flow { emit(repo.search(q)) }.catch { emit(emptyList()) } }
```

- `catch` sees only upstream errors, and must not turn a failure into data the user reads as "no results"; emit an error state.
- `flowOn` changes upstream only; collection runs in the collector's context.
- `stateIn(scope, SharingStarted.WhileSubscribed(5_000), initial)` keeps the upstream through short gaps such as a rotation. Create it once as a property, not in a function called per use.
- `StateFlow` conflates and drops equal values: mutate with `update { it.copy(...) }`, never edit a mutable collection in place.
- `MutableSharedFlow()` with no replay loses events while nobody collects. For one-time events that must arrive, use a `Channel` consumed once, or make it state that is acknowledged.
- Re-emitting an existing flow through `flow { other.collect { emit(it) } }` adds nothing; return it.
- In Compose, `remember` a flow built in a composable and collect with lifecycle awareness.
