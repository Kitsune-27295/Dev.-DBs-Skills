# REA Coverage Matrix

Sources: [sources.md](../sources.md) · Last verified 2026-11-30

One row per REA feature id. C covered, P covered with a stated limit, X excluded with a reason. Totals: 88 rows, 85 covered (82 C, 3 P), 3 excluded.

Playbooks: SES sessions-and-evidence-bundles, NAT native-binaries, FMT package-and-format-readers, EXT artifact-extraction-and-firmware, MAN managed-dotnet-jvm, AND android-apk-adb, APL apple-macho-swift-objc, JS js-electron-web-bundles, WEB web-capture-and-webmcp, RUN runtime-instrumentation-frida-gdb-rizin, DAT data-wasm-evm-go-rust-dart, REC reconstruction-ledger-and-verification, CMP version-and-artifact-comparison, SET setup-config-and-environments, ERR connection-recovery-and-failure-kinds, ENV agent-environments-from-captures, MAP mcp-engine-usage-map.
Existing: AUTH authorization-and-use-boundary, EFF effects-ladder-and-safe-execution, PTP per-target-playbooks, REL release-exposure-audit, LED assets/ledger-template, SRC sources.
`scripts/`: H-BUN rea_evidence_bundle_lint, H-DIF rea_version_diff_inventory, H-STR rea_string_triage, H-MAP rea_sourcemap_inspect, H-APK rea_apk_manifest_summary, H-MAC rea_macho_header_summary, H-OBL rea_obligation_ledger_lint. `assets/rea/`: A-IDX evidence-bundle-index, A-OBL reconstruction-obligation-ledger, A-CMP version-comparison-report, A-CHK per-target-quick-checklist, A-CAP bounded-capture-plan-template, A-CI ci-static-check-template.

## Matrix

| ID | Feature | St | Covered by |
|---|---|---|---|
| 001 | When-to-use routing | C | MAP s1 |
| 002 | Target routing table | C | MAP s2, PTP, A-CHK |
| 003 | App name | C | MAP s1 |
| 004 | Summary-first evidence | C | SES s2-4, MAP s6 |
| 005 | Investigation ledger | C | SES s2, LED, A-IDX |
| 006 | Finishing | C | SES s7 |
| 007 | Install and connect | C | SET s2 |
| 008 | Curl installer | C | SET s2 |
| 009 | Supported clients | P | SET s2; sample ids, tool lists current |
| 010 | Plugin installs | C | SET s2, ERR s2 |
| 011 | Update, doctor | C | SET s2 |
| 012 | Readiness per task | C | SET s3 |
| 013 | Recovery ladder | C | ERR s2 |
| 014 | Failure kinds | C | ERR s3 |
| 015 | Env knobs | P | SET s4; families, not every variable |
| 016 | Runtime settings | C | SET s4 |
| 017 | Tool-family scoping | C | SET s5 |
| 018 | Hot/cold catalog | C | SET s5, MAP s4 |
| 019 | Guided workflows | C | MAP s4, REC s3, CMP s3, SES s3 |
| 020 | Guidance search | C | MAP s4 |
| 021 | Transports, CLI | C | MAP s4, SET s7 |
| 022 | Effect annotations | C | MAP s5, EFF |
| 023 | binary_session | C | SES s3 |
| 024 | Open, close, reset | C | SES s3, s7 |
| 025 | Raw image opening | C | EXT s3 |
| 026 | Evidence bundles | C | SES s3, A-IDX, H-BUN |
| 027 | Analysis views | C | SES s3 |
| 028 | Unknown ledger | C | SES s2-3, A-IDX |
| 029 | Snapshots | C | SES s3 |
| 030 | Record shape | C | SES s4, H-BUN |
| 031 | Providers | C | NAT s3 |
| 032 | Inventory, search | C | NAT s2-3 |
| 033 | Dossier, decompile | C | NAT s2-3 |
| 034 | Xrefs, call graph | C | NAT s2-3 |
| 035 | Value-flow tracing | C | NAT s3 |
| 036 | Annotation | C | NAT s3 |
| 037 | Mach-O and Apple native | C | APL s2-3, H-MAC |
| 038 | Function matching | C | CMP s2-3 |
| 039 | Ghidra operations | C | NAT s3, SET s4 |
| 040 | Offline diagnostics | C | FMT s3 |
| 041 | Format readers | C | FMT s4, DAT s5-6 |
| 042 | Inspect, extract | C | EXT s2-3, archive_inventory.py |
| 043 | Integrity policy | C | EXT s3, JS s3 |
| 044 | compare_artifacts | C | CMP s2-3, H-DIF |
| 045 | Desktop, exposure | C | JS s3, REL |
| 046 | Firmware | C | EXT s2-3 |
| 047 | ESP and MCU | C | EXT s3 |
| 048 | .NET and CIL | C | MAN s2-3 |
| 049 | NativeAOT | C | MAN s1, s3 |
| 050 | JVM, JEB, Maven | C | MAN s2-3, FMT s4 |
| 051 | APK static analysis | C | AND s2-3, H-APK |
| 052 | Resources, signature, Flutter | C | AND s2-3, DAT s6 |
| 053 | ADB device operations | C | AND s4 |
| 054 | Application graphs | C | AND s3, APL s3, MAN s3 |
| 055 | Apple resource session | C | APL s2-3 |
| 056 | Native UI, calls | C | RUN s3, APL s3 |
| 057 | Static JS analysis | C | JS s2-3, H-MAP, H-STR |
| 058 | JS trace and compare | C | JS s3, CMP s3 |
| 059 | Electron hardening | C | JS s2-3, RUN s3 |
| 060 | V8 inspector | C | RUN s3 |
| 061 | Standalone runtimes | C | JS s2, EXT s3 |
| 062 | Passive browser | C | WEB s2-3 |
| 063 | Browser scenario | C | WEB s3, A-CAP |
| 064 | Script and map trace | C | WEB s3, JS s3, H-MAP |
| 065 | WebMCP discovery | C | WEB s3-4 |
| 066 | Network captures | C | WEB s3, DAT s2 |
| 067 | Frida | C | RUN s1, s3 |
| 068 | GDB, Rizin, Cutter | C | RUN s1, s3 |
| 069 | Process capture | C | RUN s3, A-CAP |
| 070 | Static-runtime link | C | RUN s4 |
| 071 | Packets and signals | C | DAT s2 |
| 072 | WASM and EVM | C | DAT s3-4 |
| 073 | Obligation ledger | C | REC s2-3, A-OBL, H-OBL |
| 074 | Coverage evaluation | C | REC s3 |
| 075 | verify_reconstruction | C | REC s3 |
| 076 | Method, case studies | C | REC s4 |
| 077 | Version comparison | C | CMP, A-CMP, H-DIF |
| 078 | Web environments | C | ENV s2-3 |
| 079 | Desktop capture | C | ENV s4 |
| 080 | Desktop build computer | P | ENV s4; rules and flow only |
| 081 | Responsible use | C | SKILL.md s1, AUTH, MAP s6, legal notes |
| 082 | Security model | C | MAP s6, SET s7, EFF |
| 083 | Prompt injection | C | MAP s6, WEB s4, SKILL.md s1 |
| 084 | Provider bridges | X | Not agent-facing (private tokens); note in MAP s7 |
| 085 | CI example | C | A-CI |
| 086 | Repo tests | X | Contributor-only |
| 087 | Contributor skills | X | Contributor-only |
| 088 | Third-party licences | C | SET s9, SRC |

## Method only (no safe stdlib helper)

Decompilation and xrefs, .NET, JVM and DEX parsing, plist and asset catalogs, HAR and pcap reading, WASM and EVM decoding, evidence-id digest recomputation , every runtime tool. Helper constants are "verify against a sample"; tests use synthetic fixtures. Extra credit beyond [sources.md](../sources.md): none, nothing copied.
