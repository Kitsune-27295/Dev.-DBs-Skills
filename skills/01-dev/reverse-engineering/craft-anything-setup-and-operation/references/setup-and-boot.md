# Install, build and verify Craft Anything

Read when you must install, build, update, relocate or diagnose the program itself (not the agent-app registration: that is `clients-and-setup.md`). Facts were read from the project's source and docs at workspace version 0.7.0 (early alpha); nothing here was executed on a real install, so probe each value on the machine.

## Contents
- 1. Pick the route
- 2. Prerequisites and pinned versions
- 3. Build from source
- 4. Prebuilt releases per operating system
- 5. Windows 11 and WSL
- 6. Verify the install
- 7. Failure messages and fixes
- 8. Plan B when the program is missing
- 9. Packaging pins (only for people who build packages)

## 1. Pick the route

| Situation | Route |
|---|---|
| Windows or macOS, no need to read the code | Prebuilt release, after the review in `safety-and-supply-chain.md` |
| Linux, want the CLI and MCP server only | Release tarball or AppImage `--cli`, or `cargo install` of the CLI |
| Want a reviewed, reproducible binary | Build from a tagged commit with `--locked` (section 3) |
| Only need to test an idea | Throwaway user, VM or container with its own config folder (`CRAFT_ANYTHING_CONFIG_DIR`) |

The program is one engine behind three binaries: `craft-anything` (desktop app), `craft-anything-cli` (CLI, MCP server, `setup`, `doctor`) and `craft-anything-web` (browser viewer, WebAssembly, runs in the page only). Agent apps launch `craft-anything-cli mcp`; the desktop app launches the same CLI next to its own executable, so an app install without the CLI breaks every build (a documented release regression).

## 2. Prerequisites and pinned versions

| Item | Value | Where confirmed |
|---|---|---|
| Rust toolchain | 1.97 or newer; edition 2024; resolver 3 | root `Cargo.toml` (`rust-version`), README "Get started" |
| Rust used in the Linux test | 1.100.0 from rustup (2026-11-16) | project STATUS notes, "Linux quick start" |
| Debian/Ubuntu packages (desktop app) | `build-essential libxkbcommon-dev libxkbcommon-x11-0 libwayland-dev libx11-dev libxrandr-dev libxi-dev libgl1-mesa-dev libgtk-3-dev` | README, after two defects were fixed in the STATUS test |
| Verified distributions | Ubuntu 24.04 and Debian 13, x86-64, containers; app built in about 4 min | STATUS notes. Fedora, Arch, Wayland and a clean real screen: not confirmed |
| Network | GitHub reachable at build time (git dependencies) | root `Cargo.toml` |
| A coding agent signed in on the machine | Needed to build anything; Claude Code is supported first, `doctor` says what is missing | README "Get started" |
| FreeBSD | 15.1 or newer, tarball | README |
| macOS | deployment target 11.0 | packaging notes |
| MCP protocol used by `doctor` self-test | `2025-06-18` | setup crate |

Package-list history, so you can explain a failed build: the first README list lacked `build-essential` (no C compiler: link fails) and `libxkbcommon-x11-0` (window fails to open). The CI list omits both because CI images have them. Whether the CLI alone needs the whole list is not confirmed (the CLI crate does not depend on the UI crate); install the full list if its build fails.

## 3. Build from source

Run in a throwaway folder, not inside a folder that already holds important work. Review first (`safety-and-supply-chain.md`).

```sh
git clone https://github.com/storytold/craft-anything
cd craft-anything
git checkout <tag you reviewed>          # do not build a moving main
cargo install --path apps/craft-anything-cli --locked    # CLI as craft-anything-cli
cargo run --release -p craft-anything                    # desktop app (needs a screen)
craft-anything-cli doctor
```

- The README omits `--locked`. Without it `cargo install` ignores the lockfile and resolves newer dependency versions. Using `--locked` is this skill's recommendation, not a project instruction.
- The workspace also has `cargo xtask <cmd>` (an alias for the repo's `xtask` crate): `layers`, `fmt`, `tools`, `wasm`, `secrets`, `ci`, `version`. These are contributor tools. Do not run `xtask ci` as an install step.
- Windows: Rust MSVC toolchain plus the Windows SDK. If no resource compiler is found the build only warns; `CRAFT_ANYTHING_REQUIRE_WINRES=1` turns that into an error.
- The browser viewer: `trunk build --release` in `apps/craft-anything-web` (install `trunk` and the `wasm32-unknown-unknown` target). It never uploads the file; limit 512 MiB.
- Build channel variables (`CRAFT_ANYTHING_BUILD_CHANNEL`, `CRAFT_ANYTHING_VERSION`, `CRAFT_ANYTHING_BUILD_SHA`) are for release engineering. A wrong channel value aborts the build; leave them unset.
- A `RUSTUP_TOOLCHAIN` variable or a `rust-toolchain` file can pin an older compiler than 1.97; `rustc --version` inside the repo shows what is really used.

## 4. Prebuilt releases per operating system

All from the repository's Releases page; each release has `SHA256SUMS.txt`. Releases are still alpha.

| OS | Artifacts | Facts |
|---|---|---|
| Windows | `.msi`, `-portable.zip` (x64, arm64) | MSI is per machine: run it as administrator or with `ALLUSERS=1` (silent: `msiexec /qn`). It installs under `Program Files\Craft Anything`, adds App Paths entries so Win+R finds both programs, and ships `craft-anything-cli.exe` beside the app. Portable zip: a `portable.txt` file beside the exe moves settings, logs, project index and engine store into `CraftAnythingData\` and leaves `%APPDATA%` untouched. Both are Authenticode-signed in official releases; forks are not |
| macOS | universal `.dmg`; CLI zip | The CLI is inside the app after 0.2.0: link it with `ln -sf "/Applications/Craft Anything.app/Contents/MacOS/craft-anything-cli" ~/.local/bin/craft-anything-cli`. A loose CLI zip can fail Gatekeeper ("Apple could not verify"): download with `curl -fLO`, unpack with `ditto -x -k`, or remove quarantine on that one file after checking it |
| Linux | AppImage, Flatpak, `.deb`, `.rpm`, tarball (x86_64, aarch64; riscv64 as tarball, deb, rpm) | AppImage serves the CLI as `<AppImage> --cli mcp`, or through a symlink named `craft-anything-cli`. Set `CRAFT_ANYTHING_NO_DESKTOP_INTEGRATION=1` to stop the AppImage installing launcher entries. Flatpak is a sandbox: it cannot see host browsers or compilers (needed to study sites and build), yet it holds `--share=network`, `--filesystem=home:ro` and `--talk-name=org.freedesktop.Flatpak`; do not count on it as isolation |
| FreeBSD | tar.gz (x86_64, aarch64) | `tar -xzf <file> --strip-components 1 -C /usr/local` |
| Web | `craft-anything-web-<version>.zip` | Static files; serve `.wasm` as `application/wasm` over HTTPS |

Linux release packages need these runtime libraries (loaded at run time): glibc 2.35 or newer, `libxkbcommon0`, `libxkbcommon-x11-0`, `libwayland-client0`, `libx11-6`, `libx11-xcb1`, `libxcb1`, `libxcursor1`, `libxi6`, and Vulkan or EGL (`libvulkan1` or `libegl1`).

Verify every download against `SHA256SUMS.txt` before running it; macOS and Windows signature checks are in `safety-and-supply-chain.md`.

## 5. Windows 11 and WSL

- **Home folder.** Setup resolves the home as `USERPROFILE` first, then `HOME`, because MSYS2 and Cygwin point `HOME` elsewhere. Run `setup` from PowerShell or a normal prompt, not from a Git Bash that has a custom `HOME`.
- **Config folders.** Per-user app data is `%APPDATA%` (default `~\AppData\Roaming`); Hermes uses `%LOCALAPPDATA%\hermes`. The program's own state is `%APPDATA%\craft-anything` unless `CRAFT_ANYTHING_CONFIG_DIR` or `portable.txt` says otherwise.
- **Registered path.** Registrations store the absolute path of the CLI. The extended `\\?\` prefix is stripped because the Hermes client would not start with it. If you copy a registration by hand, write a plain `C:\...\craft-anything-cli.exe`.
- **Window will not open.** The renderer chain is DX12, then WARP, then Vulkan, then OpenGL; only DX12 is tried by default (Intel Vulkan and GL driver crashes). Try `CRAFT_ANYTHING_RENDERER=software` (WARP). A `starting` marker beside `desktop.log` records a native crash and triggers the fallback on the next start.
- **Claude Code on Windows.** The program refuses a `claude` that is the Claude desktop app (paths under `AnthropicClaude\`, `Claude.app`, `WindowsApps\Claude_*`). Install Claude Code separately and sign in once in a terminal (`claude auth login`).
- **npm shims.** A `.cmd` shim with no Node installed fails with "batch file arguments are invalid"; the cause is the missing interpreter.
- **WSL: not confirmed.** The project docs never mention WSL. What follows is inference from the home rules: a `setup` run inside WSL configures the Linux home (`~/.claude.json` and so on), not the Windows apps; a Windows agent app needs a Windows-side registration pointing at a Windows `craft-anything-cli.exe`. WSLg may supply a display for the desktop app; the project's container test had none and the app stopped with "neither WAYLAND_DISPLAY nor WAYLAND_SOCKET nor DISPLAY is set". Prefer the Windows install on Windows 11, and use WSL only for the CLI after you test it there (`check_env.py` reports a WSL flag).

## 6. Verify the install

Run in order; stop at the first failure and use section 7.

1. `craft-anything-cli --version` (exit 0). For the app: `craft-anything --version` prints without opening a window. A nightly build prints `CraftAnything <version> (nightly-v1)`.
2. `craft-anything-cli doctor` (exit 0 and a final line `healthy`). It checks the binary, duplicate copies on PATH, each client registration, the skill files, optional engines, AI backend reachability, and runs an MCP self-test (it starts `craft-anything-cli mcp`, sends `initialize`, `notifications/initialized`, `tools/list`, 20 s limit, and needs `serverInfo.name` equal to `craft-anything` and the session tool present). A clean Linux run listed 30 tools: that is the small core set, not a failure.
3. `craft-anything-cli capabilities` (JSON: version, mode, tool count, per-toolset availability, engines found) and `craft-anything-cli commands` (every tool as a subcommand). These two give the real tool count for this build; use them instead of any number written in a README.
4. In the connected agent app, call `core_session_show` (read-only; shows the mode). That proves the full path app, server, engine.
5. Optional: `craft-anything-cli ai detect` lists agents, keys and local servers it can find in about 1.5 s; `craft-anything-cli ai test <name>` checks one backend (it checks reachability and version, not model entitlement).

`doctor --json` is not offered: the project lists JSON output for `setup`, `doctor` and `ai` as unmet. Read the text, or the exit code.

## 7. Failure messages and fixes

| Message or symptom | Cause | Fix |
|---|---|---|
| `linker cc not found` | no C toolchain | install `build-essential` (Linux) or Xcode command line tools (macOS) |
| `Library libxkbcommon-x11.so could not be loaded` | X11 half of xkbcommon missing | `sudo apt-get install libxkbcommon-x11-0` |
| `neither WAYLAND_DISPLAY nor WAYLAND_SOCKET nor DISPLAY is set` | no screen (container, SSH, WSL without WSLg) | run the CLI instead, or give it a display |
| `craft-anything-cli` not found in a shell | not on PATH | add its folder to PATH; registrations use an absolute path, so apps may still work |
| MCP tool `mcp__craft-anything__core_action_approve ... not found`, log says executable `stdio` not found | the server command did not start (Claude Code's wording for any failed command) | run `craft-anything-cli mcp` in a terminal and read the error |
| `Craft Anything's tools did not start in Claude Code (server status: ...)` | same, seen by the app | same |
| `Claude Code isn't installed: the claude found ... is the Claude desktop app` | wrong `claude` | install Claude Code apart from the desktop app, sign in once |
| `Sign in to Claude Code` | not signed in | `claude auth login` (a separate config folder needs `CLAUDE_CONFIG_DIR`) |
| MSI says it must be installed for all users | per-machine package | rerun as administrator with `ALLUSERS=1` |
| Gatekeeper: Apple could not verify | quarantined loose CLI zip | download with `curl`, unpack with `ditto`, or clear quarantine on that file after verifying its hash |
| `Text file busy` while testing on Linux | binary replaced while running | stop the process, retry |
| `config.toml.broken` appears | the app set aside an unreadable config | repair or delete it deliberately; a newer config version is read but never rewritten |

## 8. Plan B when the program is missing

- **No Rust and no wish to install it:** use a prebuilt release; the Rust toolchain is only for source builds.
- **No network to GitHub:** the build cannot fetch its git dependencies (three organisation repos and patched UI forks). Use a release artifact copied from a machine that has network, verified against its checksum.
- **Release artifact blocked by policy:** build in a container or VM with network, copy only the verified `craft-anything-cli` binary.
- **Cannot install at all, but need an investigation:** say so and stop; do not fake tool output. Without the program, the vendored `craft-anything` skill's method still applies to evidence you collect by other means, and its CLI fallback is `craft-anything-cli <tool> ...` once a binary exists.
- **Agent app cannot load an MCP server:** the CLI alone still runs every tool as a subcommand (`craft-anything-cli triage <path>`), with one limit: each CLI call is one session, so a website opened in one call is not open in the next (use `mcp` or `rebuild` for multi-step website work).

## 9. Packaging pins (only for people who build packages)

Read from packaging scripts and notes; whether these exact versions and hashes still resolve today: not confirmed (nothing was downloaded).

| Tool | Pin |
|---|---|
| WiX (Windows MSI) | 5.0.2 (`dotnet tool install --global wix --version 5.0.2`) with `WixToolset.UI.wixext` and `WixToolset.Util.wixext` 5.0.2; MSI `UpgradeCode` fixed forever |
| appimagetool | 1.9.1, runtime `20251108`, both SHA-256 checked |
| Flatpak runtime | `org.freedesktop.Platform` 26.08; app id `ai.storyteller.craft-anything` |
| Linux build host | Ubuntu 22.04 (glibc 2.35) so packages run on newer distributions |
| nfpm | needed for deb and rpm |
| `.wasm` size cap | 24 MiB (Cloudflare 25 MiB) |
| Engines the program downloads | Rizin 0.9.1, Vineflower 1.12.0, Apktool 3.0.3, JADX 1.5.6, Temurin 21, adb r37.0.1, each with a SHA-256 pin; HTTPS enforced on every redirect |
