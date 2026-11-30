# Setup, Configuration and MCP Wiring

Read when REA is not connected yet, an engine is missing, a limit or provider must be configured, or the MCP tool list is too large. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. When to use

Only when an actual blocker exists: no REA tools, a task that needs an engine you have not configured, or a deliberate scope change. Do not run readiness or diagnostics before every investigation; call the tool you need and react to the failure ([recovery](connection-recovery-and-failure-kinds.md)). Without REA, every playbook has a manual route.

## 2. Install and connect (with approval)

1. **One-off use** needs no registration: run the package runner from a trusted folder outside the target project (`npx rea-agents@<pinned version> <command> --json`). Pin a version; do not use `@latest` inside an automated flow.
2. **Register the MCP server**: the setup command prints a plan (client config path, backup, changes, bundled skill) and applies it only after you approve; `--dry-run` shows the plan without writing, `--client <id>` selects the client, `--skill=false` skips the bundled skill, `--tool-families` limits the catalog. Restart the client afterwards and confirm the tools appear.
3. **Manual stdio registration** for an unlisted client: a command that starts the server over stdio (`node`/`npx` plus the entry script and the `mcp` argument) in that client's JSON or TOML config. Use an absolute path and a pinned version.
4. **Curl-style installer**: read the script before piping it to a shell; it checks the Node version, pins a version variable and offers a dry run.
5. **Plugins** (Claude Code, Codex, Cursor marketplaces) bundle the skill and their own server. They are not managed by setup or doctor: a plugin-only install looks "missing" there and running setup would add a duplicate server.
6. Setup never installs the runtime, package manager, Java, Ghidra, IDA, JADX, Kuna, Binwalk or Unblob; Hopper only with explicit approval. Commercial tools must be lawfully licensed.

Supported clients (about forty ids, for example `claude_code`, `claude_desktop`, `codex`, `cursor`, `gemini_cli`, `windsurf`, `opencode`, `copilot_cli`, `vscode`, `zed`, `cline`, `kiro`, `amp`, `goose`) differ in config file and minimum version; list the current ids from the tool, do not guess. Quit a desktop client before approving a change to its config.

Update and removal: update through the package manager or by re-running setup; `doctor` (read-only) checks a provider, client, skill or target; an MCP doctor reports tool counts. Uninstall removes setup-owned state only.

## 3. Readiness per task

| Task | What must exist |
|---|---|
| Static JS or Electron, archives, Mach-O resources | Nothing beyond the server |
| One engine (Ghidra, Hopper, IDA, JADX, Kuna) | That engine only; check with `doctor --provider <id>` |
| APK code | JADX bridge JAR and a full JDK 17+ |
| Firmware, packets, WASM, signals | Binwalk or Unblob, TShark, WABT, sigrok as needed |
| Runtime (Frida, GDB, Rizin, LLDB) | Those tools on a disposable host |
| Desktop-environment build | A Linux host with containers (see [agent environments](agent-environments-from-captures.md)) |

Doctor reports the shell's environment, which can differ from the one your client gave the server: trust the connected server's `binary_session` `tool_availability` for what is usable.

## 4. Configuration knobs

Set in the environment that starts the server (shell or the MCP registration); change one only when an error's remediation text names it. About a hundred `REA_*` variables exist; the families:

| Family | Examples of what is configured |
|---|---|
| Provider choice and paths | analysis provider, Ghidra home and heap, Hopper, Kuna, IDA config, JADX bridge, JEB endpoint, ADB, ilspycmd, Rizin, WABT, TShark, sigrok, YARA, Unblob, Wakaru, pwntools Python |
| Limits | asar header size, capture decoder memory, maximum response size, startup and operation deadlines |
| Catalog | tool families, hot/cold profile, schema profiles |
| Logging | log level |

Runtime-editable subset: `inspect_analysis_settings` reads, `update_analysis_settings` sets or resets keys such as Ghidra startup timeout, JADX operation timeout, asar header limit, native matching size, JS timeout and heap. A change affects new operations only; your client's own tool timeout must exceed it.

## 5. Tool catalog scope (MCP wiring)

About 230 tools exist. Scope with `REA_MCP_TOOL_FAMILIES` or `--tool-families`: ids such as direct, enhanced, native, artifact, managed, firmware, uefi, android, pcap, flutter, frida, apktool, jeb, adb, browser, electron, javascript-runtime, application, session. Out-of-scope tools are disabled and error if called. A hot/cold profile advertises only a few tools first (session, open and close, evidence bundle, `discover_tools`); load others by name or keyword. Prefer the smallest scope that covers the job: it also limits what can execute ([usage map](mcp-engine-usage-map.md)).

## 6. Evidence and ledger rules

Record in the ledger: server version, provider names and versions, any non-default setting, family scope. Settings that change results (timeouts, heap, source selection) are part of coverage.

## 7. Effects-ladder level

Configuration changes your machine's client config: ask first, keep backups. The server itself is local software acting with your permissions; it is not a sandbox. Streamable HTTP (no auth, no TLS) only in a trusted local environment.

## 8. Pitfalls

- Re-running setup after a plugin install.
- Raising limits because a message "mentions" them.
- Assuming doctor success means the client is connected.

## 9. Licences

REA-authored material is MIT; third-party engines and bundled components keep their own licences (several copyleft). Preserve their notices if you redistribute anything; the licence of an engine is the user's responsibility. See [sources.md](../sources.md).
