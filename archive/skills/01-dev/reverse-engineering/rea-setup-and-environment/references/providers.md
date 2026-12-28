# External tools REA uses: install, configure, verify, plan B

Read when a `binary_session` entry, `rea doctor --provider <id>` or an error says a provider or helper tool is missing, when the owner asks "set up Ghidra / IDA / Hopper / Kuna / JEB / JADX / Apktool / adb / GDB / Frida for REA", or when you must decide what the owner has to install by hand and under which licence.

## Contents
- The ground rules
- Choosing a native provider
- Support matrix by host
- Ghidra with a JDK
- Hopper
- IDA
- JEB
- Kuna
- Android: JADX, Apktool, adb
- Debuggers and runtime: GDB, Rizin, Cutter, Frida
- Browsers and Electron
- Other helper tools
- Plan B when nothing is installed

## The ground rules

1. **REA never installs or licenses the engines.** The setup does not install Node, npm, Homebrew, Java, Ghidra, IDA, JEB, JADX, Kuna, Binwalk or Unblob. The one exception is Hopper, which `rea setup` may install on macOS and some Linux distributions after a **separate** approval (`--install-hopper`). You propose the steps; the owner approves each install and accepts each vendor's terms.
2. **Commercial engines are the owner's licence:** IDA (Hex-Rays), Hopper and JEB. REA's MIT licence gives no right to them, and REA provides no key or activation. Never script, bypass or automate a vendor's licence or registration dialog. JEB's EULA also restricts publishing decompiled code.
3. **All paths absolute**, in the style of the OS REA runs on. Persist the common ones with `rea config --set NAME=VALUE` or put them in the client registration (`environment-variables.md`).
4. Every provider has a free first check: `rea doctor --provider <id> --json` (ids `hopper`, `ghidra`, `ida`, `jadx`, `kuna`, `desktop_build`) and, inside the client, `binary_session` with `{}` then `result.tool_availability` (per-operation availability, reason and remediation). The doctor reports **this terminal's** environment; the server uses the client's registration environment. They can differ.
5. Read the per-tool outcome code: `not_configured`, `executable_missing`, `runtime_missing`, `runtime_unavailable`, `unsupported_host`, `unsupported_version`, `version_unresolved`, `invalid_configuration`/`open_options_invalid`, plus target codes `target_kind_unsupported`, `target_format_unsupported`, `architecture_unsupported`. The first four mean "install or point at it", `unsupported_*` means "use another provider or host".
6. REA records the executable's version and hash in Evidence. It checks versions by running the tool (`--version`), with fixed timeouts, and does not authenticate the publisher.

## Choosing a native provider

- Providers that can open a native program: `hopper`, `ghidra`, `ida`, `kuna`. Android uses `jadx` (and `apktool` for resources); JEB has its own tools.
- Selection order: `provider_id` on `open_binary` or `--provider` on the CLI, then `REA_ANALYSIS_PROVIDER`, then `auto`. `auto` picks a provider only when exactly one usable provider supports the target. Two or more give `capability_unavailable` with `selection_reason: "ambiguous"` and `details.candidate_ids`: **ask the owner or choose explicitly; there is no built-in preference.** A default selector that no provider can serve just yields no binding.
- With **no** provider set up, `open_binary` and `inspect_artifact` still identify files and inspect packaged apps (Electron, .NET, Python, Bun, Deno), and about forty target-free inspectors work offline. Static JavaScript/Electron analysis needs only Node (plus `ps` from procps on Linux and the Swift toolchain or packaged helper on macOS).
- Operation coverage differs: Ghidra on Windows is read-only (annotations and renames unavailable); Kuna offers 13 read operations; Hopper 36 including 6 edits; IDA 14 and no direct callers; JEB 4 tools. Use `binary_session` rather than a remembered list.

## Support matrix by host

| Host | Works | Does not |
|---|---|---|
| Linux x64 | Ghidra, Hopper (supported distributions), IDA, Kuna, GDB/Rizin sessions, process capture | n/a |
| Linux arm64 | Ghidra (build the native decompiler), IDA, Kuna | Hopper |
| macOS arm64 | Hopper, Ghidra (build the native decompiler), IDA (headless profile), Kuna | |
| macOS x64 | Hopper, Ghidra (build the native decompiler) | |
| Windows x64 | Ghidra "P0" (experimental, read-only, local NTFS/ReFS drives, PE/DOS MZ/raw 6502), IDA, JEB, JADX (x64 only), adb, Apktool | Hopper, native Kuna, ELF or Mach-O in Ghidra, live terminal capture, GDB/Rizin sessions, import-reference-source |
| Windows arm64 | the native helper needs an x64 Node.js | most native providers |
| FreeBSD, NixOS, Termux | partial; not fully verified by REA | |

Windows and WSL2 details: `windows-and-wsl.md`.

## Ghidra with a JDK

| Item | Fact | Where confirmed |
|---|---|---|
| Release | Ghidra **12.2** verified; REA accepts 12.x with minor 2 or higher. **12.1 is rejected** (REA calls an API added in 12.2). 13.x: not confirmed. Download the `ghidra_<ver>_PUBLIC_<date>.zip` release, not "Source code". | REA docs and source (rea-03, rea-12) |
| JDK | A **full, 64-bit JDK** with `javac`, inside the `application.java.min` and `.max` of the install (`Ghidra/application.properties`). 12.2 declares 25 and no maximum; verified with JDK 25. A JRE, or a JDK running under emulation (x86_64 under Rosetta), is rejected. REA's own message names 25 only as a hint; the real limit is the properties file. | REA docs; source (rea-12) |
| Variables | `GHIDRA_INSTALL_DIR` (folder with `ghidraRun`), `JAVA_HOME` (value of `java.home` from `java -XshowSettings:properties -version`; confirm `javac -version`). If unset, REA also looks for `ghidra` or `ghidraRun` on `PATH`. | source (rea-12) |
| Native decompiler | Needed at `Ghidra/Features/Decompiler/os/<dir>/decompile[.exe]` (or under `build/os/`): `linux_x86_64`, `linux_arm_64`, `mac_x86_64`, `mac_arm_64`, `win_x86_64`. The official archive ships only Linux x64 and Windows x64; REA reads the executable header and calls a wrong-architecture file incompatible. | docs (rea-03) |
| Check | `rea doctor --provider ghidra --json`: checks `configuration`, `platform`, `architecture`, `installation`, `version`, `headless`, `native_decompiler`, `java`; it reports the **first** failure. | source (rea-12) |
| Startup and memory | Cold start up to 330 s (`REA_GHIDRA_STARTUP_TIMEOUT_MS`); client deadline 450 s recommended. Heap `GHIDRA_HEADLESS_MAXMEM`, else `GHIDRA_MAXMEM`, else `2G`; 512M works for tiny targets. | docs |
| Known defects | `ghidra-9996` (12.2.0, x86-64 `-O0` switch tables; fixed in 12.2.1 which was unreleased when REA's docs were written) and `ghidra-10154` (AArch64 byte-offset switches, all builds). REA attaches them to Evidence limitations. | docs |
| Licence | Apache-2.0 is general knowledge; the REA repository does not state it. Verify before citing. | not asserted by REA |

Build the native decompiler (Xcode Command Line Tools, `make`, `bison` are needed; the owner approves installing them):

```bash
cd "$GHIDRA_INSTALL_DIR/Ghidra/Features/Decompiler/src/decompile/cpp"
# macOS x64
make ghidra_opt
# macOS arm64 instead:  make ghidra_opt ARCH_TYPE="-arch arm64" OSDIR=mac_arm_64
decompiler_dir="$GHIDRA_INSTALL_DIR/Ghidra/Features/Decompiler/os/mac_x86_64"   # or mac_arm_64
mkdir -p "$decompiler_dir"
test ! -e "$decompiler_dir/decompile" && install -m 755 ghidra_opt "$decompiler_dir/decompile"
rea doctor --provider ghidra --json
```

Linux arm64: build the native components following the Ghidra release's own "building native components" notes into `os/linux_arm_64` (the exact commands are in Ghidra's documentation, **not confirmed** here).

Reuse and speed (optional): `REA_GHIDRA_CHECKPOINT_DIR` (POSIX only) keeps analysed programs for repeated CLI calls; `REA_GHIDRA_PROJECT_PATH` plus `REA_GHIDRA_PROGRAM_NAME` reuses a project analysed in Ghidra, opened as a private read-only copy. A project copied from another user fails `configuration_invalid`; use Ghidra's archive and restore.

Windows PowerShell session example (placeholders, adapt the folders):

```powershell
$env:GHIDRA_INSTALL_DIR = "<folder of the extracted Ghidra release>"
$env:JAVA_HOME = "<folder of the full JDK>"
rea doctor --provider ghidra --json
```

Then register the same variables in the client (`rea setup` copies detected ones) and restart the client. Plan B without Ghidra: Kuna or IDA (if the owner has them), or the offline inspectors.

## Hopper

- **Commercial.** The demo has the vendor's limits; a licence is the owner's purchase and the owner accepts the vendor's terms in the app. **Unavailable on Windows** (`unsupported_host`: use Ghidra or IDA, or run REA and Hopper on a macOS or Linux machine).
- Hosts: macOS 12 or newer; Linux x86_64 with automated install on Ubuntu 24.04+, Fedora 41+, Nobara 44+, Arch, CachyOS and Omarchy. Linux arm64: use Ghidra. A distribution not listed (for example Bazzite): not offered by the installer.
- Install through REA only with approval: show `rea setup --client <id> --dry-run --json` and look for `install_hopper` (it marks the plan `external: true` and lists network origins and commands). Apply with `rea setup --client <id> --yes --install-hopper`. macOS: downloads the official image, checks digest and the publisher signature, installs to `~/Applications`, and the owner opens it once to choose demo or enter a licence. Linux: downloads and verifies the vendor's detached PGP signature against a pinned key and a launcher hash, installs distribution packages (privileges needed), and keeps a cache in `~/.cache/rea/hopper-releases`.
- This skill does not describe, and you must not use, any script that clicks or bypasses Hopper's registration or licence dialog.
- Detection order of the launcher: `HOPPER_LAUNCHER_PATH` (wins even if empty), then macOS `/Applications/Hopper Disassembler.app/Contents/MacOS/hopper`, `~/Applications/...`, other `Hopper*.app`; Linux `/opt/hopper/bin/Hopper`, `~/.local/share/rea/hopper/bin/Hopper`, `/opt/hopper-v4/bin/hopper`, `/usr/bin/hopper`.
- Check: `rea doctor --provider hopper --json` (`hopper`, `hopper-shared-libraries` via `ldd`, `hopper-version`, `hopper-demo-runtime`, `hopper-python` on macOS). Errors seen in REA's docs: `Cannot launch Hopper! Connection is invalid.`, `Python is Unavailable` (macOS without a usable Python; Hopper's `PythonPath` default must name a library), Apple Events authorization failure (grant Automation to the terminal or runtime; Claude Desktop cannot), `cleanup_incomplete` (repeat `close_binary` on the same connection).
- One Hopper application per user on Linux across REA processes; a concurrent session receives the id of the session that holds it.
- Plan B: Ghidra.

## IDA

REA is only a client of an **IDA MCP server that you install**; it never looks for IDA itself, so doctor only validates the registration file (`available` means "valid registration", not "IDA runs").

| Mode | Upstream piece | Registration JSON (`REA_IDA_MCP_CONFIG`) |
|---|---|---|
| attached (database open in the IDA GUI) | `ida-free-mcp` native plugin, IDA Pro or Free | `{"mode":"attached","protocol":"native","url":"http://127.0.0.1:13337/mcp"}` |
| headless database supervisor | `ida-pro-mcp` 2.x (needs IDA Pro; REA checks the live tool list for `idb_open`, `idb_list`, `idb_close`) | `{"command":"idalib-mcp","args":["--stdio","--max-workers","1"],"mode":"headless"}` |
| headless Hex-Rays | official Hex-Rays IDA MCP (docs mention IDA 9.4+, Python 3.11+, `uv`, Git; the server must offer `open_database`, `list_databases`, `close_database`, `execute_python`) | the same, with `"protocol":"hexrays"` and stdio |

- Then `REA_IDA_MCP_CONFIG=<absolute path of that JSON>` and select `ida` once (`REA_ANALYSIS_PROVIDER=ida`, `--provider ida`, or `provider_id`). `protocol:"legacy"` (ida-pro-mcp 1.4) is refused; an attached registration without `protocol` is refused. URL hosts are limited to `localhost`, `127.0.0.1`, `[::1]`, `host.docker.internal`, `host.containers.internal`, without credentials. `timeoutMs` default 300000.
- Attached mode: open the **original input binary** in REA (not an `.idb`/`.i64`); its SHA-256 must match IDA's. REA never saves or closes the GUI database. Universal Mach-O is refused (use a thin slice).
- **Security:** `ida-free-mcp` 1.1.2 listens on `0.0.0.0` with no setting to change that. Block inbound access with the host firewall, or use a build that binds loopback only, before starting it. Version 1.1.3 (or a build with the navigation fix) is advised; not verified by REA.
- IDA Free's cloud decompiler needs network access and may ask for consent; it has its own terms. Architectures REA admits through IDA: x86, x86_64, arm, arm64 (mips, riscv, powerpc: use Ghidra).
- Check: `rea doctor --provider ida --json`; `binary_session`. Plan B: Ghidra.

## JEB

- **Commercial (EULA and licence key).** REA never installs, launches or licenses it; JEB must already serve MCP on loopback.
- GUI: start the MCP server from the File menu. Headless Linux CE build 5.48.0.202610071539 (verified by REA): `"$JAVA_HOME/bin/java" -jar bin/app/jeb.jar -c --mcp --interface=127.0.0.1 --port=8425 --infile=<target>` with JDK 21 or newer; complete the vendor's first-use EULA yourself. Another build may lack these options: check `-c --help`.
- Endpoint default `http://127.0.0.1:8425/mcp`; override `REA_JEB_MCP_URL` (loopback literal only). Set it **before** `rea setup` so the plan carries it. Timeout `REA_JEB_MCP_TIMEOUT_MS` (SDK default 60000). Check: `rea inspect-jeb-client`, `binary_session`. `open_jeb_project` needs an engine that advertises `open_project`; headless builds seen did not.
- Plan B: JADX (Android) or Ghidra (native).

## Kuna

- A single `kuna` executable (Apache-2.0 per REA's guide; project `Noelo-Lab/kuna`). **Version 1.1000 is the verified release** (macOS arm64 and, inside WSL2 Ubuntu 24.04.1, Linux x86_64); others are accepted but marked `verified: false`. REA does not download or update it.
- Hosts: Linux and macOS only. Native Windows is refused before the target opens: run REA, Node and Kuna **inside WSL2** and give the Linux path.
- `REA_KUNA_COMMAND=<absolute path>`; no `PATH` search. Probe: `kuna --version` must exit quickly (10 s, 64 KiB) and print one line `kuna <major>.<minor>[.<patch>]`; the executable's hash must not change during the probe. The line pattern was read in REA 7.1.0 source; the earlier batch report called it unconfirmed. If your build prints something else, doctor says "printed no recognizable Kuna version".
- Admits ELF, thin Mach-O and PE x86-64 for x86-64, AArch64 and ARM; universal Mach-O is refused. Cache folder `REA_KUNA_CACHE_DIR` (default 4 GiB cap). A source-built Kuna needs `KUNA_SPECS` or `SLEIGHHOME`.
- Check: `rea doctor --provider kuna --json` (`installation`, `version`, `cache`). A different version still reports `healthy`. Kuna plus another provider on one target: `ambiguous`, choose with `--provider kuna`.
- Plan B: Ghidra.

## Android: JADX, Apktool, adb

**JADX (via a headless MCP jar).**
- JDK **17 or newer, full JDK with module `jdk.compiler`** (REA compiles a bridge source at start). Check `java --list-modules` contains `jdk.compiler`; a plain JRE fails.
- Jar `jadx-headless-mcp-0.8.0-all.jar` from the project's GitHub releases (`1013503897/jadx-headless-mcp`, tag `v0.8.0`). REA does not download it. Pinned SHA-256: `4b9a01c23845c123c217840182d2b5f2c26a7ca20dec3d08810b310fc80a2372`. Verify before use: POSIX `echo '<sha>  <file>' | sha256sum -c -` (macOS `shasum -a 256 -c -`); PowerShell `(Get-FileHash -Algorithm SHA256 <file>).Hash.ToLowerInvariant()`. A jar missing any of five bridge classes gives `unsupported_version` (kind `jar`).
- `REA_JADX_MCP_JAR=<absolute jar>`, optional `JAVA_HOME`, `REA_JADX_HEAP_MIB`. Windows: x64 only, REA 6.2.0 or newer. Check `rea doctor --provider jadx --json`. A session idles out after 60 s. JADX is Apache-2.0 by general knowledge; the licence of the bridge jar is **not confirmed**: verify before redistributing.
- Plan B: Apktool for resources and manifest; pull the APK and inspect with `inspect_artifact`.

**Apktool.** Version **2.7.0 or newer** (verified 2.7.0 and 3.0.3) plus Java. `REA_APKTOOL_COMMAND=<absolute wrapper>` or `apktool` on `PATH` (Windows: `.bat` works through `cmd.exe`; names with quotes, newlines or `%` are refused). REA warns (not refuses) for Apktool below 2.9.2 (CVE-2024-21633), below 2.9.3 on Windows (GHSA-vgwr-4w3p-xmjv) and 3.0.0 to 3.0.1 (CVE-2026-39973): prefer a patched release before decoding untrusted APKs. Check `rea inspect-apktool-client`. It decodes with `--no-src` (no smali).

**adb.** Any Android SDK platform-tools (34.0.5 verified; no minimum, but the version line must be readable). `REA_ADB_PATH=<absolute adb>` or `PATH`. REA never installs platform-tools, starts an emulator or stops the shared adb server. Check `rea inspect-adb-client`. **Six tools change the device:** `push_adb_file`, `install_adb_package`, `uninstall_adb_package`, `start_adb_app`, `start_adb_activity`, `stop_adb_app`; use them only with explicit authorization for that device. The other adb tools read, pull or capture; pulls and captures write only to new local files.

## Debuggers and runtime: GDB, Rizin, Cutter, Frida

- **GDB** persistent sessions: Linux only; `REA_GDB_COMMAND` or `gdb` on `PATH`; needs an `inferior_tty`. **Rizin**: `REA_RIZIN_COMMAND`; persistent debug sessions Linux only; one-shot `execute_rizin_command` runs on all hosts that have rizin (versions 0.9.1 and 0.7.4 are what REA's CI pins; other versions not confirmed). **Cutter**: plugin copied into Cutter's Python plugin folder; `REA_CUTTER_BRIDGE_DIR` must match on both sides. `objdump`: `REA_OBJDUMP_COMMAND`. Licences (GPL for GDB and Cutter, LGPL for Rizin) are general knowledge, not asserted by REA.
- These consoles are unrestricted: they run with the REA user's rights (network, files, shell). Use an isolated account or VM for untrusted targets.
- **Frida** is an npm dependency of REA (pinned 17.31.1), not a system install. `rea update` and the installer run with scripts disabled, so the Frida native module can fail to load; the doctor or update result then gives a recovery command that the updater itself never runs. Device targets need a matching `frida-server` that the owner supplies (not confirmed in detail). Frida scripts run **inside the target**: mutation and execution need explicit authorization.

## Browsers and Electron

- REA installs no browser: `REA_BROWSER_EXECUTABLE=<absolute Chromium-family path>` (needed for module resolution; the Chromium must support `import.meta.resolve`). CDP inspection attaches to a browser you start: `--remote-debugging-port=9222` on loopback, a **dedicated profile** (`--user-data-dir`), endpoint `http://127.0.0.1:9222` (not `localhost`, LAN, https or credentials). Chrome 136 or newer ignores the flag on the default profile. Under Xvfb a missing GLES/EGL/Mesa library can keep DevTools from opening; a locked keyring needs `--password-store=basic`.
- Electron active capture launches the real app with the user's profile and **is not a sandbox**; its hook records `child_process` and `dlopen` but does not block them. Fuse-disabled inspect flags are respected.

## Other helper tools

| Need | Variable | Verified line (source) | Notes |
|---|---|---|---|
| Firmware extraction | `REA_BINWALK_COMMAND`, `REA_UNBLOB_COMMAND` (absolute) | Binwalk 3.1.0, Unblob 26.6.4 (rea-12) | Linux/macOS; the Unblob git submodule fails on Windows |
| Packet captures | `REA_TSHARK_COMMAND`, `REA_CAPINFOS_COMMAND` | TShark 4.x or 5.x | Linux plus `prlimit` for packet analysis |
| Logic analyzer | `REA_SIGROK_COMMAND` (absolute) | `sigrok-cli` 0.7.2 | Linux |
| WebAssembly | `REA_WABT_BIN_DIRECTORY` | `>=1.0.42 <1.1.0` | persistable |
| ELF crash/layout | `REA_PWNTOOLS_PYTHON` | pwntools 4.15.0, pyelftools 0.33, unicorn 2.1.2 | Linux x64; REA never installs Python |
| YARA | `REA_YARA_COMMAND` | YARA or YARA-X (`yr`) | include rules are refused |
| JS source recovery | `REA_WAKARU_COMMAND` (absolute) | Wakaru 1.14.0 (CI) | Linux x64 integrated |
| Process listing | `ps` from procps | n/a | Linux: needed for JS analysis and any process-starting tool; Alpine: `apk add procps-ng` |
| Desktop build | Docker, `agent-env` | see `environment-variables.md` | Linux only; heavy |

Each helper is a trusted program: REA runs it with a private copy of the input, resource limits and recorded hash, but does not sandbox it.

## Plan B when nothing is installed

1. Say which evidence is unavailable and why; do not substitute another target.
2. Use what needs no provider: static JavaScript/Electron analysis, archive and firmware inventory, PE/ELF/Mach-O readers, hashes, strings, entropy, YARA if present. Label shell-tool output as such; only REA output is REA Evidence.
3. Offer the owner the smallest install that unlocks the question (for native code on Windows: Ghidra plus a JDK; for ELF on Windows: WSL2 with a Linux Ghidra or Kuna; for Android: JDK 17+ plus the JADX jar or Apktool).
4. After approval and install, restart the client and confirm with `binary_session`.
