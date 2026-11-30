# Managed Code: .NET and JVM

Read when the target is a .NET assembly, a Java archive, a Maven or Gradle project artifact or a JEB project. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. When to use

Managed code keeps rich metadata (types, members, references, resources), so most questions are answered from metadata without loading anything. Android DEX is in [android-apk-adb](android-apk-adb.md); NativeAOT output is native code: use [native-binaries](native-binaries.md).

## 2. Without the engine

**.NET**
1. Identify: a PE with a CLR header (`artifact_fingerprint.py` flags it). Single-file bundles carry the assemblies in an appended archive: list them first ([extraction](artifact-extraction-and-firmware.md)).
2. Read metadata only: assembly references, type and method tables, custom attributes, embedded resources. Tools: `monodis`, `ilspycmd`, a metadata viewer. Do not open the assembly in anything that runs static constructors.
3. Trace one feature from a user-string or resource to the method that loads it, then callers via member references.
4. P/Invoke declarations list native imports; each is a boundary: the managed side proves the call, not the native behaviour.

**JVM**
1. `unzip -l`, then `javap -v -p` for class members, manifest and service files for entry points.
2. jadx (decompiler) or `javap -c` for bytecode; Maven or Gradle metadata gives declared dependencies and versions.
3. JNI `native` methods and reflection are boundaries and Unknowns until the other side is analysed.

## 3. With the REA tools

| Question | Tools |
|---|---|
| What is this assembly | `inspect_managed_artifact` (summary plus references, resources and attributes views) |
| Types, methods, member references, call edges, field accesses, user strings | `inspect_managed_members` |
| Where does it cross into native | `inspect_managed_native_boundaries`; `verify_managed_native_boundaries` checks the declared edges against the native evidence you retained |
| Compare builds | `compare_managed_members` (takes two assembly paths) |
| Whole-application structure | `project_managed_application_graph` from retained inventory |
| Readable source for study | `import_managed_reconstruction` with a decompiler you supply (`ilspycmd`, configured by path); the output is analysis text |
| JEB projects | `open_jeb_project`, `list_jeb_units`, `decompile_jeb_item`, `inspect_jeb_client` (your JEB licence, a local MCP endpoint you configure) |
| Java build metadata | `inspect_maven_gradle_metadata` |

NativeAOT: a ready-to-run-format parser lists runtime metadata and an optional Ghidra add-on can add types and pseudocode (Linux); both give analysis output, not the original C#. Mark every managed fact from the tools as Observation of metadata; mark decompiled text as analysis output.

## 4. Evidence and ledger rules

- Never write "the code loaded" or "ran" from metadata: the tools do not load or execute assemblies.
- Obfuscated names make structure harder, not behaviour: anchor on strings, resources, attributes and call shape, not names.
- A call edge from metadata is a static candidate; virtual dispatch, reflection, dependency injection and plugin loading leave edges Unknown.
- Name the decompiler and its version; two decompilers disagree.
- Keep managed and native evidence in separate ledger rows with an explicit boundary row between them.

## 5. Effects-ladder level

Rung 1. Loading an assembly into a debugger, running it, or attaching a profiler is rung 2 or 3 and a separate request: [effects ladder](../effects-ladder-and-safe-execution.md).

## 6. Pitfalls

- Opening a sample in an IDE that restores NuGet packages or builds: that executes build scripts.
- Treating a decompiled name as the author's name.
- Assuming a P/Invoke target is the library you have on disk.
- Calling a single-file bundle "one assembly".

## 7. Report snippet

> Assembly `<name>` (SHA-256 `<hash>`), runtime `<declared>`, `<n>` types, `<m>` P/Invoke edges (boundaries, native side `<analysed or not>`). Feature X: string `<id>` loaded by `<member>` (member references), called from `<n>` sites; reflection use `<seen or unknown>`.

## 8. Legal and safety

Decompiling is analysis of a licensed copy: the use boundary decides what you may do with the result. Protected or licensed code is not reproduced; a rebuild goes through a spec: [behaviour spec](../behaviour-spec-and-provenance.md). JEB and other commercial decompilers need a licence you hold; no cracked copies.
