# Package and Format Readers

Read when the question is about one named file format, not about program behaviour: pick the narrowest reader, then climb to a general playbook. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. When to use

You have a file whose type you identified by its magic bytes (not its extension) and you want facts a dedicated reader gives cheaply. Every reader here is static: it never runs the file. A declared field is a declaration, not behaviour.

## 2. Procedure

1. `artifact_fingerprint.py FILE` for type, size, hash and entropy.
2. Look the type up below; take the manual route when no engine is connected.
3. Write one ledger row per fact with the reader and its version; unsupported or truncated input is a Gap (`failure_kind`, see [recovery](connection-recovery-and-failure-kinds.md)), not "clean".

## 3. Native diagnostics (no disassembler needed)

| Question | Manual | REA tool |
|---|---|---|
| Sections, segments, flags | `readelf -a`, `objdump -x`, `dumpbin /headers` | `inspect_binary_layout`, `inspect_with_objdump` |
| Hardening (PIE, NX, RELRO, canary, signing) | `checksec`-style readers, `readelf` | `inspect_binary_hardening` |
| Imports, exports, init and fini tables | `nm -D`, `objdump -T`, `llvm-readobj` | `inspect_native_exports`, `inspect_native_initializers` |
| ELF notes, debug link, needed libraries, unwind ranges | `readelf -n -d -wf` | `inspect_elf_notes`, `inspect_elf_debug_link`, `inspect_elf_dependencies`, `inspect_elf_unwind_ranges` |
| PE imports, certificates, load config, overlay, resources, unwind | `pefile` scripts, `signtool`, `rizin` | `inspect_pe_imports`, `inspect_pe_certificates`, `inspect_pe_load_config`, `inspect_pe_overlay`, `inspect_pe_resources`, `inspect_pe_unwind_ranges` |
| DWARF compilation units | `llvm-dwarfdump --show-section-sizes` | `inspect_dwarf_units` |
| Kernel module or kernel config | `modinfo`, `/proc/config.gz` copy | `inspect_kernel_module`, `inspect_kernel_build_config` |
| Crash artifacts | `lldb`, `gdb` on a core file, `.ips` as JSON | `inspect_recorded_crash`, `inspect_apple_ips` |
| Windows shortcut | a `.lnk` parser | `inspect_windows_shortcut` |
| Entropy, rule hits | `ent`, `yara -r` | `inspect_byte_entropy`, `inspect_yara_matches` |
| Anything else | `rizin -c` read-only commands | `execute_rizin_command` (no write flags) |

Cautions: a signature is listed, not verified; an absent table is not absent behaviour; YARA hits are leads; entropy is a hint.

## 4. Language runtimes and packages

| Format | Manual route | REA tool |
|---|---|---|
| Go binary | `go version -m BIN`, build info, module list | `inspect_go_binary` |
| Rust binary | `cargo-auditable` data, panic strings | `inspect_rust_binary` (includes a CycloneDX view) |
| GPU code objects | vendor `readelf` variants | `inspect_gpu_code_objects` |
| Model weights (GGUF, safetensors) | header JSON reader | `inspect_model_artifact`: declares tensors and metadata, not behaviour |
| Unity IL2CPP metadata | metadata dumpers | `inspect_il2cpp_metadata` |
| LabVIEW, Python bytecode, Erlang BEAM, V8 code cache | format dumpers (`dis`, `beam_lib`) | `inspect_labview_artifact`, `inspect_python_pyc`, `inspect_erlang_beam`, `inspect_v8_code_cache` |
| Debian, NuGet, VSIX | `ar x`, `unzip -l`, read the manifest | `inspect_deb_package`, `inspect_nuget_nupkg`, `inspect_vsix_package` |
| Maven or Gradle metadata | read `pom.xml`, `.module` | `inspect_maven_gradle_metadata` |
| OCI image layout | `skopeo inspect`, `tar -tf` on blobs | `inspect_oci_image_layout` |
| SQLite database | `sqlite3 -readonly FILE .schema` on a copy | `inspect_sqlite_database` |
| Windows event log, Playwright trace | `evtx_dump`, unzip the trace | `inspect_evtx_archive`, `inspect_playwright_trace` |
| OpenAPI or GraphQL schema | read the file | `inspect_api_contract` |

Always work on a copy for SQLite (opening can create journal files) and never load a model or run a package's install scripts.

## 5. Evidence rules

- Quote declared versions and names as declarations ("the manifest declares"), never as behaviour.
- Dependency lists from a package are inputs for the licence table: [licence allowlist](../licence-allowlist.md).
- A reader that returns a partial page says so; do not summarize beyond what was paged.

## 6. Effects-ladder level

Rung 0 to 1. The readers parse hostile input in a trusted engine; use the work folder rules from the [effects ladder](../effects-ladder-and-safe-execution.md).

## 7. Pitfalls

- Trusting an extension. Trust magic bytes, then confirm with a second reader.
- Taking a CycloneDX list as a vulnerability verdict.
- Reading a SQLite file in place and changing its timestamps or journal.

## 8. Report snippet

> `<file>` (SHA-256 `<hash>`) identified as `<format>` by magic bytes. Reader `<tool and version>` declares `<fields>`; coverage `<complete or partial>`. No behaviour is claimed from these declarations.

## 9. Legal and safety

Package metadata and model files may carry licence terms that restrict use; record them. Scanning a model or database holding personal data keeps the output private.
