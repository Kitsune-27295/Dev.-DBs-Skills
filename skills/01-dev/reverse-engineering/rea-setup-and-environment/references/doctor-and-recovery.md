# REA doctor, boot sequence and recovery

Read when `rea doctor` or `rea mcp doctor` output must be interpreted, REA tools are missing from a client, the server does not start, a setup step fails, or you need the exit codes and error texts of the install path. Call-time failures during an investigation (`cleanup_incomplete`, `resource_constraint`, retry classes) are owned by the `reverse-engineer-anything` skill; this file covers the environment side only.

## Contents
- Three levels of "is it working"
- `rea doctor`
- Doctor JSON shape and check ids
- `rea mcp doctor`
- Boot sequence and exit codes
- Symptom to cause to fix
- Setup and install failure texts
- Escalate instead of looping

## Three levels of "is it working"

| Level | Command | Proves | Does not prove |
|---|---|---|---|
| 1. Registration | `rea doctor --client <id> --json` (+ `--skill`) | the client file has a valid, owned `rea` entry and the skill matches the installed version | that the client loaded it, or that a provider works |
| 2. Server boot | `rea mcp doctor --json` | this installation can start the production server with this terminal's runtime and environment, tool and prompt inventory match, catalog digest and version match | the client's registered command, the client's environment, any provider |
| 3. Live connection | inside the client: call `binary_session` with `{}`; read `result.tool_availability` | the client really talks to REA, and per-operation availability, reason and remediation in that server's environment | that a particular input is valid |

A healthy level 1 plus missing tools means: restart or reconnect the client, then read the client's own launch error for the `rea` server. Do not loop through setup.

## `rea doctor`

Read-only. Exit 0 when `healthy`, 1 otherwise.

- No scope option = **audit-wide**: every detected client, the skill and optional engines. `healthy` also counts things you never set up, so a working setup can print `healthy: false`; read `environment_healthy`, `configured_scope.healthy` and `configured_scope.failing_checks`. `configured_scope.argv` and `.command` hold the exact command that reports only what is configured (PowerShell quoting on Windows).
- Any of `--client <id>` (repeatable), `--provider <id>` (repeatable; `hopper`, `ghidra`, `ida`, `jadx`, `kuna`, `desktop_build`), `--skill`, makes it **explicit**: `scope.mode: "explicit"`, only `scope_checks` decide `healthy` and the exit code, the rest go to `informational_checks`. `--target <path>` adds a target check but alone keeps the report audit-wide. `--filter-output healthy` prints just the boolean.
- An invalid `REA_LOG_LEVEL` fails every scope. Invalid `REA_GHIDRA_STARTUP_TIMEOUT_MS` or `REA_HOPPER_STARTUP_TIMEOUT_MS` fail a scope that selects a client.
- With a project-scope registration the doctor does not run provider probes with the project's settings; pass `--provider` with settings chosen in your terminal.
- Plugin installs: `--client` and `--skill` report `missing` for a plugin-only install. Do not follow that remediation (see the install-and-verify file, "Plugin versus setup").

## Doctor JSON shape and check ids

Top level (shape from REA 7.1.0 source; fields can grow, treat unknown ones as data):

```
healthy, environment_healthy,
scope{mode, clients[], skill_clients?, providers[], skill, target|null},
scope_checks? (explicit only), informational_checks[],
configured_scope?{clients, providers, skill, healthy, argv, command, failing_checks} (audit-wide only),
providerInspections[], staticProviderSettings?{HOPPER_LAUNCHER_PATH|REA_ILSPY_CMD_PATH|REA_WABT_BIN_DIRECTORY:{value,source:"auto"|"config"|"env"}},
checks[]{name, ok, classification, detail?, details?, remediation?},
identity{cli_package_version, expected_skill_version, catalog{...}, installations{paths[], state:"single"|"multiple"|"unknown"},
  skill{installed_version, state:"aligned"|"stale"|"missing"|"unmanaged"|"unknown", remediation}, registrations[]}
```

Classifications: `healthy`, `missing_dependency`, `unsupported_host`, `missing_analysis_engine`, `config_drift`, `unknown`, `runtime_failure`, `unsupported_target`. Do **not** print or share `staticProviderSettings.*.value` blindly: it holds local paths.

| Check id | Meaning and usual fix |
|---|---|
| `node` | version in range (Bun: its Node compatibility version). Fix: install a supported Node. |
| `host` | macOS 12 or newer, Linux with an apt, dnf or pacman family, or "experimental Windows x64 Ghidra P0". |
| `hopper`, `hopper-shared-libraries`, `hopper-version`, `hopper-demo-runtime`, `hopper-python`, `hopper-startup-timeout` | Hopper readiness. `hopper-startup-timeout` never makes the report unhealthy. |
| `runtime-configuration:<NAME>` | an invalid variable (`config_drift`): fix it where the server starts (shell or client registration). |
| `<provider id>` and `<id>-<sub>` (for example `ghidra-native_decompiler`) | provider inspections: see `providers.md`. |
| `ilspycmd` | `REA_ILSPY_CMD_PATH` set: runs `<path> --version` (10 s). |
| `skill:identity` | skill version or tool count differs from the install. Fix: `rea setup --skill-client <client\|shared> --skill`. |
| `registration:<client>` | `aligned` or the state with `remediation`; a client not detected: "install or select it, then `rea setup --client <id>`". |
| `registration_timeout:<c>`, `registration_migration:<c>`, `registration_apple_events:<c>`, `registration_environment:<c>` | informational, always `ok: true`. |
| `doctor-resource-cleanup` | the doctor's own cleanup failed; resolve and rerun. |
| `provider:<id>` | a provider you explicitly asked for is unavailable. |
| `desktop_build-*` | host, node, ps, docker, docker-daemon, disk (20 GB), agent-env, archive, registration, skill; informational `-solve-endpoint` and `-leftover-containers`. |

Subprocesses the doctor runs have a 10 s timeout and a 64 KiB output cap. Audit-wide health needs at least one available provider (Hopper or any inspection `available`).

## `rea mcp doctor`

Starts `node <dispatcher> mcp` with `HOPPER_TARGET_*` removed, limited stderr (64 KiB), frame limit 8 MiB and operation limit 32 MiB, and checks: `initialize` (server name `rea`, version equals the package), `inventory:tools` and `inventory:prompts` (no missing, extra or duplicate), `server-identity` (package version and catalog digest), `request-flow` (`binary_session` with no target), `transport`, `cleanup`, plus one check per invalid startup budget. Output defaults to TOON; add `--json`, `--format`, `--full-output`. Exit 0 only if healthy. A tool-family scope that excludes `session` makes `request-flow` unavailable.

## Boot sequence and exit codes

`rea mcp` (stdio) boots as: classify the entry point (`mcp` alone is stdio; `--http`, `--host`, `--port`, `--allowed-hosts` switch to HTTP, which this skill does not use) → read `rea.json` as defaults (the environment wins) → parse the environment into the configuration (failure prints a short message and exits 1) → pick the **deferred** runtime (serves the recorded tool catalog after a SHA-256 check and starts the real runtime on the first call) or the **eager** one (needed when `HOPPER_TARGET_PATH` is set, in hot-cold with families, or for HTTP) → open the initial target if any (failure exits 1) → load optional providers (a failure is a warning only) → serve on stdio. Logs go to stderr as JSON lines; stdout is the protocol.

| Exit | When |
|---|---|
| 0 | normal run, `--help`, cancelled at startup, healthy doctor |
| 1 | invalid configuration, start failure (`SERVER_START_FAILED`, with the cause redacted), initial target did not open, shutdown failure, stdio drain timeout 30 s, CLI command failure, unhealthy doctor, running `dist/cli.js` directly |
| 3 | only `rea audit-release-exposure --fail-on <level>` when a check is exposed |
| 130, 143 | SIGINT, SIGTERM (also for the HTTP server) |
| 141 | the reader of a pipe closed (`| head`); use `set -o pipefail` |

`MCP_CONNECTION_START_FAILED` on stderr means the transport could not start. A client that shows only "server failed to start" needs its own log: run the registered command by hand in a normal terminal (`<node> <rea.mjs> mcp`) and read stderr, then stop it.

## Symptom to cause to fix

| Symptom | Likely cause | Fix |
|---|---|---|
| No REA tools in the session | skill installed but MCP never registered; plugin disabled; client not restarted | `rea doctor --client <id> --json`; plugin: `claude plugin list`, `/mcp`, `codex plugin list`; else setup plan, approve, restart |
| Doctor says `missing` and you installed the plugin | plugin-only install | do **not** run setup (it would add a second `rea` server); fix the plugin |
| Doctor `stale`, command uses `npx` or a path that no longer exists | package-runner registration, or the npx cache was cleaned | install globally (`npm install --global rea-agents`), `rea setup --client <id> --dry-run --json`, approve, restart |
| `ERR_MODULE_NOT_FOUND` under `_npx/<key>/node_modules` | corrupted npx cache entry | `npm config get cache`; `npm cache npx ls`; `npm cache npx rm <key>`; rerun (Windows: `npm.cmd`, `npx.cmd`). Do not rename files or disable antivirus; `npm cache verify` does not restore extracted files |
| `EOVERRIDE` before REA starts | `npx` inspected the project's npm workspace | register a direct launcher: global install plus `rea setup`; keep the client's working directory |
| `foreign` or `unknown` identity | another `rea` entry or a relative or unresolved launcher | setup refuses to overwrite; rename or remove that entry by hand, then rerun |
| `Node.js X is unsupported` | outside the ranges | install a supported Node and reopen the terminal |
| PowerShell: "running scripts is disabled" | execution policy blocks `npm.ps1`, `npx.ps1` | use `npm.cmd` and `npx.cmd`; do not change the policy without the owner's approval |
| `rea` not found after global install | npm global folder not on `PATH` | `npm prefix --global` (Windows: that folder holds `rea.cmd`; POSIX: its `bin`); add to `PATH` with approval; reopen the terminal |
| Setup refuses: terminal started inside the app / MSIX | redirected filesystem view | quit the app fully, use a normal terminal |
| `Private root DACL allows inheritance` | Windows private-runtime folder permissions too loose | REA reports it from `rea doctor`; follow its remediation text and do not loosen permissions further (**not confirmed** beyond the message) |
| Registered, tools listed, calls fail `provider_unavailable` or `capability_unavailable` | no provider in the **server's** environment | `binary_session` → `tool_availability`; set the variable in the client registration, restart |
| `ambiguous` | two usable providers | choose with `provider_id`, `--provider`, or `REA_ANALYSIS_PROVIDER` |
| `target_format_unsupported` on ELF or Mach-O (Windows, Ghidra) | Windows P0 limit | run REA and a Linux provider inside WSL2, or use IDA for thin Mach-O |
| `unsupported_host` for Hopper or Kuna on Windows | not available on Windows | Ghidra or IDA; Kuna inside WSL2 |
| `timed out awaiting tools/call` | client deadline | raise the client deadline (`clients.md`); do not repeat the same call |
| `Server-sent event exceeded the 1048576 byte limit`, or a tool-count error | catalog too big for the client | `--tool-families` or hot-cold, `REA_MCP_OUTPUT_SCHEMA_PROFILE=compact` |
| REA exits at once with a log-level message | invalid `REA_LOG_LEVEL` | unset it |
| `Invalid REA user configuration` | bad `rea.json` | fix or remove the file (a `.rea.backup` may exist) |
| Setup says "needs_confirmation" | no `--yes`, no TTY | show the plan to the owner, rerun with `--yes` after approval |
| `rea.json.lock` exists | an edit died | confirm no edit runs, remove the empty lock directory |

## Setup and install failure texts

- Curl installer: `REA installation failed: ...` (unsupported Node, missing `curl`, tag not matching `rea-agents-<semver>`, a `+build` version, version mismatch after install). It warns when `rea` is not on `PATH` or resolves to another installation.
- Hopper install failure codes: `unsupported_host`, `incompatible_host_version`, `download_failed`, `integrity_mismatch`, `authorization_or_package_manager_failed`, `launcher_missing`, `runtime_dependency_unavailable`, `unsupported_hopper_build`, `setup_cancelled`, `destination_exists` (reuse or move aside), `publisher_verification_failed`, `copy_failed`, `skill_install_failed`, `cleanup_failed` and a few more; each carries a fixed remediation. Never bypass `integrity_mismatch` or `publisher_verification_failed`.
- A skill destination that is a symlink, or has a non-directory ancestor, is refused; backups are byte-exact and rollback happens only if identity and content still match.
- An unknown `--client` prints `Unsupported setup client: <id>.`; run `rea setup --help` or read `rea doctor --json` for the list.

## Escalate instead of looping

- One restart of the client, one re-run of `rea doctor` after a fix, one retry of a safe call. If the second attempt returns the same unchanged result, stop and report: observed text, command run, what you changed, what you did not try.
- Never fix a failing check by editing REA's files, weakening a security setting, or running a command the plan did not show. If a fix needs an install, an elevated command or a download, ask the owner.
