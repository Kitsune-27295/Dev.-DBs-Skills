# Android, Compose and Kotlin Multiplatform

Checked 2026-12-28. Check current docs.

## Layering

- `domain` is plain Kotlin and depends on no framework; `data` implements its interfaces; UI depends on `domain`. Map DTO and entity types at the `data` edge.
- A use case that only forwards to a repository is optional; follow the project.
- Offline-first: the UI observes the local database, refresh writes into it. A "fetch then read" method with no offline path fails with no network.

## Build (AGP 9)

- A KMP library uses `com.android.kotlin.multiplatform.library`; `com.android.library` with KMP needs a deprecated opt-in that is due to disappear in AGP 10.
- DSL: `kotlin { android { namespace; compileSdk; minSdk } }` (`androidLibrary {}` before AGP 8.12, deprecated since 9.1).
- Single variant: no flavors, build types or `BuildConfig`. Tests (`withHostTest`, `withDeviceTest`), Java and Android resources are opt-in. Sources move to `androidMain`, `androidHostTest`, `androidDeviceTest`.
- The application moves to its own module.

## Coroutines and errors

`runCatching` around a suspend call also catches `CancellationException`, so a cancelled job reports failure and keeps running. Rethrow it:

```kotlin
suspend fun <T> resultOf(block: suspend () -> T): Result<T> =
    try { Result.success(block()) }
    catch (e: CancellationException) { throw e }
    catch (e: Exception) { Result.failure(e) }
```

Launch in `viewModelScope`, never `GlobalScope`. A new search cancels the previous job (or use `flatMapLatest`), or stale results win.

## Data and network

- Ktor client does not throw on 4xx or 5xx unless `expectSuccess = true`.
- Ktor or OkHttp header logging prints `Authorization`; sanitize it and disable in release.
- Do not store lists by joining with a delimiter the text can contain; use a child table or JSON converter.
- Room: export the schema, write and test migrations. `fallbackToDestructiveMigration` deletes user data: never add it to silence a crash. Room in `commonMain` needs suspend or Flow DAOs, KSP per target and a SQLite driver.

## Compose

- `collectAsStateWithLifecycle()`, one immutable state object, stateless content composables that take lambdas, not the `NavController`.
- `MutableStateFlow.update { }` for read-modify-write.
- `LaunchedEffect(Unit)` runs again after activity recreation; do initial loading in the ViewModel. Use `rememberSaveable` or `SavedStateHandle` for what must survive process death.
- Modifier order is the behavior: `.clickable {}.padding(16.dp)` makes the padding tappable; the reverse does not. `clip` comes before `background` and before `clickable` so the ripple follows the shape.
- Lazy lists need `key`. Strong skipping is default since Kotlin 2.0.20, so measure before adding `@Immutable`; a false stability annotation causes stale UI.
- `derivedStateOf` only when a fast-changing input yields a rarely changing result.
- Type-safe `@Serializable` routes need Navigation 2.8+; some projects use Navigation 3. Pass ids, not objects.

## Platform behavior by target SDK

- 35: edge-to-edge is enforced; handle insets (`enableEdgeToEdge`, `Scaffold` padding). The Accompanist system UI controller is deprecated.
- 36: the edge-to-edge opt-out is gone, predictive back is on by default, and screens of `sw600dp` or more ignore orientation and resize locks (the temporary opt-out stops working at target 37).

## KMP UI

Prefer an interface injected per platform over `expect`/`actual` when a test needs a fake. Check that a library publishes every target you build.
