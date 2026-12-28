# Install, register, verify, update and uninstall REA

Read when you will install REA, register it in a client, prove it works, update it, or remove it. Commands show PowerShell and POSIX forms where they differ. Preview, approve, apply, restart, verify is the order every time.

## Contents
- Prerequisites
- Choose a route
- Install and register (default route)
- Plugin versus setup
- Verify
- First smoke test without any provider
- Update
- Uninstall
- Other routes: temporary session, portable, skill-only, source checkout, rollback

## Prerequisites

| Need | Rule | Confirmed in |
|---|---|---|
| Node.js | **22.x at 22.23.4 or newer, 24.x at 24.22.1 or newer, or 26.12.1 or newer.** Node 23, 25, 26.x older than 26.12.1 and prereleases are not supported (`engines` is `^22.23.4 \|\| ^24.22.1 \|\| >=26.12.1`). The npm that ships with it is used; REA never upgrades Node or npm. SQLite inspection needs 24.22.1+ or 26.12.1+ (not Node 22). | REA 7.1.0 `package.json`, `install.sh`, docs |
| Bun | accepted as a runtime (doctor checks Bun's declared Node compatibility); global update needs Bun 1.2.17 or newer; REA's CI tests Node only | docs |
| macOS | 12 or newer. macOS 12 to 13.4: use Node 22 (official Node 24 and 26 need 13.5+). First run may need the Swift toolchain (a helper is built and verified; `REA_DARWIN_SWIFTC_PATH`) | docs |
| Linux | kernel 4.18 and glibc 2.28 baseline; a procps-compatible `ps` at `/bin/ps`, `/usr/bin/ps` or the NixOS path (needed for JavaScript analysis and every tool that starts a process); doctor recognises apt, dnf and pacman families. Alpine: Node 26 musl build plus `apk add procps-ng`; live terminal capture needs a glibc Node. NixOS, Termux, FreeBSD: not fully verified | docs |
| Windows | 10 or newer on **x64** with an x64 Node.js. Details: `windows-and-wsl.md` | docs, source |

Install Node only with the owner's approval, then reopen the terminal and recheck the version (the output of the package manager is not proof that the version is in range):
- Windows: `winget install --exact --id OpenJS.NodeJS.LTS`
- macOS: the Node 24 LTS `.pkg` from nodejs.org (or `brew install node`; Node 22 on macOS 12 to 13.4)
- Linux: `fnm` (needs `curl` and `unzip`): `fnm install 24`, `fnm use 24`, `fnm default 24`. The distribution's `nodejs` package is often older than 22.23.4.

Run `python scripts/check_env.py` (run) first: it reports Node, `rea`, `rea.json`, provider variables, Java and Ghidra without changing anything.

## Choose a route

| Route | Use when | Note |
|---|---|---|
| **A. Global npm install, then `rea setup`** (recommended) | a normal workstation | the registration points at a stable install; `rea update` works |
| B. `npx rea-agents setup` | one-off, or Bun (`bunx rea-agents setup`) | REA's headline route. The saved launcher points into the npx cache; if npm cleans it the registration turns `stale` and `npx rea-agents@latest setup` repairs it. This skill prefers A for that reason (a judgement from reading the setup and doctor behaviour, not a REA rule) |
| C. curl installer (macOS, Linux) | no way to run npm yourself | unsigned; see `security-notes.md`. Linux installs to `~/.local/bin/rea` with `--prefix "$HOME/.local"` |
| D. Plugin (Claude Code, Codex, Cursor) | the owner wants marketplace distribution | bundles skill and server; **never also run `rea setup`** |
| E. Manual stdio entry | a client not in the matrix | absolute node and script path; see `clients.md` |
| F. Temporary session | try REA once without touching config | `rea --mcp` serves stdio in the current process |

## Install and register (default route)

1. Check the environment: `python scripts/check_env.py`.
2. Install: `npm install --global rea-agents` (Windows when scripts are blocked: `npm.cmd`; pin with `rea-agents@<exact version>` if the owner wants reproducibility). Without `--global`, `npm install rea-agents` only creates a project-local `node_modules/.bin` and no `rea` on `PATH`.
3. Confirm: `rea --version --json`. Expect `name`, `version`, `runtime{id,version}`, `platform`, `architecture`, `supported_runtime{range,satisfied}`; `satisfied` must be `true`. If `rea` is not found, `PATH` lacks npm's global folder (`npm prefix --global`).
4. Pick the client id (`clients.md`) and **preview**: `rea setup --client <id> --dry-run --json` from a folder outside the target project and outside any REA checkout, in a terminal the client did not start. `--dry-run` exits 0 with status `planned` and changes nothing. Set `REA_JEB_MCP_URL` or `REA_IDA_MCP_CONFIG` before this step if they must be in the plan.
5. Show the owner the plan: files and backup paths, the exact command written, provider variables, network origins (Hopper), whether the bundled skill is replaced. Add `--skill=false` to leave the skill, `--tool-families` and `--tool-catalog-profile` if the client has tool limits.
6. After approval: `rea setup --client <id> --yes` (add `--install-hopper` only if separately approved). Success text includes `<Client>: done`, `REA reverse-engineering skill: done` and `Restart <Client> to load REA`.
7. Quit the client fully (desktop apps: menu quit; Windows also the tray icon; terminal agents: exit and start again). Claude Desktop must be closed **before** step 6.
8. Verify (next section). Setup does not install engines; provider steps are in `providers.md`.

Which providers? If the owner has not said, do not guess: ask which target types they care about (native, Android, JavaScript, firmware) and which engines they already own. Static JavaScript and archive work needs none.

## Plugin versus setup

- A Claude Code, Codex or Cursor Marketplace plugin brings the skill **and** its own `rea` server. Doctor's `--client` and `--skill` checks and `rea setup` only know setup-owned state, so a plugin-only install shows `missing` and applying setup would add a second `rea` server. Choose one.
- Check a plugin with the client: `claude plugin list` and `/mcp` (Claude Code), `codex plugin list` (Codex), the plugin settings (Cursor). Claude Code and Codex plugins start a bootstrap pinned to one REA version and need `node` on the client's `PATH`; the Cursor plugin starts `npx` at the pinned version (network needed).
- To switch from plugin to setup, remove or disable the plugin first. Commands to add a plugin: Claude Code `/plugin marketplace add morluto/rea` then `/plugin install rea@rea`; Codex `codex plugin marketplace add morluto/rea` then `codex plugin add rea@rea`.
- A plugin's engines are checked through `binary_session`, not `rea doctor --provider` (the shell's environment can differ from the one the client gives the plugin server).

## Verify

Run the three levels in `doctor-and-recovery.md`, in order, and report which ones you ran:

1. `rea doctor --client <id> --skill --json` → expect `scope_checks` ok and the registration `aligned`.
2. `rea mcp doctor --json` → `healthy: true`.
3. In the client after the restart: call `binary_session` with `{}` and read `result.tool_availability`.
4. A provider: `rea doctor --provider <id> --json` and the same `tool_availability` entry.

Nothing else counts as verified: "the setup printed done" proves only that files were written.

## First smoke test without any provider

From a trusted folder, with an **absolute** path to a small JavaScript or Electron app you are allowed to inspect: `rea analyze-javascript-application <absolute path> --json` (or `npx -y rea-agents@latest analyze-javascript-application <absolute path> --json`). Each CLI call is a separate process: save large results with `--detail summary --evidence_output <new file>` and page them with `rea inspect-analysis-view`. Investigation method after this point belongs to the `reverse-engineer-anything` skill.

## Update

- `rea update` updates only the **global npm or Bun installation that owns the running CLI**. It does not update a source checkout or an npx-cache copy. It detects the install (Bun first, then npm), reads `dist-tags.latest` (10 s timeout), installs the exact release with scripts disabled, and checks `rea --version` equals it. Result `current`, `updated` or `failed` (reasons `unknown-install-method`, `version-check`, `install`, `verification`); an unknown install method stops before installing.
- Linux curl-prefix installs: `npm_config_prefix="$HOME/.local" rea update`.
- npx users: `npx rea-agents@latest setup` from a trusted folder; review the plan.
- After an update: restart clients; if doctor says the skill is stale run `rea setup --skill-client <client|shared> --dry-run --json`, review, then `--yes --json`; run `rea doctor --client <id> --skill --json`.
- If updating needs network or a Frida repair command, report it; do not run the printed repair unseen.

## Uninstall

1. Preview what exists: `rea doctor --json`. Decide scope with the owner.
2. `rea uninstall` removes the REA-owned `rea` entry from each client config (only if REA owns it; a foreign `rea` entry is kept) and the managed skill files (`SKILL.md` removed last; other files in that folder stay). It takes no `--client`.
3. `rea uninstall --project <dir>` removes owned registrations from project files in that directory only (no skills, no purge). `rea uninstall --purge-data` also deletes REA caches and state (`~/.rea/cache`, `~/.rea/state`, the default Kuna cache, the macOS helper cache, Linux Hopper release cache); a custom `REA_KUNA_CACHE_DIR` is kept and reported. `--project` with `--purge-data` is refused.
4. **Kept on purpose:** Hopper, Node, saved Evidence and captures, other tools' skills and servers, and `rea.json`. Remove `rea.json` and the global package yourself if wanted: `npm uninstall --global rea-agents`, and delete the file at the location in `environment-variables.md`.
5. Behaviour: it checks every client first; if any config is unreadable or its ownership is ambiguous the **whole** uninstall is skipped and nothing is removed. Otherwise clients are processed in order and the first failure stops the run ("rerun uninstall"). Each rewrite makes `<config>.rea.backup`, rereads, and restores on mismatch. Items end as `removed`, `retained`, `skipped` or `failed`; a read-only layer (Goose, system files) or an inline config is `retained` with manual instructions. Rerunning is safe.
6. Plugins are removed with the client's plugin command; `uninstall` does not see them. Claude Code local scope: `claude mcp remove --scope local rea`.
7. Verify: `rea doctor --json` shows no REA registration, and the client no longer lists the server after a restart. Move a portable bundle only after uninstalling it first.

## Other routes

- **Temporary session:** `rea --mcp` (or `rea mcp`) serves MCP on stdio in the current process and changes no config; when it ends REA closes its session and provider resources, but saved Evidence, caches and produced files remain. Registering through `rea mcp add --agent <id>` writes global scope unless `--no-global`; back up the file first and later remove only that entry.
- **Portable Windows bundle:** `windows-and-wsl.md`.
- **Skill-only:** `npx skills add morluto/rea --skill reverse-engineer-anything` installs instructions only: no MCP server, no engines.
- **Source checkout** (maintainers only): `git clone`, `npm ci --include=dev`, `npm run build:cached` (`build:direct` where Turborepo is unavailable) with the Node of `.nvmrc`; run it with `node <checkout>/scripts/rea.mjs` or `npm link`; never `npx rea-agents` inside it. After `git pull`, repeat install and build. The Windows native module is not built by those commands.
- **Rollback to an older release:** `npm exec --yes --package=rea-agents@<version> -- rea setup` (REA's example uses an old version); the plan will migrate registrations to that installation.
- **Reading the guides without the repository:** `rea guidance --query "<words>"` and `rea guided-workflows` list workflows and skill sections bundled with the package.
