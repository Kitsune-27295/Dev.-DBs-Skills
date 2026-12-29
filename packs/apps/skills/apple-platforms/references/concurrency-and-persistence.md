# Concurrency, storage and test seams

Swift 6.2 and later. Check current docs; the swift.org migration guide and SE-0461, SE-0466, SE-0470 own the rules.

## Contents
- Settings that change meaning
- Choosing the isolation
- Actor reentrancy
- File-backed storage
- Fakes and Swift Testing

## Settings that change meaning

| Setting | Effect |
|---|---|
| `NonisolatedNonsendingByDefault` | `nonisolated async` runs on the caller's actor |
| `InferIsolatedConformances` | a main-actor type's conformance can be inferred as `@MainActor` |
| Default isolation `MainActor` | unannotated declarations are main-actor isolated |

Swift language mode 6.2 alone does not turn these on. In SwiftPM (tools version 6.2) use `.enableUpcomingFeature("...")` and `.defaultIsolation(MainActor.self)`. Enable one at a time and review behavior, not only errors: work may move onto the main actor.

## Choosing the isolation

- UI state: `@MainActor`.
- CPU-heavy pure work: `@concurrent nonisolated static func`, taking and returning `Sendable` values. `@concurrent` cannot combine with a global actor and cannot touch actor state.
- Shared mutable state with async callers: an `actor`.
- A conformance that needs main-actor state: `extension Model: @MainActor Exportable`. It is then usable only on the main actor.
- `Task { }` inherits the current actor; `Task.detached` does not.
- A continuation resumes exactly once on every path, including cancellation and delegate errors.

## Actor reentrancy

Two callers can both miss the cache and both start the work. Cache the task, not only the result:

```swift
actor Thumbnails {
    private var inFlight: [URL: Task<Data, Error>] = [:]

    func data(for url: URL) async throws -> Data {
        if let task = inFlight[url] { return try await task.value }
        let task = Task { try await render(url) }
        inFlight[url] = task   // stored before the first await
        do { return try await task.value }
        catch { inFlight[url] = nil; throw error }  // a failure must not stick
    }
}
```

## File-backed storage

- Missing file means empty. Any other read or decode error is thrown; keep the bad file (rename it) instead of writing over it.
- `Data.write(options: .atomic)` prevents a half-written file, not lost updates between writers. An app and its extension sharing a container need file coordination or a database.
- `Dictionary(uniqueKeysWithValues:)` traps on a duplicate key; use `Dictionary(_:uniquingKeysWith:)` for data from disk.
- Version the file format and make new fields optional or defaulted, or old files stop decoding.
- Update the in-memory cache only after the write succeeds, or roll it back.
- Secrets belong in the Keychain, not in this file or `UserDefaults`.

## Fakes and Swift Testing

- Put a small protocol around file system, network, clock and system APIs only; pass it through `init`.
- A fake with mutable properties marked `@unchecked Sendable` is a data race if shared. Create one per test, or guard it with `Mutex` (`Synchronization`, iOS 18 / macOS 15) or make it an actor.
- Swift Testing runs tests in parallel by default, in random order. Shared globals and files break; use a unique temporary directory per test, and `.serialized` only as a last resort.
- `#expect(throws: MyError.notFound)` needs `Equatable` errors; `#require` unwraps or stops the test.
- UI automation and performance measurement still use XCTest.
- Cover: missing file, corrupt file, write failure (old data intact), and two concurrent callers.
