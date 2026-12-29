---
name: apple-platforms
description: "Use when writing, reviewing or migrating iOS, iPadOS, macOS or widget code in Swift, SwiftUI or UIKit, including data-race compiler errors, lost or corrupted local data, Liquid Glass adoption, on-device Apple Intelligence features, or icons for an Xcode asset catalog. Covers Swift concurrency settings, actors, SwiftUI state and navigation, Swift Testing with injected boundaries, the Foundation Models framework, glass effects, and icon licensing. Not for React Native, Flutter or Kotlin (`android-and-cross-platform`)."
---

# Apple platforms

One idea: Apple's behavior depends on the SDK, the OS and per-module build settings, so read those before changing code.

> **Kind:** procedure, model-invoked. **Role:** implementer and reviewer; a build or run on the target SDK is the proof.

Version facts were checked on 2026-12-28 (Xcode 26 and 27 era). Check current docs before relying on any of them.

## 1. Read the build facts

Find the Xcode and SDK version, deployment targets, Swift language mode, and per target the settings for default actor isolation and Approachable Concurrency (`SWIFT_DEFAULT_ACTOR_ISOLATION`, `SWIFT_APPROACHABLE_CONCURRENCY`, or `swiftSettings` in `Package.swift`). The app target and its packages often differ.

Done when: those values are written down, each from a project file or command output.

## 2. Settle concurrency and storage

- With `NonisolatedNonsendingByDefault` on, a `nonisolated async` function runs on the caller's actor, so CPU work stays on the main actor unless marked `@concurrent`. With it off, the same function leaves the actor. Never copy a snippet across modules without checking.
- An actor is reentrant: state checked before an `await` may have changed after it.
- A loader that returns empty on a decode error lets the next save overwrite the user's data.

Read [references/concurrency-and-persistence.md](references/concurrency-and-persistence.md) when a data-race error appears, work moves off the main actor, data is stored to disk, or boundaries need fakes in tests.

Done when: each shared mutable state has one named owner, and load failure is distinct from "no data".

## 3. Build the interface

- Owned `@Observable` models go in `@State`; before Xcode 27 the initial value expression runs on every view re-creation, so it must be cheap and free of side effects.
- Liquid Glass belongs on controls and navigation, above content. An app built with the iOS 27 SDK can no longer opt out with `UIDesignRequiresCompatibility` (developer reports; check current docs).

Read [references/swiftui-and-liquid-glass.md](references/swiftui-and-liquid-glass.md) when writing views, moving to Xcode 27, or adding glass effects or tinted widgets.

Done when: the screen is run in light, dark, tinted and Reduce Transparency, with large Dynamic Type.

## 4. On-device model features

Gate on availability, budget the context window, and treat model output and tool arguments as untrusted input. A tool that sends, buys, deletes or publishes needs the user's confirmation in the UI before it acts.

Read [references/foundation-models.md](references/foundation-models.md) when code imports `FoundationModels`.

Done when: every unavailability reason and generation error has a UI path, and a real device run is recorded.

## 5. Icons and assets

Check the licence before the asset enters the repository. SF Symbols may not be used in app icons, logos or trademarks.

Read [references/icons.md](references/icons.md) when adding an icon or imageset.

Done when: each added asset has its source and licence recorded and the catalog compiles.

## 6. Verify and hand over

Build and test every affected target (`xcodebuild test -scheme <scheme> -destination <destination>` or `swift test`). Signing changes, TestFlight or App Store upload, and release need the user's authorization; prepare them and state the effect.

Done when: the command output is reported, and anything not run on a device or simulator is named.

## Gotchas

- Code from WWDC betas of Foundation Models does not compile against shipping SDKs (for example the old `ToolOutput` return type).
- The on-device model changes with OS updates (26.4, 27); re-run prompt checks.
- `@Observable` tracks reads inside `body`; a value read only in a callback does not trigger updates.
- Two instances of a file-backed actor on the same file race each other; the actor protects its instance, not the file.
- A missing `.environment(object)` crashes at runtime, often only in previews or sheets.
- Never silence a data-race error with `@unchecked Sendable` or `nonisolated(unsafe)` without naming what synchronizes it.

## Quick Decision Checklist

- [ ] SDK, deployment target and isolation settings read
- [ ] Off-main work explicitly marked, and reentrancy considered
- [ ] Corrupt or unreadable data cannot be overwritten silently
- [ ] Availability, errors and confirmations handled for model features
- [ ] Asset licences recorded
- [ ] Built and tested; release steps left to the user's authorization

## Evidence

Read [references/sources.md](references/sources.md) when checking where a rule came from or what was not verified.
