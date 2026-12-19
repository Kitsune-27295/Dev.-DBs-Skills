# REA on Windows 11 and WSL2

Read when the host is Windows (including the owner's Windows 11 PC), when a target is ELF or Mach-O, when Hopper or Kuna is requested, when PowerShell or paths misbehave, or when you must decide between a native Windows install and a Linux install inside WSL2.

## Contents
- What works natively on Windows
- What does not, and the alternative
- Native install on Windows, step by step
- PowerShell and path rules
- Using WSL2
- Portable Windows bundle
- Not confirmed

## What works natively on Windows

- The REA CLI and MCP server on **Windows x64** with Node.js 22.23.4+, 24.22.1+ or 26.12.1+ (x64 build; the native helper does not run under an arm64 Node). npm packages carry the Windows native module, so users do not build it.
- Static analysis with no provider: JavaScript/Electron, archives, firmware formats, PE and other readers, HAR and web captures.
- **Ghidra "P0"** (experimental, read-only): native PE (x86, x86-64, ARMNT, ARM64) and DLLs, DOS MZ, raw NMOS 6502 with a given entry point; targets and temp volumes must be **fixed local NTFS or ReFS** (reparse points, `..`, alternate data streams and UNC or device paths are rejected for target files). 27 read operations. Annotation, rename and type-definition tools return `capability_unavailable`, and no setting enables them. An existing Ghidra project is refused on Windows.
- IDA through an IDA MCP server (attached or headless profiles), JEB over loopback, JADX (x64 only), Apktool, adb, browser CDP and Playwright captures, Frida.
- Setup for Windows clients: Claude Desktop (see the MSIX rules in `clients.md`), Cursor (`%USERPROFILE%\.cursor\mcp.json`), Claude Code (`%USERPROFILE%\.claude.json`), Codex, Gemini CLI, Antigravity, and the others in the matrix. Launchers are absolute `node.exe` plus the script; no `.cmd` shim is written.

## What does not, and the alternative

| Need | Native Windows | Do this |
|---|---|---|
| Hopper | not available (`unsupported_host`), and `rea setup` cannot install it | Ghidra or IDA on Windows, or Hopper on a Mac or Linux machine |
| Kuna | refused before any target opens | REA, Node and Kuna **inside WSL2** |
| ELF, shared libraries (including Android `.so`) in Ghidra | `target_format_unsupported` | REA plus a **Linux** Ghidra and JDK inside WSL2 |
| Mach-O in Ghidra | `target_format_unsupported` | thin Mach-O through IDA, or Linux/macOS or WSL2 |
| Ghidra annotations and renames | unavailable on Windows | a separate Linux REA session in WSL2 (its state is its own; closing it discards ephemeral edits) |
| GDB and Rizin persistent debug sessions, process capture with a PTY, live terminal capture | Linux or macOS only | WSL2 |
| Packet captures with TShark limits, EVM analysis, firmware extraction with `prlimit` | Linux/macOS limiter | WSL2 |
| `rea import-reference-source` | `unsupported_host` | WSL2 |
| Hopper-only operations | unavailable | none on Windows |
| `REA_GHIDRA_CHECKPOINT_DIR` | needs a POSIX path | WSL2 |

## Native install on Windows, step by step

1. Check: `python scripts/check_env.py` (run). Node must be x64.
2. If Node is missing or old, with the owner's approval: `winget install --exact --id OpenJS.NodeJS.LTS`, then **reopen** PowerShell and recheck `node --version` against the ranges (the LTS must be in range; do not assume).
3. Install REA globally so registrations point at a stable path: `npm install --global rea-agents` (if PowerShell says running scripts is disabled, use `npm.cmd install --global rea-agents`; changing the execution policy is the owner's decision). The alternative `npx rea-agents setup` works but the saved launcher then points into the npx cache, which npm can clean later (the registration becomes `stale`).
4. `rea --version --json` and confirm `supported_runtime.satisfied` is true. If `rea` is not found, add the folder printed by `npm prefix --global` to `PATH` (owner approval) and reopen the terminal.
5. Close the target client completely (tray icon too), open a **normal** terminal (Start menu, not a terminal inside the client), and preview: `rea setup --client claude_code --dry-run --json`. Show the plan; after approval run `rea setup --client claude_code --yes`; restart the client.
6. Optional manual route for Claude Code, scoped to one project (run in that project, `CLAUDE_CONFIG_DIR` unset): `claude mcp add --scope local rea -- "C:\Program Files\nodejs\node.exe" "<global npm folder>\node_modules\rea-agents\scripts\rea.mjs" mcp`. Use the real node path (`where node`) and the real folder from `npm root --global`.
7. Ghidra on Windows (only if native PE analysis is needed): owner installs a Ghidra 12.2+ release and a full JDK (25 for 12.2), then in PowerShell `$env:GHIDRA_INSTALL_DIR = "<folder>"` and `$env:JAVA_HOME = "<folder>"`, `rea doctor --provider ghidra --json`, then rerun the setup preview so the registration carries both variables (or `rea config --set GHIDRA_INSTALL_DIR=<folder>`; the file lives at `%USERPROFILE%\.config\rea\rea.json`).
8. Verify (`doctor-and-recovery.md`): `rea doctor --client claude_code --skill --json`, then `binary_session` with `{}` in the client.

## PowerShell and path rules

- Environment: `$env:NAME = "value"`; remove with `Remove-Item Env:NAME`. A value set in one window does not reach a client that was already running; put it in the registration or `rea.json` and restart the client.
- Use forward slashes or doubled backslashes inside JSON files (`"C:/tools/ghidra"` or `"C:\\tools\\ghidra"`); quote any path with spaces.
- `rea.cmd` (CMD) expands `%NAME%`; prefer PowerShell. `rea.ps1` in the portable bundle keeps `%NAME%` and `!NAME!` literal.
- All `REA_*` paths absolute, with a drive letter or a UNC path with a real host name (`\\HOST\share`; `\\localhost\...` does not load in Node).
- `rea.json` is at `<home>\.config\rea\rea.json`, **not** `%APPDATA%`, unless `XDG_CONFIG_HOME` is an absolute path. Client files mostly use `%APPDATA%`, so the two differ.
- `rea doctor` prints its re-run command with PowerShell quoting on Windows.

## Using WSL2

When: Kuna, ELF or Mach-O through a Linux Ghidra, Ghidra annotations, GDB/Rizin sessions, PTY process capture, packet and firmware helpers.

1. Installing WSL2 and a distribution (`wsl --install`) needs administrator rights and often a reboot: general Windows knowledge, not stated by REA. Ask the owner first.
2. **Inside** the distribution (Ubuntu 24.04 was the one REA's checks used): install a Node.js release in range (not the distribution's `nodejs` package unless `node --version` is in range; `fnm` is the route REA's get-started page shows), `npm install --global rea-agents`, `ps` from procps if missing, and the Linux builds of the tools: a Linux x86_64 Ghidra release and Linux JDK (the Windows ones do not work), the Linux Kuna 1.1000 release, `gdb`, and so on. `REA_*` variables take **Linux** paths. Never point a variable at `C:\...` or `/mnt/c/...` for Kuna or other executables.
3. Run the agent that will use REA **inside WSL2** too, and register REA there (`rea setup --client <id>` inside the distribution, using the Linux client's config, for example `~/.claude.json` of Claude Code running in WSL2).
4. Targets on the Windows disk are readable under `/mnt/c/...`; REA reads them from there. For IDA attached mode with the GUI on Windows, REA documents that WSL can use the mounted alias of the original input.
5. A Windows-hosted client launching a WSL-hosted REA (for example with `wsl.exe` as the command) is **not documented by REA and not confirmed**. REA's own guidance is to run the MCP server in the environment that owns the provider: "connecting a client to the existing Windows server leaves the Windows boundary in place". If the owner wants it anyway, treat it as an experiment: add it by hand, verify with `binary_session`, and report it as unverified.
6. `rea doctor` has only a `wsl` flag in one Hopper diagnostic and no WSL-specific handling elsewhere in the code that was read.

## Portable Windows bundle

An experimental x64 directory with REA, production dependencies, the Windows native module and its own Node.js (no npm). Use PowerShell: `.\rea.ps1 setup --client codex --dry-run --json`, apply with `--yes`, verify `.\rea.ps1 doctor --client codex --skill --json`. Registrations store absolute paths inside that folder: **run `.\rea.ps1 uninstall` before moving or deleting it**, then `setup` again in the new place (a registration that points at the old bundle is treated as foreign and refused). It does not include Ghidra, Java, Hopper, browsers or toolchains and cannot update itself offline. If scripts are disabled: `& .\runtime\node.exe .\runtime\launch.mjs --help`. The verifier does not prove OS-level network isolation.

## Not confirmed

- A Windows client driving a WSL server (above); the `Private root DACL allows inheritance` remediation beyond its message; Windows arm64 beyond "needs an x64 Node".
- Behaviour on Windows 11 builds newer than those REA's CI used (Windows Server and `windows-latest` runners are named in REA's workflows).
- Whether the Claude Desktop Store build supports setup and uninstall (REA's documents say it was not verified).
