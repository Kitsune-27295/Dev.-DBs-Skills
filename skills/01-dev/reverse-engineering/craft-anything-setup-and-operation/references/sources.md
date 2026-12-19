# Sources

Read when auditing where a fact came from, which licence applies, or what was left out. Everything below was read as files from a local extraction of the repository; nothing was executed, built or downloaded, and the network was not used. Reading date: 2026-12-19.

## Contents
- Sources and what each gave
- Licence position
- Not adopted
- Not confirmed (probe on the machine)
- Reading limits

## Sources and what each gave

| Source (storytold/craft-anything, workspace version 0.7.0) | Contributed |
|---|---|
| `Cargo.toml` (root) | Rust 1.97 floor, edition 2024, resolver 3, pinned external repositories |
| `README.md` ("Get started", "Status") | install steps, package list, alpha status, project layout, responsible-use text |
| `apps/craft-anything-cli/src/lib.rs`, `setup_cmd.rs`, `main.rs` | subcommands and flags (`setup`, `doctor`, `uninstall`, `mcp`), global flags, exit behavior, output channels |
| `crates/setup/src/clients.rs`, `plan.rs`, `config.rs`, `doctor.rs`, `skill_recovery.md` | 24-client table, entry shapes, plan and transaction behavior, owned-entry rule, doctor checks, trap behavior |
| `crates/mcp/src/lib.rs`, `docs/claude-code.md`, `docs/codex.md`, `docs/cli.md` | toolsets, response caps, restricted mode, consent, Codex approval and reload facts |
| `crates/engine/src/settings.rs`, `tool.rs` | state-folder order, `CRAFT_ANYTHING_AGENT` values |
| `crates/ai/src/{keys,config,detect,billing,failure}.rs`, `cli_agents/*` | key storage order, `[ai]` layout, builder-agent table, approvals and Clean room support per agent |
| `docs/STATUS.md` ("Linux quick start") | verified Ubuntu 24.04 and Debian 13 build, two missing-package defects |
| `docs/releasing.md`, `packaging/**` | Windows MSI and portable facts, macOS signing facts, AppImage, Flatpak, FreeBSD, pinned packaging tools |
| `docs/tools.md`, `docs/tool-status.md`, `README.md` | tool counts that disagree (314, 315, 320) |
| `SECURITY.md`, `docs/licences.md`, `deny.toml`, `NOTICE`, brand licence | licence policy, brand restriction, supply-chain facts |

Intermediate analysis reports (written by other agents from the same files) were used as a map; consequential claims were re-read in source where cheap (CLI flag spellings, client paths, config folder order, `setup` with no client, pre-approved tools).

## Licence position

The repository is `MIT OR Apache-2.0` (separate `LICENSE-MIT` and `LICENSE-APACHE`, plus `NOTICE`). This skill restates facts and ideas in its own words; no file, prompt or table was copied. Short quotes are at most about 15 words. The investigation guide that the program installs into agent apps is vendored separately in this pack as `craft-anything`; it is not reproduced here.

## Not adopted

- The brand: the names and wordmark ArtCraft, the four brand SVG files and the raven app icon are not open source and were not reused.
- Fonts (OFL), icon set (ISC), the `vendor/` crates with their own licences, `CONTRIBUTORS.md` (personal data).
- The investigation method, evidence conventions and rebuild loop (owned by `craft-anything` and `craft-anything-rebuild-workflow`).
- Release-signing pipeline design, CI internals, i18n, design system, contributor workflow (product-specific, no failing task for this skill).
- Specific model names and dated beta headers found in docs and adapters (they age quickly).
- Any claim of parity between builder agents beyond what the adapter table shows.
- The generic agent rule asking `mcp` to require automation root flags: this app does not implement it.

## Not confirmed (probe on the machine)

| Item | Probe |
|---|---|
| Exact flag spellings `--yes`/`-y`, `--dry-run`, `--client`, `--all-detected`, `--no-skill`, `mcp` flags | `craft-anything-cli <command> --help` (spellings were read in source; the binary you have may differ) |
| MCP protocol versions accepted (`SUPPORTED_VERSIONS`) | defined in an external library not read; `doctor` self-test uses `2025-06-18` |
| Total tool count | `craft-anything-cli commands`, `capabilities` |
| Whether the CLI alone needs the full Linux package list | build it and read the error |
| WSL behavior | `check_env.py` on the WSL shell, then `doctor` |
| Whether Codex sees the full tool list after `setup` | live tool list in Codex |
| Whether the pinned packaging versions and hashes still resolve | not needed to install; check before building packages |
| `config.toml` complete key list | read your version's file, `ai --help`, Settings |
| Fedora, Arch, Wayland, a real clean screen | not tested by the project; test locally |
| Strict-JSON fix for an empty Pi file (write `{}`) | inference, not documented |
| macOS and Windows checks in `safety-and-supply-chain.md` against a given release | run them on the artifact; signer identity is for the owner to supply |

## Reading limits

Read in full: root manifest, CLI `setup_cmd.rs`, `clients.rs`, `plan.rs` (the selection part), `doctor` description, codex and Claude Code docs, STATUS Linux quick start, packaging scripts and docs (through the batch reports). Read only by structure or through the reports: the larger part of `crates/ai` (several multi-thousand-line files), `ROADMAP.md`, `STATUS.md` outside the Linux section, the setup crate's tests, the external libraries (`craft-jsonrpc`, `craft-mcp-server`, `craft-libs`). Docs sometimes disagree with code (tool counts, an out-of-date package list, a generic rule not implemented): when they do, this skill follows the code and says so.
