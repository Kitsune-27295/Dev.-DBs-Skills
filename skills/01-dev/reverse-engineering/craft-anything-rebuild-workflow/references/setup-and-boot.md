# Minimum setup to run a rebuild, how to verify it, and plan B

Read when a rebuild cannot start, before the first run on a machine, or when a tool is missing. This is the minimum to *run* a rebuild; installing, registering the MCP server in agent clients, uninstalling and provider setup are the job of the companion skill `craft-anything-setup-and-operation`. Tags: **[code]** read in source for this skill, **[report]** from analysis, **[nc]** not confirmed, **[inf]** inference.

## Contents
1. What a rebuild needs
2. Get the product (three ways)
3. Verify before the first run
4. Start a run (CLI and MCP shapes)
5. Needed per target kind
6. Windows and WSL
7. Failure messages and fixes
8. Plan B when the product is missing

## 1. What a rebuild needs

1. The product's CLI (`craft-anything-cli`) or its desktop app, installed and starting.
2. **A coding agent signed in on the computer** to act as builder (Claude Code is supported first and runs the unmodified `claude` with the user's own login; the product never sees the account). Alternatively an AI backend with an API key, which makes the product run its own model loop with build tools. With neither, the run stops: "Building needs a coding agent (such as Claude Code) or an AI backend with an API key." The `claude` found must be the CLI, not the Claude desktop app (the product refuses the desktop app).
3. The program the stack needs on PATH (section 5 and `references/stacks-and-toolchains.md`).
4. A browser for website Study (the Flatpak build cannot reach the host browser).
5. Network only for what the target and the agent need.
6. For a local program target in Deep mode, Ghidra is used when installed (otherwise a rougher built-in decompiler). Optional.

## 2. Get the product (three ways)

- **Release binaries** **[report]**: Windows `.msi` or `-portable.zip` (x64, arm64; portable keeps settings next to the app); macOS universal `.dmg` (the CLI is inside the app: link `Contents/MacOS/craft-anything-cli` to a folder on PATH; a loose CLI zip may be blocked by Gatekeeper, fixable by downloading with `curl -fLO` and unpacking with `ditto -x -k`, or by removing the quarantine attribute); Linux AppImage (CLI via `<AppImage> --cli mcp`), Flatpak, `.deb`, `.rpm`, tarball; FreeBSD 15.1 or newer. Each release has `SHA256SUMS.txt`: verify the hash before running. The project's own installer scripts and nightly channel are out of scope here.
- **Build from source** **[code]**: requires Rust **1.97 or newer** (`rust-version = "1.97"`, edition 2024). Commands: `cargo run --release -p craft-anything` (desktop), `cargo install --path apps/craft-anything-cli` (CLI). On Debian or Ubuntu the desktop app also needs `build-essential libxkbcommon-dev libxkbcommon-x11-0 libwayland-dev libx11-dev libxrandr-dev libxi-dev libgl1-mesa-dev libgtk-3-dev` (the CI list omits two of them). Review the code before building: this is a supply-chain decision that belongs to the person.
- **Treat the product as untrusted until reviewed**: it runs a coding agent and project build scripts (`npm` scripts, `build.rs`) on the machine.

## 3. Verify before the first run

Run these, in order, and stop at the first failure (each exit code 0 means ok; `doctor` exits 1 on any problem):
1. `craft-anything-cli --version`
2. `craft-anything-cli doctor` prints lines `[ok|warn|FAIL|info] name: message` with a remediation arrow, then `healthy` or `problems found`. It also reports each AI backend's reach (`ai:<name> answered in N ms`) and, with no backend, "No AI backend is set up (optional)".
3. `craft-anything-cli capabilities` (JSON): `version`, `analysis_mode`, `tools` count, `toolsets[].tools[]` (`tool`, `available`, `needs_target`, `reason`), `engines[]` (`id`, `name`, `needed_for`, `found`, `path`, `installable_here`), `host`. Use `engines[]` to see whether Unity, Unreal or Godot are ready.
4. `craft-anything-cli ai list` (enabled backends), `ai detect`, `ai test <name>` (latency).
5. `python scripts/check_toolchains.py <stack-id>` (this skill, **run**) for the stack's program.
6. MCP proof (when starting runs through the tool): `initialize`, `tools/list`, then `tools/call core_session_show` returns `isError == false`.

Channels and exit codes of the CLI **[report]**: 0 success; 1 command failed (structured `{"error": ...}` on stdout, `error: ...` on stderr); 2 usage error; 130 interrupted (a second Ctrl-C exits at once). `mcp` writes only protocol on stdout. JSON is indented on a terminal, one line with `--compact`. To isolate a test from the real profile: `CRAFT_ANYTHING_CONFIG_DIR` (state, config, keys, logs, engines, projects) and `CRAFT_ANYTHING_NO_KEYCHAIN=1`.

## 4. Start a run (CLI and MCP shapes)

CLI **[code]**: `craft-anything-cli rebuild <target|-> "<request>"` with `--projects-dir`, `--project-folder` plus `--existing edit|start-from`, `--continue-in <folder>` (the request becomes a follow-up) with `--resume`, `--backend <name>`, `--rounds N` (default 2), `--unattended`, `--build-with <engine|stack>` (new projects), `--generate-assets` (new games; paid; needs the asset provider key; only the person turns it on). Global flags: `--deep` or `--clean-room` (exclusive; for this run only, nothing saved). Output lines: `Project: <folder>`, `[<step>] text`, `[Check N] NN% alike — note`, `Preview: <url>`, ending in `Done. ...` or `Stopped: ...`.

MCP **[code]**: `rebuild_start` with `request` (required), `target` (URL, absolute path or `-`), `project` plus `resume`, `project_folder`, `existing`, `build_with`, `backend`, `rounds`, `pictures` (absolute paths copied into `reference/`). Companion tools: `rebuild_status`, `rebuild_note`, `rebuild_note_withdraw`, `rebuild_stop` (pause), `rebuild_activity_show` (200 lines default, 2000 max, secrets hidden), `rebuild_question_ask`, `rebuild_questions_list`, `project_builder_set`. The builder-side `rebuild_check` waits 35 minutes by default (1 to 60).

## 5. Needed per target kind

| Target | Builder | On PATH or configured | Study needs | Check needs |
|---|---|---|---|---|
| Website (default stack) | coding agent | Node and `npm` (Builder's choice) | private browser | loopback server (the product's), `web_*` tools |
| Website, plain HTML | coding agent | nothing | browser | non-empty `index.html` |
| Local program or console app | coding agent | `cargo` for the Rust defaults | Deep: Ghidra optional; Clean room: nothing inside is read | the program is started with `--screenshot`; console programs are run with fixed inputs |
| Game | coding agent | stack program or engine editor (Settings, Engines) | Deep: game files; extraction optional | `--screenshot`, `--self-test`, `app/mechanics.json`, credits (Deep) |
| Unity, Unreal, Godot | coding agent | the editor, headless; Unity needs a license | same as game | engine batch build |

## 6. Windows and WSL

- Windows 11 is a first-class host **[report]**: `npm` is `npm.cmd`, Python is `python`, Unreal uses `RunUAT.bat`. Graphics: the desktop app tries DirectX 12 first, then WARP, Vulkan, OpenGL; if the window fails to open set `CRAFT_ANYTHING_RENDERER=software`. A resource compiler missing only warns at build time, unless `CRAFT_ANYTHING_REQUIRE_WINRES=1`.
- WSL **[inf, nc]**: the analyses give no WSL-specific facts. Treat WSL as Linux: Linux packages apply, a Windows game `.exe` is studied but not executed there, the desktop app needs a display, and the builder agent must be installed and signed in inside WSL separately from Windows. Probe with `doctor` inside WSL; do not assume Windows PATH tools are visible (they can be, but are slow and may be the wrong program).
- Linux: Flatpak is a sandbox; it cannot open the host browser (needed to study sites) and cannot use host compilers (needed to build). Use AppImage, deb, rpm or tarball for rebuilding.

## 7. Failure messages and fixes

| Message (as the product words it, shortened) | Meaning | Fix |
|---|---|---|
| "Building needs a coding agent ... or an AI backend with an API key" | no builder | install and sign in an agent, then `ai detect`; or add a key |
| "<agent> isn't signed in on this computer" / "sign-in has expired" | login | sign in with the agent's own login command |
| "Claude Code isn't installed: the `claude` found ... is the Claude desktop app" | wrong `claude` | install the CLI, fix PATH |
| "Craft Anything's helper program (craft-anything-cli) is missing, so the builder can't start" | CLI not found beside the app | install the CLI or fix PATH |
| "<stack> is built with <program>, which isn't on this computer" | missing toolchain | install it (Rust: rustup) and rerun; or other stack if the request did not name one |
| engine "isn't ready on this computer yet" | engine editor not set | Settings, Engines (or `--build-with`) |
| "No AI backend named ..." / "... is turned off" | backend name or switch | `ai list`, turn it on |
| "Craft Anything's tools did not start in Claude Code (server status: ...)" | MCP child failed | `doctor`; check the CLI path |
| "The API key was rejected" | bad key | replace the key (never on the command line) |
| "--build-with is for new projects" | stack fixed on an existing project | drop the flag |
| "This project is already building" | run in progress | `rebuild_note` or `rebuild_stop` |

## 8. Plan B when the product is missing or cannot be trusted yet

The loop is a method; run it by hand with the same numbers if the product is absent:
1. **Study**: capture each page at 1440, 768 and 390 px (full-page screenshots in a clean browser profile), take two captures a few seconds apart and mask the pixels that differ (noise), record design tokens (colors, fonts, sizes) and the list of menus and pop-ups; up to 4 pages by default. In Clean room do not read the page's scripts or network.
2. **Build** in a separate folder, never touching the evidence.
3. **Check**: serve the build locally and capture the same pages and widths; per width score = (layout similarity of block colors + SSIM of brightness) divided by 2, ignoring masked areas and using a tolerance of 24 in the pixel comparison; average widths then pages; list claims (no sideways scroll, no new console errors, every file loads, landmarks present) and unknowns (what you could not compare).
4. **Refine** with the exact numbers, at most 2 refinements for a first pass (6 is the interactive default), stopping when every claim holds, no unknowns remain and the score is at least 90, or after 2 builder turns with no file change, or 10 consecutive rounds where the build does not work.
5. Report with scope and unknowns. Use pixel-comparison tooling you already have; do not install anything without the person's approval.
