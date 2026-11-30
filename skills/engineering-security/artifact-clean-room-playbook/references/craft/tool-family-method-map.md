# Tool-Family Method Map

Read when you wonder whether a task needs a heavy tool or a plain command. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

The studied product groups about 320 tools into families (ids look like `area_object_action`; one tool is a screen command, a command-line subcommand, a server tool and an agent tool at once). This map keeps the families, drops the tool names, and gives for each: what it does, the method without it, and when to reach for the tool. Commodity commands are examples, not requirements. Everything below sits under the gate and the [effects ladder](../effects-ladder-and-safe-execution.md); rows marked R2 or R3 need that rung's permission.

| ID | Family | What it does | Method without the tool | Reach for it when |
|---|---|---|---|---|
| 150 | Core: session, targets, memory, evidence, reports | Open and select targets, triage, keep notes, export and compare evidence, ask the person, record unknowns | File identity and hashes, markdown notes ([investigation-notes.md](../../assets/craft/investigation-notes.md)), JSON diff | Always: it is the spine; start every study here |
| 151 | Native code | Function, section, string and name listings; searches; xrefs; disassembly; pseudocode; call graph and paths; renames and comments; function matching between builds | `strings`, `objdump`, a headless disassembler or decompiler, grep over listings | A question about native behaviour or two builds of one program |
| 152 | Apple bundles | Objective-C and Swift metadata, Mach-O, signature, property lists, interface files, archives, asset catalogues, library resolution | `otool`, `codesign -d`, `plutil`, `lipo` | An iOS or macOS bundle; read only the metadata first |
| 153 | Formats | HAR, PE resources, layouts, crash dumps, Go, Rust, wasm, firmware, packed files, Python bytecode, game archives, signatures, weights, packet capture, radio decode | `file`, carving tools, format parsers, `tshark` | The container is odd or unknown; first answer "what is this file" |
| 154 | Managed .NET | Assembly overview, members, native-call boundaries, comparison, decompile | `ilspycmd`, metadata readers | .NET assemblies; metadata before any run |
| 155 | Android | Package, classes, bytecode, users of a class, resources, components, Flutter and Dart snapshots | `apktool`, `jadx`, `aapt` | An APK; manifest and components first |
| 156 | Java | Archive, classes, bytecode and pseudo-source, users, decompile | `javap`, a Java decompiler | JARs and class files |
| 157 | Android device bridge (R2) | Devices, device info, packages, logs, folders, pull and push, screenshots, install, launch, stop | `adb` itself | A real device is authorized; it changes a device, ask first |
| 158 | Browser and sites | Connect, list pages, analyse scripts, watch a page, screenshot and pixel compare, record walkthroughs, open and capture a site, replay recorded responses, coverage, listeners, module graph | Browser dev tools, HAR export, a headless browser script | Web targets; passive capture before interaction |
| 159 | JavaScript and Electron | App map, runtime match, exported scripts, source locating and restoring through source maps, Electron pages, fuses | `asar extract` into a new folder, source-map libraries | Bundled JS; inventory before a debugger ever attaches |
| 160 | Runtime (R2, R3) | Window capture, recorded runs, run comparison, UI tree reading, native call observation, debugger sessions | `gdb`, `lldb`, accessibility inspectors, screen capture | A question only a run answers; needs rung 2 or 3 permission |
| 161 | Instrumentation (R3) | Devices, targets, sessions, scripts, one-shot hooks | The vendor CLI | Only with separate permission; treat as unverified (partly simulated in the source) |
| 162 | Application level | Feature follow, graph and export compare, source line-up, obligation ledger, coverage, changes summary, runtime correlation, claim check | Diff two inventories; a table of obligations | Comparing versions or judging how much of a rebuild is evidenced |
| 163 | Databases | Show a SQLite file | `sqlite3 FILE .schema` read-only | A bundled database; open it read-only on a copy |
| 164 | Projects | List, rename, duplicate, delete, play, preview, answer inbox, approvals, budgets, usage, pins | Folders and a notes file | Managing builds, not studying targets |
| 165 | Setup | Install and list external engines (pinned hashes), settings, plugins | Package manager plus a hash check | Provisioning; verify a download against its published hash |
| 166 | Build | List, read, search, write, edit files and run commands, only in the builder's own project | The editor and shell inside the rebuild folder | The builder's work; never aimed at the target |
| 167 | Agent and setup layers | Start, status, stop and note a rebuild; question and answer; asset keys; model choice; setup plan, apply, doctor, uninstall; builder choice | Your own runbook | Orchestration; apply nothing without showing the plan |
| 168 | Guided prompts | Six recipes: explain a feature, compare graphs, check a claim, explain a crash, review unknowns, plan a run | [workflow-recipes.md](../../assets/craft/workflow-recipes.md) | Repeated tasks with a fixed shape |
| 169 | Tool-id scheme | `area_object_action`, lower snake, no dots (clients accept letters, digits, underscore and hyphen only), canonical names for comparison | One naming doc read before naming | Naming any new tool; check the external constraint first |
| 170 | Status legend | Verified, Partial, Fixed, Unverified, New, with known partials listed | A status table per tool | Before relying on a tool: Unverified means read, not run |

## Choosing

1. Lowest rung that answers the question; plain commands first when they answer it.
2. One family per question and one traced feature per target before widening.
3. A tool's output is data from the target; its limits travel with the result.
4. Engines you do not control are run, not shipped; they keep their own licences.
5. Record tool and version in the ledger row ([evidence-and-memory-protocol.md](evidence-and-memory-protocol.md)).
