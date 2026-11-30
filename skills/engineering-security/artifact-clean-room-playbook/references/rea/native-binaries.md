# Native Binaries: Decompile, Xrefs, Procedures, Strings, Layout

Read when the target is an ELF, PE, Mach-O or raw machine-code image and you must explain one feature. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. When to use

A claim about what compiled code does. If the question is only "what is in this package", stop at the inventory ([artifact-extraction-and-firmware](artifact-extraction-and-firmware.md)). Format-specific facts (hardening, imports, notes) are in [package-and-format-readers](package-and-format-readers.md); Mach-O and Swift in [apple-macho-swift-objc](apple-macho-swift-objc.md).

## 2. Without the engine

1. **Identity and layout**: `artifact_fingerprint.py`, then `file`, `readelf -a`, `objdump -x`, `dumpbin` or `otool` equivalents; `rea_string_triage.py` for leads.
2. **Inventory**: symbols (`nm -D`), imports and exports, sections, strings with offsets; count each before reading.
3. **Seed the feature** from an observable: a literal string, an imported API, an exported name. A string match is a candidate.
4. **Xrefs**: find where the literal's address is used (`objdump -d | grep`, a disassembler's cross-reference list). Name the containing function, then its callers and callees one level at a time.
5. **Read one function**: assembly first, decompiled text second. Keep the assembly lines you rely on; write the behaviour as input, condition, output, effect.
6. **Constants and tables**: read the data bytes (offset, width, endianness) rather than trusting a decompiler's guess.
7. **Value flow**: follow where an argument comes from by hand, marking each hop static.

## 3. With the REA tools

| Question | Tools |
|---|---|
| What is here? | `binary_overview`, `list_segments`, `list_documents`, `list_architectures`, `inspect_native_load_image`, `list_procedures`, `list_names`, `list_strings` |
| Find by pattern | `search_procedures`, `search_strings`, `search_bytes`, `read_bytes`, `address_to_file_offset` |
| Understand one function | `analyze_function` (summary dossier is retained), `procedure_pseudo_code`, `procedure_assembly`, `procedure_info`, `read_function_instructions`, `batch_decompile` for a bounded set |
| Who calls what | `xrefs`, `find_xrefs_to_name`, `procedure_callers`, `procedure_callees`, `procedure_references`, `get_call_graph`, `trace_call_path`, `build_call_path`, `resolve_containing_procedure`, `resolve_native_call_targets`, `trace_feature` (literal search, then xrefs) |
| Where does a value come from | `trace_native_values`: recovered static dependencies, not measured runtime values |
| Types and APIs | `inspect_native_api`, `inspect_native_instruction`, `inspect_native_data_type` |
| Notes | `annotate_native_function` (rename, prototype, comment with readback), `set_address_name`, comments, bookmarks, `goto_address`, `get_navigation_context` |

**Providers** (bring your own; commercial tools must be lawfully obtained, no keys or cracks): Ghidra, Hopper, IDA, Kuna (cached whole-program export), Cutter, JEB, `objdump`, Rizin. Choose with `provider_id`; if several fit, the session reports an ambiguous selection rather than guessing. A decompiler's output differs between providers: record which one.

**Ghidra operations**: the engine opens a private fingerprinted copy and never saves the original database; startup has a deadline (about five minutes by default); long programs can be checkpointed between processes; analyzers, heap and value-flow limits are settings ([setup](setup-config-and-environments.md)); NativeAOT, MIPS, PowerPC, RISC-V, DOS and console lanes need their extra loaders. Annotation writes mutate the analysis database only in fresh-import sessions; reused projects are read-only.

## 4. Evidence and ledger rules

- Cite the record id (or command and offset) for each claim; a decompiled line is an Observation of the analyser's output, never of the source.
- `null` or an empty xref list is not absence: indirect calls, tail calls, dispatch tables and unanalysed regions stay Unknown. Say which direction and depth you searched.
- Counts from `list_procedures` are inventory of the provider, not a census of all code.
- Never paste pseudocode or names from the decompiler into a spec: [observer-builder separation](../observer-builder-separation.md).

## 5. Effects-ladder level

Rung 1 (analyse). Annotation is a write to the analysis database, not to the target. Observing registers or memory live is rung 3: [runtime](runtime-instrumentation-frida-gdb-rizin.md).

## 6. Pitfalls

- A symbol name proves a name, not unchanged or reachable code (stripped, packed or renamed builds differ).
- High entropy suggests packing: write "packed or encrypted candidate".
- Wrong architecture or base address makes every xref wrong; confirm from headers or write down the assumption.
- Comparing two decompiler runs with different settings.

## 7. Report snippet

> Feature X: entry candidate `<symbol or address>` found from string `<id>`; one-level callers `<n>`, callees `<n>` (indirect calls unresolved). Behaviour (observed in assembly `<offsets>`): `<input -> condition -> output>`. Not established: `<dynamic target, runtime values>`.

## 8. Legal and safety

Analysis engines parse untrusted input with your permissions: use a disposable folder. Reimplementation needs a spec and an observer-builder split; protected code and assets are not copied. Refused purposes: [use boundary](../authorization-and-use-boundary.md).
