# Release Exposure Audit

Read when auditing a build you ship, or one you are authorized to audit. Script: `scripts/exposure_checks.py`. Sources: [sources.md](sources.md) · Last verified 2026-11-30

The question is narrow: **what does this packaged build give to anyone who downloads it?** It is not a vulnerability scan of your code (`security-audit`), nor of your dependencies (`software-supply-chain-security`), nor a threat model (`threat-modeling`). It is also not a grade: there is no pass verdict, because a clean run only says these checks did not see these exposures in this coverage.

## 1. Run it

```text
python -I scripts/exposure_checks.py PATH_TO_UNPACKED_BUILD --json
python -I scripts/exposure_checks.py PATH_TO_UNPACKED_BUILD --fail-on high     # CI gate: exit 1 on an exposed high check
```

Targets: the unpacked release folder (best), or one zip, tar or asar of it. Run it on the artifact you will upload, after signing and packaging, not on the build folder before them. Nothing is executed or extracted.

## 2. Statuses and what they mean

| Status | Meaning | What you do |
|---|---|---|
| `exposed` | Seen. The row names the file and, where it applies, a rule id and offset; matched text is never shown | Apply the fixed remediation; for credentials rotate first |
| `not_observed` | Looked within the coverage and did not see it | Nothing; it is not a promise of absence |
| `unknown` | Could not decide (unreadable, over the read cap, layout not understood) | Raise the caps or inspect by hand, or leave as Gap |
| `not_assessed` | This script does not test it; the next probe is named | Run the named probe if the risk matters to you |

A check that cannot apply (no JavaScript, no executables, no Android manifest) is listed once under `coverage.inapplicable`, not as a pass. Read `coverage` first: listing truncation, files over the read cap and read failures all narrow what `not_observed` means.

## 3. The checks

| Id | Severity | What it looks for |
|---|---|---|
| `EXP-SOURCEMAP-SOURCES` | high | `.map` files, or inline maps, whose `sourcesContent` embeds original source |
| `EXP-DEBUG-COMPANION` | medium | `.pdb`, `.dSYM`, `.debug`, `.dbg`, `.dwp` shipped inside the artifact |
| `EXP-PE-PDB-PATH` | medium | Absolute build path in a PE debug directory (the row says if it contains a home segment) |
| `EXP-GO-BUILDPATH` | low | Go binaries embedding developer home paths for source files |
| `EXP-FUSE-RUN-AS-NODE` | high | Electron fuse that lets the binary act as a Node interpreter |
| `EXP-FUSE-NODE-OPTIONS-ENV` | medium | Electron fuse that honours `NODE_OPTIONS` |
| `EXP-FUSE-NODE-INSPECT` | medium | Electron fuse that honours inspector flags |
| `EXP-FUSE-ASAR-INTEGRITY` | medium | ASAR integrity validation not enabled |
| `EXP-FUSE-ONLY-ASAR` | medium | App code may load from outside the ASAR |
| `EXP-PAYLOAD-EXTRACTABLE` | low | Code readable by anyone: `app.asar`, loose app folder, injected Node single-executable blob, PyInstaller archive |
| `EXP-CREDENTIAL-MARKER` | high | Provider-shaped tokens and private key blocks in non-binary files (rule ids in `secret_path_scan.py`) |
| `EXP-HARDENING-NATIVE` | medium | Always `not_assessed` when native binaries exist; probes: PE DllCharacteristics, ELF RELRO, PIE, NX and canary, Mach-O signature and hardened runtime |
| `EXP-ANDROID-MANIFEST` | medium | Always `not_assessed` when a manifest exists; decode it and review debuggable, backup, cleartext traffic, exported components |

Remediations are fixed text in the script output, so a report and a ticket carry the same wording each time.

## 4. Reading results well

- **Payload extractable** is informational by design: an Electron app's code is readable. The remediation is to keep secrets and licence logic server-side, not to hide the archive.
- **Credential markers** are shapes, not proof of validity. A public client identifier or an example key is a false positive; a live key is an incident: rotate and revoke before removing it from the build, then look for the same key in history and logs (`database-exposure` for git history).
- **PE paths and Go paths** reveal the build machine layout and sometimes a user name; they are low risk alone and useful to an attacker mapping your environment.
- **Fuses** are read from a sentinel in the main binary and written from public documentation: check the result against the framework version you ship. A `removed` fuse is `unknown`.
- A `not_observed` for a binary larger than the cap is not a statement about the unread part.

## 5. In a release pipeline

Run on the final artifact; keep the JSON as a build record; fail the build on `--fail-on high`; track medium rows as work items. Never auto-fix by editing the artifact after signing. Re-run after each change, since packaging steps reintroduce files.

## 6. What this does not do

No dynamic testing, no dependency or licence audit, no malware scan, no check of server-side exposure, no assessment of obfuscation strength. It does not tell you the build is safe.
