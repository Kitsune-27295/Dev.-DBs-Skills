---
name: android-and-cross-platform
description: "Use when building, reviewing or debugging an Android, Kotlin Multiplatform, Compose, Flutter, Dart, React Native or Expo app, or writing end-to-end tests that drive a Windows desktop app (WPF, WinForms, Win32, Qt), including flaky UI automation. Covers module layering, UI state and lifecycle, navigation and deep links, mobile token storage, build-tool and SDK version traps, and UI Automation with pywinauto. Not for Swift or SwiftUI (`apple-platforms`), or web browser tests."
---

# Android and cross-platform apps

One idea: a client app is killed, recreated, offline and reverse-engineered at any time; design state, errors and secrets for that.

> **Kind:** procedure, model-invoked. **Role:** implementer and reviewer; a run on a device, emulator or desktop session is the proof.

Version facts were checked on 2026-12-28. Check current docs before relying on any of them.

## 1. Read the project before picking a pattern

Read the manifests (`build.gradle.kts` and the version catalog, `pubspec.yaml`, `package.json` and the app config) for framework and library major versions, targets, and the state, navigation and DI choices already made. Follow them; do not add a second one.

Done when: versions and the existing choices are listed from files.

## 2. Load the platform reference

- Read [references/android-and-compose.md](references/android-and-compose.md) when the code is Kotlin: Android, Compose or KMP.
- Read [references/flutter.md](references/flutter.md) when the code is Dart or Flutter, including reviews.
- Read [references/react-native.md](references/react-native.md) when the code is React Native or Expo.
- Read [references/windows-desktop-e2e.md](references/windows-desktop-e2e.md) when tests drive a Windows desktop window.

Done when: the matching reference is read.

## 3. Apply the rules common to all of them

- One owner per state. Server data lives in the data layer or its cache, not in a second store.
- Loading, content, empty and error are distinct, and retry clears the old error. Cancellation is not an error.
- Route arguments, deep links and push payloads are untrusted: parse them at the boundary.
- A route guard is user experience; the server authorizes.
- Nothing shipped in the app is secret, including build-time defines and public env variables. Tokens go in the platform secure store, never in logs.
- Refresh tokens once for concurrent 401s, retry a request once, and time out every call.

Done when: each new screen or call was checked against this list.

## 4. Verify on the real surface

Run the project's analyzer and tests, then the app: rotate or resize, background and kill the process, go offline, use a deep link cold, raise the font size and turn on the screen reader.

| Stack | Static check and tests |
|---|---|
| Android / KMP | `./gradlew lint test` (KMP: the target tasks, such as `allTests`) |
| Flutter | `flutter analyze` and `flutter test` |
| React Native / Expo | `npx tsc --noEmit`, the test script, `npx expo-doctor` |

Done when: outputs are reported, and unrun targets are named.

## 5. Gate anything that leaves the machine

Signing keys, store uploads, staged rollouts, over-the-air updates, and cloud builds that cost money need the user's authorization. Prepare them and state the effect and the way back.

Done when: nothing outward was run without authorization.

## Gotchas

- An emulator hides process death, slow storage, real permissions dialogs and OEM background limits.
- A release build shrinks and obfuscates (R8, Flutter `--obfuscate`, Hermes): smoke-test release, not only debug.
- A native dependency that lags the framework's new architecture or AGP version blocks the upgrade; check before upgrading.
- Test identifiers belong in automation-id properties, not in the accessible name a screen reader speaks.

## Quick Decision Checklist

- [ ] Versions and existing patterns read
- [ ] State survives recreation and process death where it must
- [ ] Errors, empty and offline states reachable and tested
- [ ] External input parsed; server enforces authorization
- [ ] No secret in the bundle or logs
- [ ] Release-like run done; publishing left to authorization

## Evidence

Read [references/sources.md](references/sources.md) when checking where a rule came from or what was not verified.
