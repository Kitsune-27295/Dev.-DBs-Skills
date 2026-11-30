# JavaScript, Electron and Web Bundles

Read when the target is an Electron or Node app, an asar, a standalone JS runtime executable, a captured bundle with source maps, or a desktop install you must characterise. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. When to use

Packaged JavaScript is source-like, so most answers are static: structure, entry points, process boundaries, hardening, module graph. Live page behaviour is [web-capture-and-webmcp](web-capture-and-webmcp.md); attaching to a running app is [runtime](runtime-instrumentation-frida-gdb-rizin.md).

## 2. Without the engine

1. `archive_inventory.py app.asar` (listing and flags, nothing written). Unpacked companions sit in a sibling folder and may no longer match recorded digests after re-signing: record the mismatch and continue, as an Observation.
2. Entry points: `package.json` `main`, the preload scripts, the renderer entry HTML. Read those files only; dependencies are not analysed unless you add them.
3. Process boundaries: grep the main process for `ipcMain` handlers, the preload for `contextBridge` exports, window creation options (`nodeIntegration`, `contextIsolation`, `sandbox`). Each is a candidate until you read the surrounding code.
4. Fuses: `exposure_checks.py` reads the fuse sentinel and wire (from public docs, verify against a sample); `npx @electron/fuses read` is the official reader. Fuses decide whether `--inspect`, `ELECTRON_RUN_AS_NODE`, asar-only loading and integrity checks are even possible.
5. Source maps: `rea_sourcemap_inspect.py MAP` (sources, embedded source text, home paths, position lookup). A map with `sourcesContent` carries the original code of that bundle.
6. Bundle structure: `rea_string_triage.py` for endpoints and keys (credential shapes are never printed), then search the bundle for the seed feature. For minified code, a beautifier first; recovered names are guesses.
7. Standalone runtimes: Node single-executable apps, Bun `--compile`, Deno compile and PyInstaller carry the program as an appended archive; list it, then treat the extracted JS or bytecode as a new artifact. Embedded environment or certificate material may appear: never copy values.
8. Version compare: [comparison](version-and-artifact-comparison.md).

## 3. With the REA tools

| Question | Tools |
|---|---|
| Whole-app static analysis (modules, imports, IPC, preload bridge, Electron boundaries, source maps, native addons, routes) | `analyze_javascript_application` (directory or asar; `source_paths` narrows reading; `detail` summary; heap and timeout caps) |
| Choose which members to read | `open_binary` + `inspect_artifact` summary, page member paths with `inspect_analysis_view`, pass chosen `source_paths` |
| Readable source from minified bundles | `recover_javascript_sources` (a Wakaru you supply, Linux x64; output is a new folder you analyse next, nothing executed) |
| Web bundle only | `analyze_web_bundle`, `export_web_scripts` (from a capture) |
| Trace a feature | `trace_application_feature` (seed to reachable graph; be specific, broad bidirectional traces expand through containment), `trace_javascript_semantics` |
| Hardening | `inspect_electron_fuses` (RunAsNode, NodeCliInspect, ASAR integrity, OnlyLoadAppFromAsar) |
| Install-level view | `inspect_desktop_application` (runtime candidates, components, next probes), `audit_release_exposure` (stable check ids; credential markers reported as rule and location only) |
| Changes between builds | `compare_application_versions`, `compare_javascript_export_shapes`, `compare_source_to_bundle` |

Narrowing `source_paths` reduces analysis work; the inventory still reads the archive. Empty `source_paths` is invalid, not "everything". Files outside the selection and their relationships stay Unknown. Header admission for asar has a size limit (default 16 MiB, a runtime setting). Use `integrity_policy: record-and-continue` only when you intend to keep contradictions.

## 4. Evidence and ledger rules

- `ipcMain.handle("x")` found by search is a candidate for an IPC route; reading the handler body makes it an Observation.
- A bundle seen at runtime does not prove each module ran. A name that matches across builds does not mean unchanged code.
- Record fuse values with the reader and version; fuses can differ per platform build.
- Never write "no network calls" from a string search: say what you searched and what scope.
- Source-map text and recovered code are study material under the use boundary, not copy material.

## 5. Effects-ladder level

Static: rung 0 to 1. The analysis never executes JS. Attaching an inspector, hooking Electron or launching the app: rung 2 to 3 with a fuse check first. For your own release use [release exposure audit](../release-exposure-audit.md).

## 6. Pitfalls

- Reading an unpacked folder that no longer matches the asar.
- Treating `nodeIntegration: false` as safe without the preload bridge.
- Calling a dependency's code "the app's".
- Pasting recovered code into a spec.

## 7. Report snippet

> App `<name>` (asar SHA-256 `<hash>`): Electron `<version>`, entry `<main>`, `<n>` IPC handlers (read: `<k>`), preload exports `<n>`, fuses `<list>` (reader `<tool>`). Source map `<present or not>`, embeds source text `<yes or no>`. Dynamic `require`/`eval`: Unknown.

## 8. Legal and safety

Check the licence and terms before studying third-party app code; bundled source is not a grant to reuse it. Own build: rotate any credential a scan finds before anything else. Refused uses: [use boundary](../authorization-and-use-boundary.md).
