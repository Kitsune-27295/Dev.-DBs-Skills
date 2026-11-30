# Android: APK Analysis and ADB Device Work

Read when the target is an APK, AAB, split set or HarmonyOS package, or when a connected Android device is involved. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. When to use

Static package questions first (manifest, components, classes, resources, signature, framework). Device questions only with a device you own or are cleared to use. Execution on the device is rung 2 or 3.

## 2. Without the engine

1. `rea_apk_manifest_summary.py APK`: package, SDK levels, permissions, components with exported and intent-filter facts, debuggable and backup flags, dex files, ABIs, framework markers, signing block ids. Its limits are printed: no resource resolution, no reflection, signature not verified.
2. `apktool d`, `aapt2 dump badging` for decoded resources; `apksigner verify --print-certs` for signature identity (identity is not trust).
3. jadx or `dex2jar` plus a Java decompiler for code. Search for a class by name, read one method, then references to it. A shrinker `mapping.txt` maps names but may belong to another build: check its identity.
4. Framework markers change the route: Flutter (`libflutter.so`, `libapp.so`: AOT snapshot, little Java), React Native (Hermes bytecode or a JS bundle), Unity (native plus IL2CPP metadata), Xamarin or MAUI (assemblies), Cordova or Capacitor (web assets: use [js-electron-web-bundles](js-electron-web-bundles.md)).
5. Universal limits: reflection, dynamic class loading, JNI registration and resources behind references are Unknown.

## 3. With the REA tools (static)

| Question | Tools |
|---|---|
| Package overview, components | `inspect_android_package` |
| Find a class, read a class or method (overload index, optional mapping path) | `search_android_classes`, `inspect_android_class`, `inspect_android_method` |
| Who references this | `trace_android_references`; JNI bindings view in `inspect_analysis_view` |
| Resources and manifest decoded | `decode_android_resources`, `inspect_apktool_client` (your Apktool) |
| Signature scheme and rotation | `inspect_apk_signature` |
| Flutter and Dart | `identify_flutter_build` (engine and snapshot identity), `inspect_dart_aot`: see [data and runtimes](data-wasm-evm-go-rust-dart.md) |
| Whole app structure | `project_android_application_graph`; Harmony packages: `project_harmony_application_graph` (HAP, HSP, APP bundles) |
| Code engine | JADX through its MCP bridge (JDK 17 or newer and the bridge JAR configured by path); JEB: [managed](managed-dotnet-jvm.md) |

The APK is never installed or launched by these. Library roles inferred from path conventions are not parsed facts.

## 4. With the REA tools (device, ADB)

- **Read-only**: `list_adb_devices`, `list_adb_packages`, `list_adb_processes`, `list_adb_services`, `list_adb_features`, `list_adb_directory`, `inspect_adb_device`, `inspect_adb_package`, `inspect_adb_display`, `inspect_adb_window`, `inspect_adb_client`, `resolve_adb_packages`, `read_adb_logcat`, `read_adb_setting`, `capture_adb_screen`, `collect_adb_bugreport`, `pull_adb_file`, `pull_adb_package`.
- **Mutating the device**: `push_adb_file`, `install_adb_package`, `uninstall_adb_package`, `start_adb_app`, `stop_adb_app`, `start_adb_activity`. These need the effects-ladder request (rung 2): a named device you may modify, what changes, how it is reverted.
- Manual equivalents: `adb devices -l`, `adb shell pm list packages`, `pm path`, `dumpsys package`, `adb pull`, `adb logcat -d`. The tool runs a fixed argument vector and never installs the SDK or stops the adb server.
- Logs, bugreports and screenshots hold personal data: keep them private, scan before sharing.

## 5. Evidence and ledger rules

- Class: Observation = manifest or class text read; Inference = a component "handles" something; Gap = reflection or dynamic code.
- `exported` missing with an intent filter depends on the target SDK: candidate, not a fact.
- A signature file is listed, not trusted; an APK signed by a debug key is a fact about the key only.
- Record the pulled package's hash; a device may hold a split set or a different build than the store copy.

## 6. Effects-ladder level

Static package work: rung 0 to 1. Device reads: rung 1 on the device (still hostile content, private data). Install, start, push, uninstall: rung 2, separate permission, snapshot or rollback plan. Frida or debugger on a device: rung 3 ([runtime](runtime-instrumentation-frida-gdb-rizin.md)).

## 7. Pitfalls

- Using the store copy as if it were the installed build.
- Confusing a permission declared with a permission granted.
- Reading `debuggable=false` as "cannot be debugged on a rooted device".
- Pulling app data from a device that holds someone else's accounts.

## 8. Report snippet

> `<package>` (SHA-256 `<hash>`), v`<name>`, SDK `<min>`..`<target>`. Components `<n>`, exported without permission `<list>` (explicit), implicit-export candidates `<list>`. Framework `<marker>`. Not established: reflection, dynamic code, resource-referenced values.

## 9. Legal and safety

Use only devices and packages you may inspect; no bypass of licence checks, attestation or anti-tamper. Reading another person's app data or account is outside the boundary: [use boundary](../authorization-and-use-boundary.md).
