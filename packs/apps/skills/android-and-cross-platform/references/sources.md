# Sources

All repository sources are from `upstream/ecc` (MIT, Copyright (c) 2026 Affaan Mustafa). Text was rewritten.

| Source | Contributed, or why nothing | Licence |
|---|---|---|
| `upstream/ecc/skills/android-clean-architecture/SKILL.md` | layering, mapping, DI follow-the-project; `runCatching`, delimiter storage and remote-first read treated as defects | MIT |
| `upstream/ecc/skills/compose-multiplatform-patterns/SKILL.md` | state, navigation, stability, lazy keys; modifier-order advice corrected | MIT |
| `upstream/ecc/skills/dart-flutter-patterns/SKILL.md` | async safety, router guard, token refresh, global error hooks; updated for current majors | MIT |
| `upstream/ecc/skills/flutter-dart-code-review/SKILL.md` | review priorities, library-neutral judging, accessibility and l10n checks | MIT |
| `upstream/ecc/skills/react-native-patterns/SKILL.md` | state homes, param validation, lists, secure store, native effects | MIT |
| `upstream/ecc/skills/windows-desktop-e2e/SKILL.md` | locator order, waits, artifacts, isolation tiers; job-object, env-redirect, identifier and send-keys claims corrected | MIT |

## Facts checked on 2026-12-28 (no text reused)

- developer.android.com, Android-KMP library plugin page.
- riverpod.dev 3.0 migration page; Expo SecureStore and New Architecture pages.
- qtbase `qaccessiblebridgeutils.cpp` (dev branch: newest behavior, not every release).
- Web search, secondary: Freezed 3 class declaration, `flutter_secure_storage` 10 and 11.
- Run locally on Windows with Python 3.12: job-object class 2 fails (error 87), class 9 kills the child on close; an `APPDATA` override did not move the known folder.

## Not verified

No Android SDK, Flutter or pywinauto here (see the run below). Android target-SDK behavior, Ktor, Room, Compose, go_router, Dio, FlashList, TanStack Query, WPF, WinForms and Windows Sandbox points come from general knowledge. The job-object lines are an excerpt of the script that was run.

## Executed 2026-12-29

Images `gradle:jdk21` (Kotlin 2.3.0), `dart:stable` (Dart 3.14.5), `node:22` (Expo 58.1, expo-router 58.1); local Python 3.12 on Windows.

- Ran: the Kotlin `resultOf` function; the Dart adapter with a stand-in `ChangeNotifier` (no official Flutter image); the route block type-checked in a new Expo app, `expo-doctor` and the `expo install` commands; the job-object excerpt (child killed on close).
- Not run: Android build, lint and tests (no Android SDK), Flutter commands, devices, simulators, pywinauto UI steps.
