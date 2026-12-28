# REA environment variables and `rea.json`

Read when you must set, explain or debug a `REA_*` variable (or `GHIDRA_INSTALL_DIR`, `JAVA_HOME`, `HOPPER_*`, `MCP_*`), choose between the environment, `rea.json` and a client registration, or decide what an invalid value does.

## Contents
- How a setting reaches the server
- The `rea.json` file
- Status column and "invalid" vocabulary
- Provider selection and paths
- Ghidra
- Hopper, bridge, IDA, JEB, Kuna
- Android, adb and other caller-supplied tools
- Browser and Electron
- MCP server shape, transport and logging
- Analysis limits (launch seeds)
- Desktop build
- Not confirmed

## How a setting reaches the server

1. The MCP **client starts the server**, so the server sees the environment in the client's registration (`env` block) plus what the client passes through. A shell `export` or `$env:` in another terminal does not change a running server. After any change, restart or reconnect the client.
2. Precedence, highest first: variable already present in the process environment, then the value saved in `rea.json`, then auto-discovery (Hopper launcher, Ghidra on `PATH`, `adb` on `PATH`), then the built-in default. `rea doctor` shows the source of each provider setting as `env`, `config` or `auto`.
3. `rea setup` copies provider variables **detected in the terminal that runs setup** into the client registration and shows them in the plan (`Detected provider environment: ...`). Set `REA_JEB_MCP_URL` and `REA_IDA_MCP_CONFIG` before running setup so they enter the approved plan. If that terminal's `XDG_CONFIG_HOME` differs from the default and the registration lacks it, setup also writes `XDG_CONFIG_HOME` so the server finds `rea.json`.
4. Every executable or file path must be **absolute**. A relative path is refused (or silently disables the feature, see the Invalid column), even if it would resolve from the current directory. Use the path style of the OS where REA runs (inside WSL2: Linux paths, never `C:\`).
5. Windows PowerShell syntax is `$env:NAME = "value"`; POSIX `NAME=value cmd` prefixes do not work there.

## The `rea.json` file

| Item | Fact | Status |
|---|---|---|
| Purpose | Saves a few provider paths so you do not export them in every shell or edit every client registration. | source |
| Location | `<root>/rea/rea.json`. `<root>` is `XDG_CONFIG_HOME` when it is an absolute path, otherwise `<home>/.config`. This holds on **every OS, Windows included**: `C:\Users\<you>\.config\rea\rea.json`, not `%APPDATA%`. Home on Windows: `USERPROFILE`, else `HOMEDRIVE`+`HOMEPATH`, else `HOME`; elsewhere `HOME`, else `USERPROFILE`. | Confirmed by reading the REA 7.1.0 source (the batch report rea-13 left the Windows path open). Still verify with `rea config` on the machine. |
| Format | One flat JSON object of non-empty strings, written with sorted keys, 2-space indent, final newline. | source |
| Accepted keys (9) | `GHIDRA_INSTALL_DIR`, `JAVA_HOME`, `REA_IDA_MCP_CONFIG`, `REA_JADX_MCP_JAR`, `REA_GHIDRA_NATIVEAOT_JAR`, `REA_ILSPY_CMD_PATH`, `HOPPER_LAUNCHER_PATH`, `REA_WABT_BIN_DIRECTORY`, `REA_KUNA_COMMAND`. Any other key, an empty value, a non-string value or invalid JSON stops REA with "Invalid REA user configuration" and the list of accepted keys. `REA_JADX_MCP_JAR`, `REA_WABT_BIN_DIRECTORY` and `REA_KUNA_COMMAND` must be absolute. | source |
| Edit | `rea config` (no flags) lists effective values with their source; `rea config --set NAME=VALUE` (repeatable), `--unset NAME` (repeatable), `--get NAME [--json]` (not combined with set or unset). The edit takes a lock directory `rea.json.lock` (if one is left behind: confirm no edit is running, then remove that empty directory), writes a one-time backup `rea.json.rea.backup` and re-reads the result. It refuses to write through a symlink. | source (flag names also in REA docs) |
| Not touched by | `rea uninstall`, even with `--purge-data`. Delete it by hand if wanted. | docs |
| Precedence | The environment wins over the file. | source |

## Status column and "invalid" vocabulary

- **Status:** `src` = read in the REA 7.1.0 source by a batch report and spot-checked; `doc` = stated only in REA documentation; `nc` = **not confirmed**: probe with `rea doctor`, `rea config`, `--help` or the live `binary_session`.
- **Invalid** means what happens with a malformed value: **start** = server or CLI refuses to start (exit 1); **use** = the error appears only when the operation that needs the limit runs, and in `rea doctor` (`runtime-configuration:<NAME>` check); **off** = the feature is silently unavailable; **refuse** = the provider reports a configuration error naming the variable.
- Several limits can also be changed in a running session with the MCP tool `update_analysis_settings` (they last until REA exits). Settings that are read at startup, and every client deadline, need a restart.

## Provider selection and paths

| Variable | Meaning, default and rule | Invalid | Status |
|---|---|---|---|
| `REA_ANALYSIS_PROVIDER` | `auto` (default) or `hopper`, `ghidra`, `ida`, `kuna`. `auto` with two or more usable providers is an `ambiguous` error; there is no preference order. | start | src |
| `GHIDRA_INSTALL_DIR` | Absolute folder holding `ghidraRun`. Persistable. | start | src |
| `JAVA_HOME` | Absolute full 64-bit JDK folder. Persistable. For JADX, a defined but broken `JAVA_HOME` does not fall back to `PATH`. | start / refuse | src |
| `HOPPER_LAUNCHER_PATH` | Overrides Hopper discovery; any defined value, even empty, wins over discovery. Persistable. | refuse | src |
| `HOPPER_TARGET_PATH`, `HOPPER_TARGET_KIND` (`executable` default, or `database`) | Opens a target at boot and forces the eager runtime; failure to open exits 1. `rea setup` does not copy them. | start | src |
| `HOPPER_LOADER_ARGS_JSON` | JSON array of strings (for example `["-l","Mach-O"]`), no NUL. | start | src |
| `REA_IDA_MCP_CONFIG` | Absolute path of the IDA MCP registration JSON. Persistable. | start | src |
| `REA_KUNA_COMMAND` | Absolute path of the `kuna` executable. Persistable. | refuse | src |
| `REA_JADX_MCP_JAR` | Absolute path of the JADX bridge jar. Persistable. | refuse | src |
| `REA_GHIDRA_NATIVEAOT_JAR`, `REA_ILSPY_CMD_PATH` | Optional helper paths (NativeAOT parser jar, `ilspycmd`). Persistable. | start | src |
| `REA_WABT_BIN_DIRECTORY` | Absolute WABT `bin` folder; enables `inspect_wasm_artifact`. WABT accepted range `>=1.0.42 <1.1.0`. | off | src; range doc |
| `REA_REFERENCE_SECRET_PATTERNS_JSON` | JSON array of non-empty strings marking secret-like patterns in reference imports. | start | src |

## Ghidra

| Variable | Meaning, default and rule | Invalid | Status |
|---|---|---|---|
| `REA_GHIDRA_STARTUP_TIMEOUT_MS` | Startup deadline, default 330000, 1 to 2147483647. Runtime key `ghidra.startup_timeout_ms`. | use | src |
| `REA_GHIDRA_DECOMPILE_TIMEOUT_SECONDS` | Per-decompile limit, 1 to 2147483; unset = unbounded. Runtime key `ghidra.decompile_timeout_seconds`. | use | src |
| `REA_GHIDRA_DECOMPILE_MAX_PAYLOAD_MIB` | 1 to 2047. | use | src |
| `GHIDRA_HEADLESS_MAXMEM`, `GHIDRA_MAXMEM` | JVM `-Xmx` value such as `2G` or `512M`; first non-empty of the two, else `2G`. An invalid value makes Java fail at startup. | Java startup fails | doc |
| `REA_GHIDRA_CANCEL_GRACE_MS` | Default 2000, 100 to 60000. Restart needed. | use | src |
| `REA_GHIDRA_CHECKPOINT_DIR` | **POSIX absolute path** (starts with `/`): unusable on native Windows. Saves analysed programs (Linux/macOS). Cannot combine with project path, seed file, NativeAOT jar, language id, analyzer settings. | start | src |
| `REA_GHIDRA_CHECKPOINT_SAVE_WAIT_MS` | Default 30000, 50 to 600000. | use | src |
| `REA_GHIDRA_PROJECT_PATH` | Absolute path ending `.gpr` (a `.gzf` gets an import hint). Reuses an analysed project through a private copy. | start | src |
| `REA_GHIDRA_PROGRAM_NAME` | No `/ \ * ?`, no leading `-`; needs the project path. | start | src |
| `REA_GHIDRA_LANGUAGE_ID`, `REA_GHIDRA_COMPILER_SPEC_ID` | `proc:LE\|BE\|LEBE:bits:variant`; compiler spec needs the language id. | start | src |
| `REA_GHIDRA_SEED_FILE` | Absolute TSV `address<TAB>kind[<TAB>name]`, kind `function`, `code` or `label`. | start | src |
| `REA_GHIDRA_DISABLED_ANALYZERS`, `REA_GHIDRA_ANALYZER_OPTIONS` | Comma list (max 32 names) and JSON `{analyzer:{option:value}}` (max 32 options). | start | src |
| `REA_GHIDRA_VALUE_FLOW_MAX_OPERATIONS`, `..._MAX_INPUTS_PER_OPERATION`, `..._MAX_EDGES`, `REA_GHIDRA_INSTRUCTION_SEARCH_MAX_INSTRUCTIONS` | Defaults 3000 / 64 / 12000 and 1000000. | use | src |

REA clears `_JAVA_OPTIONS`, `JAVA_TOOL_OPTIONS`, `JDK_JAVA_OPTIONS` and `GHIDRA_JAVA_OPTIONS` before starting Ghidra (doc); use the heap variables instead.

## Hopper, bridge, IDA, JEB, Kuna

| Variable | Meaning, default and rule | Invalid | Status |
|---|---|---|---|
| `REA_HOPPER_STARTUP_TIMEOUT_MS` | Default 120000, 1 to 2147483647. | use | src |
| `REA_HOPPER_CALLER_SCAN_BUDGET_MS` | Default 2000. | use | src |
| `REA_HOPPER_DEMO_DIALOG_TIMEOUT_MS` | Default 10 s (Linux demo helper). | error `invalid_dialog_timeout` | doc |
| `REA_BRIDGE_MAX_REQUEST_BYTES` | Default 16 MiB, 7464 to 536870887. Runtime key `bridge.max_request_bytes`. | use | src |
| `REA_BRIDGE_MAX_REPLY_BYTES` | Default 256 MiB, 1048576 to 536870888. | use | src |
| `REA_JEB_MCP_URL` | Default `http://127.0.0.1:8425/mcp`. http(s), literal host `127.0.0.1` or `[::1]`, path `/mcp`, no credentials, query or fragment. | JEB becomes `not_configured`; start continues | src |
| `REA_JEB_MCP_TIMEOUT_MS` | Applies to catalog discovery and to each call; default is the MCP SDK's 60000. Runtime key `jeb.mcp_timeout_ms`. | JEB off | src; default doc |
| `IDA_MCP_MAX_WORKERS` | Passed to the upstream IDA supervisor; default 1. | n/a | doc |
| `IDADIR` | Needed by some IDA MCP servers to find IDA. | n/a | doc |
| `REA_KUNA_CACHE_DIR` | Absolute; default `~/Library/Caches/rea/kuna` (macOS) or `$XDG_CACHE_HOME/rea/kuna`, else `~/.cache/rea/kuna` (Linux). | refuse | src |
| `REA_KUNA_CACHE_MAX_BYTES` | Decimal integer, 4 GiB default, minimum 1 MiB. | refuse | src |
| `REA_KUNA_TIMEOUT_MS`, `REA_KUNA_PROJECT_TIMEOUT_MS` | One function (default 120000) and whole-program work (default 1800000); 1 to 2147483647. Runtime keys `kuna.function_timeout_ms`, `kuna.project_timeout_ms`. | refuse / use | src |
| `REA_KUNA_JOBS` | 1 to 32, default 1. More jobs finish sooner but change many function bodies. | refuse | src |
| `KUNA_SPECS`, `SLEIGHHOME` | Specification folders for a Kuna built from source; relative values become absolute against the cwd. A release build does not need them. | refuse | src |

## Android, adb and other caller-supplied tools

| Variable | Meaning, default and rule | Invalid | Status |
|---|---|---|---|
| `REA_ADB_PATH` | Absolute `adb`; else `adb` on `PATH` (Windows: `PATH` + `PATHEXT`). Probe `adb version`, 10 s, no override. | `not_absolute` | src |
| `REA_APKTOOL_COMMAND` | Absolute wrapper or script; else `apktool` on `PATH`. Probe `--version`, 20 s. Minimum Apktool 2.7.0. | `not_absolute` | src |
| `REA_JADX_HEAP_MIB`, `REA_JADX_ACTIVE_PROCESSOR_COUNT` | Optional positive integers (`-Xmx<N>m`, `-XX:ActiveProcessorCount`). | refuse | src |
| `REA_JADX_OPERATION_TIMEOUT_MS` | Default 120000, 1 to 2147483647. Runtime key `jadx.operation_timeout_ms`. Does not add to the client deadline. | refuse / use | src |
| `REA_GDB_COMMAND`, `REA_RIZIN_COMMAND`, `REA_OBJDUMP_COMMAND` | Command name or path; default `gdb`, `rizin`, `objdump` on `PATH`. | tool unavailable, with repair text | src |
| `REA_CUTTER_BRIDGE_DIR` | Bridge descriptor folder; default `%LOCALAPPDATA%\REA\CutterBridge` or `~/.cache/rea/cutter-bridge`; must be identical in REA and Cutter. | n/a | doc |
| `REA_PWNDBG_GDB`, `REA_PWNDBG_GDBINIT`, `REA_PWNDBG_VENV_PATH` | pwndbg integration paths. | nc | doc |
| `REA_DEBUGGER_COMMAND_DEADLINE_MS` (120000), `REA_DEBUGGER_MAX_COMMAND_OUTPUT_BYTES` (16 MiB, max 89303718), `REA_DEBUGGER_MAX_SESSIONS` (8, 1 to 64), `REA_DEBUGGER_MAX_PENDING_COMMANDS` (16, 1 to 256) | GDB/Rizin limits. The last two are read at start only. | start | src |
| `REA_TSHARK_COMMAND`, `REA_CAPINFOS_COMMAND`, `REA_TSHARK_PRLIMIT_COMMAND` | TShark 4.x or 5.x tools; packet analysis needs Linux plus `prlimit`. | off | src; versions doc |
| `REA_SIGROK_COMMAND` | Absolute path of `sigrok-cli` (0.7.2 verified); never searched on `PATH`. | off | src; version doc |
| `REA_YARA_COMMAND` | Else `yara`, then `yr` on `PATH`; relative resolves against the cwd. | unavailable | src |
| `REA_YARA_COMMAND_TIMEOUT_MS`, `..._MAX_OUTPUT_BYTES`, `..._MAX_MATCHES` | Bounded by REA's own table. | use | src |
| `REA_BINWALK_COMMAND`, `REA_UNBLOB_COMMAND` | Absolute paths. Binwalk 3.1.0 and Unblob 26.6.4 are the verified lines. | off | src; versions src (rea-12) |
| `REA_FIRMWARE_PRLIMIT_COMMAND`, `REA_EVM_PRLIMIT_COMMAND`, `REA_JAVASCRIPT_PRLIMIT_COMMAND` | Resource limiter for those workflows (Linux/macOS). The JavaScript one is `nc`. | off | src / nc |
| `REA_WAKARU_COMMAND` | Absolute; JavaScript source recovery (Linux x64 integrated). | off | src |
| `REA_MITMDUMP_COMMAND` | `mitmdump` for capture decoding. | nc | doc |
| `REA_PWNTOOLS_PYTHON` | Absolute Python with pwntools 4.15.0, pyelftools 0.33, unicorn 2.1.2; REA never installs Python. | off | src; pins src |
| `REA_XPROP_COMMAND`, `REA_DCONF_COMMAND` | Linux desktop capture helpers. | nc | doc |

## Browser and Electron

| Variable | Meaning, default and rule | Invalid | Status |
|---|---|---|---|
| `REA_BROWSER_EXECUTABLE` | Absolute Chromium/Chrome/Edge path. Needed by module resolution and by the website tests. REA installs no browser. | `invalid_browser_executable` | src |
| `REA_BROWSER_NO_SANDBOX` | `true` only on hosts that cannot run the browser sandbox (root in a container); always on Termux. | n/a | doc |

CDP endpoints are passed per call, not by variable, and must be literal loopback with an explicit port (not `localhost`).

## MCP server shape, transport and logging

| Variable | Meaning, default and rule | Invalid | Status |
|---|---|---|---|
| `REA_LOG_LEVEL` | `trace debug info warn error fatal silent`, default `info`, logs to stderr (stdout carries the protocol). | **every command refuses to start** | src |
| `REA_MCP_TOOL_FAMILIES` | Comma list of tool families to advertise (written by `--tool-families`; must include `session`). Needed for clients with tool limits. | start | src |
| `REA_MCP_TOOL_CATALOG_PROFILE` | `full` (default) or `hot-cold` (tools load on demand; the client must re-read tools after `list_changed`). | start | src |
| `REA_MCP_OUTPUT_SCHEMA_PROFILE` | `off` (default) or `compact` (4096-byte output schemas). `compact` fixes clients that choke on a 4 MB catalog. | start | src |
| `REA_MCP_INPUT_SCHEMA_PROFILE` | Only `compact` is valid; `full` fails startup. | start | src |
| `REA_MCP_MAX_RESPONSE_BYTES` | Floor 10 MiB; the client buffer must be large enough. Next start. | start | src |
| `REA_MCP_MAX_INPUT_ELEMENTS` | Default 1024. | start | src |
| `REA_MCP_TOOLS_LIST_PAGE_BYTES` | Default 917504; too large breaks the 1 MiB SSE event limit of some clients. | start | src |
| `REA_MCP_INITIALIZE_BUDGET_MS`, `REA_MCP_TOOLS_LIST_BUDGET_MS`, `REA_MCP_FIRST_CATALOG_BUDGET_MS`, `REA_MCP_DOCTOR_DEADLINE_MS` | Defaults 15000, 5000, 20000, 30000. | start / doctor reports it | src |
| `REA_AGENT_RESULT_BUDGET_BYTES` | Result size delivered inline to the agent, default 32768, 4096 to 10485760. Larger results become summary + paging. Runtime key `delivery.agent_result_budget_bytes`. | the budget is dropped (complete delivery) | src |
| `REA_CLI_RETAINED_EVIDENCE_BYTES` | CLI evidence cache, default 256 MiB, `0` disables, max 64 GiB. | treated as 0 | src |
| `MCP_HOST`, `MCP_PORT`, `MCP_ALLOWED_HOSTS` | Only for `rea mcp --http`: default `127.0.0.1` and an ephemeral port; a non-loopback host needs the allow-list. See `security-notes.md`; do not use HTTP. | exit 1 | src |
| `COMPLETE` | `bash`, `zsh`, `fish`, `nushell` switches the CLI into shell-completion mode. | ignored | src |
| `NODE_OPTIONS` | Interacts with the regex worker heap and the capture decoder. Do not use it to raise REA limits unless a remediation says so. | n/a | src |

## Analysis limits (launch seeds)

All are seeds: an invalid one is a deferred error (`use`). Defaults come from REA's domain tables.

| Variable | Default and range | Status |
|---|---|---|
| `REA_REGEX_MATCHING_DEADLINE_MS` | 5000 | src |
| `REA_REGEX_WORKER_HEAP_REQUEST_MIB` | 128, 7 to 16384 | src |
| `REA_CAPTURE_DECODER_OLD_GENERATION_MIB` | 192, 8 to 16384 | src |
| `REA_CAPTURE_PACKET_JSON_EXPANSION_BYTES` | up to 128 GiB, min 1 MiB | src |
| `REA_ARTIFACT_MEMBER_COUNT`, `REA_ZSTD_MAX_FRAMES` (4096, 1 to 65536) | bounded by REA | src |
| `REA_ASAR_MAX_HEADER_BYTES` | 16 MiB, up to 256 MiB | src |
| `REA_ASAR_MAX_LISTING_BYTES` | 64 MiB | src |
| `REA_NATIVE_MATCHING_REPRESENTATION_BYTES` | 96 MiB, up to 1 GiB | src |
| `REA_JAVASCRIPT_MEMBER_MUTATION_ALIAS_STATES` | 524288, up to 8388608 | src |
| `REA_PRODUCER_OUTPUT_BYTES` | positive integer | src |
| `REA_PWNTOOLS_MAX_INPUT_BYTES` | 32 MiB, up to 1 GiB | src |
| `REA_WINDOWS_CHANGE_TIME_DRIFT_MS`, `..._SETTLE_POLL_MS`, `..._SETTLE_MAX_POLLS` | 2000, 25, 40 | src |
| `REA_SWIFTC_COMPILE_TIMEOUT_MS` | 120000 (macOS helper build) | src |
| `REA_DARWIN_SWIFTC_PATH`, `REA_DARWIN_MODULE_CACHE_PATH` | macOS Swift toolchain overrides | doc |

## Desktop build

`REA_AGENT_ENV_COMMAND` (absolute `agent-env`; the error text also mentions `PATH`, but only the absolute variable works: a known inconsistency), `REA_DOCKER_COMMAND` (absolute), `REA_BUILD_COMPUTER_REA_ARCHIVE` (runtime archive that must match the REA version). Needs Linux x64/arm64, Docker with a reachable daemon, at least 20 GB free, `agent-env` from `agentenv-framework` at the version REA pins (rea-01 saw 0.9.1431; **nc** for the current pin: read it from `rea doctor --provider desktop_build --json`). Model endpoint for measuring: `LITELLM_BASE_URL` and `LITELLM_API_KEY`, or a `[model]` table in `.agentenv/config.toml`; never paste keys into chat. Status: src (rea-13, rea-14).

## Not confirmed

- Default values the reports saw only as names in a domain table (marked "dom."): read the live value from `rea doctor` or the error text.
- `ENVIRONMENT_NAME` (a parser without a consumer in the batch), `REA_PWNDBG_*` semantics, `REA_JAVASCRIPT_PRLIMIT_COMMAND`, `REA_MITMDUMP_COMMAND`, `REA_XPROP_COMMAND`, `REA_DCONF_COMMAND` exact behaviour.
- Variables used only by REA's own verification lanes (`REA_REQUIRE_*`, `REA_CODEX_CLI`, `REA_NATIVEAOT_*`, `REA_CC` and similar) are for maintainers and are not listed.
- The REA documents quote Node, Ghidra, Chrome and Codex versions newer than this skill's author could check independently; treat every version as "stated by REA 7.1.0 documents".
