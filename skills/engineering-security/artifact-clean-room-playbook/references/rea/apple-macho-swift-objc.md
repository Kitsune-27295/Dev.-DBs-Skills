# Apple Targets: Mach-O, Swift, Objective-C, Bundles

Read when the target is a macOS or iOS app bundle, a Mach-O file, a framework, a plist, a storyboard, an asset catalog or a crash report. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. When to use

Apple targets mix native code (Mach-O, Swift, Objective-C) with resource files that are data formats. Read the bundle structure and resources first, then one function. Native technique itself: [native-binaries](native-binaries.md).

## 2. Without the engine

1. `rea_macho_header_summary.py FILE`: slices, CPU, file type, flags, platform and minimum OS, UUID, linked and weak libraries, run paths, segment protections, encryption record, signature-record presence. Constants are from public docs; verify against a sample.
2. Bundle: `Info.plist` (`plutil -p`), `Contents/` or flat layout, frameworks, helpers, extensions, XPC services, launch agents listed in plists. Roles inferred from folder names are conventions, not parsed facts.
3. Signature and entitlements: `codesign -dv --entitlements - BUNDLE`; hardened runtime flags matter for any later debugging (a debug entitlement is needed to attach).
4. Dependencies: `otool -L`, `lipo -info`, `dyld_info` equivalents. Which copy of a library actually resolves at run time depends on search paths and the OS cache: undetermined statically.
5. Swift and Objective-C: `swift-demangle`, `nm`, `otool -ov` (classes, protocols, categories), `class-dump` style readers. Selectors and message sends hide targets behind runtime dispatch: Unknown unless you trace the dispatch table.
6. Resources: `plutil` for plist, `ibtool` or `xcrun` helpers for nib and storyboard, `assetutil --info` for `Assets.car`, `plutil -convert xml1` for keyed archives. Crash logs (`.ips`) are JSON; symbolicate with the matching dSYM only.

## 3. With the REA tools

| Question | Tools |
|---|---|
| Header, load commands, entrypoints, exports, imports, build metadata, provenance | `inspect_macho` (summary, then facets), `list_architectures`, `inspect_macho_function_starts` |
| Signing and hardening | `inspect_signature` (hardened runtime, entitlements) |
| Objective-C and dispatch | `get_objc_classes`, `get_objc_protocols`, `inspect_native_dispatch_metadata` |
| Swift | `analyze_swift_types`, `demangle_swift` |
| Library resolution | `trace_dylib_resolution` (search order, candidates) |
| Resources without a binary | `open_bundle_resources`, then `inspect_plist`, `decode_interface_builder`, `inspect_asset_catalog`, `inspect_keyed_archive`; Image4 containers via the artifact reader |
| Crash | `inspect_apple_ips` (join a dSYM path to symbolicate), `inspect_recorded_crash` |
| App structure | `project_apple_application_graph` (roots, extensions, XPC, frameworks, helpers, launchd plists) |

Resource tools need host utilities and report a null executable identity: they describe files, not a binary. Opening resources switches the session away from an open binary.

Native UI and call observation on macOS (`observe_native_ui`, `capture_native_ui_scenario`, `trace_native_ui_action`, `observe_native_calls`) are runtime: [runtime](runtime-instrumentation-frida-gdb-rizin.md).

## 4. Evidence and ledger rules

- Keep both the demangled and the runtime (mangled) name: a debugger breakpoint needs the runtime name.
- Universal files: one ledger row per slice; never merge slices into "the binary".
- An encrypted slice (non-zero crypt id) limits static analysis; say so and stop claiming code facts about that slice.
- Entitlements are declarations; whether the OS grants them depends on the signature and provisioning.
- Bundle roles, framework meaning and "this is the updater" are Inferences until a manifest or code path shows it.

## 5. Effects-ladder level

Static: rung 0 to 1. Launching the app, attaching LLDB, Accessibility or screen capture: rung 2 or 3, with OS permissions (Screen Recording, Accessibility) granted by the owner of the machine and a hardened-runtime constraint on attach.

## 6. Pitfalls

- Reading `Info.plist` version keys as the build that runs after an update.
- Assuming one dylib name means one file (`@rpath`, `@loader_path`, weak links).
- Trusting the simulator platform slice as the device build.
- Running `ibtool` or `xcodebuild` on untrusted projects (build phases execute).

## 7. Report snippet

> `<bundle>` (SHA-256 `<hash>`): `<n>` slices (`<cpu list>`), platform `<name>` min `<ver>`, hardened runtime `<yes or no>`, entitlements `<list>` (declarations). Linked libraries `<n>`, weak `<n>`. Dispatch targets via messages: Unknown.

## 8. Legal and safety

Apple software licences and developer terms may restrict inspection of third-party apps; confirm the right first. Do not strip or bypass FairPlay, notarization or entitlements enforcement: refused, see [use boundary](../authorization-and-use-boundary.md).
