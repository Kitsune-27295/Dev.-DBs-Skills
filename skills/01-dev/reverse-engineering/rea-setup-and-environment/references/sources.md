# Sources, licences and what was not adopted

Read when auditing where a fact came from, before reusing any text, or when deciding whether a "confirmed" value is trustworthy. Retrieved 2026-12-19 from a read-only extract of the REA repository (package version 7.1.0; commit not recorded). Nothing was installed, built or run from the extract, and no network was used.

## Contents
- Sources read
- Licences
- How facts were checked
- Reading limits
- Not adopted
- Facts marked not confirmed

## Sources read

| Source | What it supplied | Read |
|---|---|---|
| `morluto/rea` docs: `getting-started/installation.md`, `client-configuration.md`, `cli.md`, `portable-windows.md`, `temporary-mcp-session.md`, `mcp-prompts.md` | install routes, flags, client files, timeouts, update and uninstall, Ghidra and Hopper steps | whole files by a batch reader; Ghidra, package-runner and readiness sections re-read by the author |
| `docs/reference/supported-targets.md`, `limits-and-recovery.md`, `rea-limit-inventory.md`, `providers/*.md`, `kuna-provider.md`, `guides/android/*.md`, `getting-started/*` | host matrix, provider setup, limits | by batch readers (some files partly); IDA, JEB, Kuna and Windows Ghidra guides re-read by the author |
| REA skill `reverse-engineer-anything`, `references/connection-and-recovery.md` | what the investigation skill already covers (so this skill does not repeat it) | whole file |
| REA source (`src/**`): `config/*`, `main/*`, `cli/setupCommands.ts`, `application/{SupportedClients,Doctor,Setup*,Uninstall*,ClientRegistration*,UserConfiguration*,Update*}`, provider configuration files for Kuna, JADX, Apktool, adb, Hopper discovery | variable tables, doctor checks, ownership rules, backups, exit codes | whole files by batch readers; `UserConfigurationLocation.ts`, `homeDirectory.ts`, `userConfig.ts`, `KunaInstallation.ts`, `JadxRelease.ts`, `package.json`, `install.sh`, `setupCommands.ts` re-read by the author |
| Batch analysis reports rea-01, 03, 04, 05, 09, 11, 12, 13, 14, 15, 16 | the first draft of every table | treated as data, spot-checked against the extract |

## Licences

- REA code, documents and skills: MIT, "Copyright (c) 2026 morluto" (`LICENSE`); no per-file SPDX headers. The facts in this skill (commands, paths, flags, limits, version numbers) are restated in the skill author's words, with product error strings kept only as short identifiers or quotes of a few words. No REA text block, script or file is copied. If a block of REA text is ever vendored, keep the MIT notice and an `UPSTREAM.md`.
- External tools named here are separate products with their own terms: IDA (Hex-Rays), Hopper and JEB are **commercial**; the REA repository says its MIT licence gives no right to them and that REA provides no key or activation. Kuna is Apache-2.0 according to REA's Kuna guide. The licences of Ghidra (Apache-2.0), adb (Apache-2.0), Apktool (Apache-2.0), JADX (Apache-2.0), GDB (GPL), Rizin (LGPL), Cutter (GPL), Binwalk and Unblob (MIT) come from general knowledge, not from the REA repository: verify before citing them. The licence of the `jadx-headless-mcp` bridge jar is not stated: **not confirmed**. Frida is LGPL-2.0 with the wxWindows exception according to REA's third-party notices.
- Craft Anything material is not used in this skill.

## How facts were checked

Each environment fact has one of three statuses in the references: **src** (read in the REA 7.1.0 source, and for the high-risk ones re-read by the skill author), **doc** (stated only in REA documentation), **nc** ("not confirmed"). The skill tells the agent how to probe each `nc` item on the machine: `--version`, `--help`, `rea config`, `rea doctor --json`, `binary_session`.

Re-checked directly by the author against the extract: Node ranges (`package.json` engines, `install.sh`), the `rea.json` location on every OS including Windows, its nine keys, the Kuna version-line pattern and probe limits, the JADX jar hash, and the setup, doctor and uninstall option schema (camelCase in the code, kebab-case in the documents). Everything else relies on the batch readers' accounts.

## Reading limits

The batch readers did not read in full: the Zod schemas of individual tools, the adb provider's pull, screencap and bugreport bodies, parts of the process supervisor, the managed-launcher shim, the TOML/YAML/Cordis serializers, the domain tables that hold some defaults (marked "dom." in the reports), and parts of the Ghidra and Hopper provider guides. No executed run of REA, of any provider or of any client was possible on the machine where this skill was written; nothing in it is "tested on a live install".

## Not adopted

- Maintainer material: build, test, CI, release, signing and website procedures; Husky hooks; verification lanes (`npm run verify:*`); pinned CI versions of tools (reproducing REA's CI is not a user task).
- The Hopper demo helper that clicks Hopper's registration dialog, and anything that automates a vendor licence step.
- Per-application tricks of the desktop-build workflow, the AgentEnv recording recipes and the benchmark and cost figures (product-specific and covered by the investigation skill).
- Third-party material in REA's case studies and fixtures (GPL, BSD, CC BY, AGPL data), logos, and contributor names and handles.
- Contributor and security contact details.
- REA's claim that its Electron hook "blocks external effects" (it only observes `child_process` and `dlopen`), the README's marketing wording, and old version milestones in guides ("npm 4.1.0 includes this").
- The `mcp.json` `npx` form as a recommended registration (it is the plugin and registry form, not what setup writes).

## Facts marked not confirmed

- Windows client launching a WSL-hosted server; Linux arm64 Ghidra native-component build commands; any value read as "dom." in the batch reports; the Frida server setup on devices; `REA_PWNDBG_*`, `REA_MITMDUMP_COMMAND`, `REA_XPROP_COMMAND`, `REA_DCONF_COMMAND`, `REA_JAVASCRIPT_PRLIMIT_COMMAND` behaviour; the `agentenv-framework` version currently pinned; Ghidra 13.x; licences marked "general knowledge"; client loading for the clients REA's docs list as not verified; the exact JSON written for `dsh`.
