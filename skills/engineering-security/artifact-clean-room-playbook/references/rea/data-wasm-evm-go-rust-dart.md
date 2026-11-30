# Data and Special Runtimes: Packets, Signals, WASM, EVM, Go, Rust, Dart

Read when the target is a saved network or signal recording, a WebAssembly module, smart-contract bytecode, or a Go, Rust or Dart/Flutter binary. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. When to use

Specialised formats where a dedicated reader beats a general disassembler. All work is on saved files; nothing is captured live or executed.

## 2. Packets and signals

**Without the engine**: `capinfos`, `tshark -r FILE -T fields -e ...` with a display filter; protocol statistics before payloads. Logic-analyzer recordings: `sigrok-cli -i FILE -P <decoder>`. Page results; an unfiltered read of a large capture is not "everything".
**With REA**: `inspect_packet_fields` (field discovery) then `inspect_packet_capture` (filtered, paged reads; TShark 4.x under resource limits); `inspect_pcap_capture`, `inspect_pcap_client` (capinfos and tshark facts); `inspect_signal_decoders` then `decode_signal_recording` (sigrok-cli 0.7.2); HAR and similar: [web capture](web-capture-and-webmcp.md).
**Rules**: recordings only, no live capture. Protobuf or custom binary without a schema stays raw: report field numbers, wire types and lengths, not meanings. Tokens, cookies and session ids are redacted shapes. Tie each protocol rule in a spec to capture ids.

## 3. WebAssembly

**Without**: `wasm-objdump -x`, `wasm2wat` (WABT); list imports, exports, memories, tables, custom sections (`name`, `producer`). Imports are the module's boundary to the host.
**With REA**: `inspect_wasm_artifact`; `compare_wasm_interfaces` for two modules' import and export shapes.
**Rules**: an export name is a declaration; behaviour needs the code or a run. A custom `name` section is optional and unreliable. Fully static: never instantiate the module.

## 4. EVM bytecode

**Without**: disassemble the bytecode; the dispatcher compares four-byte selectors, so list `PUSH4` constants and look them up in public signature registries.
**With REA**: `inspect_evm_interface` returns inferred selectors and mutability.
**Rules**: selectors and mutability are inferred candidates; a name from a registry is a collision-prone guess. No transactions, no node calls, no keys.

## 5. Go and Rust

**Without**: `go version -m BIN` for module and build info; pclntab-aware tools recover function names even when stripped; Rust: panic and path strings, `cargo-auditable` section when present.
**With REA**: `inspect_go_binary`; `inspect_rust_binary` (dependency list, CycloneDX view); function work continues in [native-binaries](native-binaries.md).
**Rules**: embedded module versions are declarations; a dependency present is not a dependency called. A vulnerability scanner hit on a list is a lead.

## 6. Dart and Flutter

**Without**: Android: `libflutter.so` and `libapp.so` mark Flutter; the engine identity and snapshot hash tie the build to a Dart/engine revision; assets sit in `flutter_assets`.
**With REA**: `identify_flutter_build`, `inspect_dart_aot`.
**Rules**: AOT snapshots hide most structure; record what the snapshot declares and mark behaviour Unknown, or trace from strings and network evidence. The Java side is thin.

## 7. Evidence and ledger rules

- Each row: reader and version, input hash, whether the read was complete or paged, filter used.
- Declared field is a declaration; inferred candidate is an Inference; absence needs a search boundary.
- Keep payload values out of notes; keep names, shapes and counts.

## 8. Effects-ladder level

Rung 0 to 1. The readers (TShark, sigrok, WABT, the EVM decoder) parse hostile input with your permissions. Executing a WASM module, sending a transaction or replaying traffic is rung 2 or higher and a separate request.

## 9. Pitfalls

- Reading a PCAP's decrypted view as proof of key possession.
- Assuming a wasm export's name states what it does.
- Trusting registry names for selectors.
- Treating signal decoder output as protocol truth when the decoder settings (baud, polarity) were guessed.

## 10. Report snippet

> `<capture>` (SHA-256 `<hash>`), `<n>` packets, filter `<expr>`, paged `<k>` of `<n>`. Observed protocols `<list>`; unknown payload fields `<count>` (raw). Not established: sender identity, encrypted payload content.

## 11. Legal and safety

Recordings may hold personal data or credentials: private by default. Intercepting traffic you are not entitled to is outside the boundary; replaying or testing against live systems is rung 4 and refused without the owner's authorization.
