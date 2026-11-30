# Per-Target Playbooks

Read after the gate and fingerprint, to choose steps for the artifact in front of you. Sources: [sources.md](sources.md) · Last verified 2026-11-30

Every playbook follows one spine: **identity, container inventory, declared metadata, strings and resources, structure, one traced feature**, writing ledger rows as you go. Count first, page second, and name what you skipped. Tools below are examples of the class; use what is installed. With REA connected, its tools replace the command-line fallbacks and keep the same ledger discipline.

## 1. Native binaries (ELF, PE, Mach-O)

- Identity and architecture from `artifact_fingerprint.py`; high-entropy blocks suggest packing, so say "packed or encrypted candidate", not "packed".
- Overview: sections, imports and exports, linked libraries, build identifiers; then strings; then one function and its callers and callees.
- Fallbacks: `file`, `strings`, `objdump -x -d`, `readelf -a`, `otool -L -tV`, a disassembler or decompiler.
- Go, Rust and NativeAOT binaries embed runtime metadata that survives stripping: use it, but a symbol name proves a name, not that the code is unchanged or reachable.
- Pseudocode is a rendering by the analyser. Record it as an Observation of the analysis output, never as the original source, and never paste it into a spec.
- Metadata the analyser does not support is a Gap, not "absent".

## 2. .NET and JVM

- Read metadata without loading the assembly or class: types, members, references, resources. Never claim the code was loaded or ran.
- Fallbacks: `ilspycmd` or a metadata viewer for .NET; `javap -v`, jadx for JVM and Android.
- Mark the managed and native boundary (P/Invoke, JNI) explicitly; calls across it are Gaps unless the native side is analysed too.
- NativeAOT .NET is native: use the native playbook.
- Obfuscated names make structure harder, not behaviour: trace one feature from an observable (a string, a resource, an endpoint).

## 3. Electron, Node and JS bundles

- Inventory the asar with `archive_inventory.py`; unpacked members live in a sibling folder and may no longer match integrity digests after re-signing; record and continue.
- Read fuses and source maps with `exposure_checks.py` (own build) or the same reads for study: fuses say which debug routes are even possible.
- Choose source paths deliberately; dependencies are not analysed unless you add them.
- Compare versions with strong identity first (content digest, source-map identity), then structure; a static difference is a candidate change, not a cause.
- Single-file runtimes (Node single-executable, Bun, Deno, PyInstaller): the payload is an archive appended to a loader; inventory it, treat the loader as the prefix. Embedded environment or certificate material may appear: do not copy values into notes.

## 4. Web pages and bundles

- Test only pages you may test. Prefer passive capture; origins outside the allowlist are counted as excluded, so read that count before writing "the page calls no other API".
- Save a bundle for static work: scripts, source maps, a HAR. Derive endpoints from observed requests, not from string matches alone.
- Describe API shape as names, methods, status classes, value-free body shapes. Every template or merged parameter is an Inference.
- State derived from reads before the first related write is the only state you may call observed.

## 5. Android and Apple bundles

- Unpack by listing, not launching. Android: manifest (package, permissions, components), then class search, one class and method, then incoming static references. Apple: Info.plist, entitlements, resources, linked libraries.
- Fallbacks: `apktool`, `aapt2 dump`, jadx; `plutil -p`, `codesign -d --entitlements -`, `otool -L`.
- Reflection, dynamic loading and JNI registration stay Unknown. A shrinker mapping file maps names but may not belong to this build: check the identity before relying on it.
- Library roles inferred from path conventions are not parsed facts. System libraries resolved by the OS cache are undetermined.
- Never install or launch on a device you did not clear for the purpose; that is rung 2 or 3.

## 6. Firmware

- Entropy triage first, then vector tables and header magics, then region listing; extraction goes into a new empty folder and each extracted file becomes its own artifact with its own fingerprint.
- Fallbacks: `binwalk`, `unblob`, `7z l`, `file`.
- No emulation by default. Credentials or keys found in a firmware image are reported by rule id and location; never reuse them against a device or a service.
- Vendor firmware often carries licence texts: record them for the licence table.

## 7. Packet captures, HAR, traces

- Work on saved files only. Field discovery first, then filtered, paged reads; page exhaustion is not network completeness, and an unfiltered read of a large capture is not "everything".
- Protobuf or custom binary without a schema stays raw: report field numbers, wire types and lengths, not meanings you cannot support.
- Record session identifiers, tokens and cookies as redacted shapes. Tie each protocol rule in the spec to capture ids.
- Fallbacks: `tshark -r`, `capinfos`, a HAR viewer.

## 8. Anything else (wasm, smart contracts, SQLite files, model files, installers)

Use the container inventory and metadata steps, then the narrowest dedicated inspector available. A selector, signature or declaration found by static reading is an inferred candidate; a model file declares tensors and metadata, not behaviour.

## 9. Comparing two versions

Compare like with like: complete, compatible page or member sets; identity tiers from digest to structure. Absence of a call path with an incomplete frontier is Unknown. A name that matches across builds does not mean unchanged code; compare bodies as independent evidence, and leave auto-generated names out of matching.
