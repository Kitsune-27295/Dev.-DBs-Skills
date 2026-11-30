# Artifact Extraction and Firmware

Read when the target is a container (package, installer, image, firmware, game archive) and you must list or unpack it before analysis. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. When to use

Any target that holds other files. Order: identify, list, hash, then extract only what a question needs, into a new empty folder. Each extracted file is a new artifact with its own fingerprint and its own gate line.

## 2. Without the engine

1. `artifact_fingerprint.py FILE`, then `archive_inventory.py ARCHIVE` (zip, tar, asar): flags traversal, links, encryption, size bombs; extracts nothing.
2. Other containers: `7z l`, `tar -tvf`, `xar -tf`, `hdiutil imageinfo` (macOS), `binwalk` (listing mode), `unblob` on a copy. Extract with `7z x -o<new-folder>` or the format's own tool, never into a folder holding other work.
3. Hash every member; keep a manifest (path, size, SHA-256) in the ledger.
4. Symlinks, hard links, devices and encrypted members are recorded as facts, not followed.
5. Unpacking from inside the destination folder is unsafe: planted modules or scripts run from the current directory. Pass paths as arguments from a neutral directory.

Magic-byte routing (public format descriptions, verify against a sample):

| Magic or marker | Container |
|---|---|
| `PK\x03\x04` | zip family: zip, jar, apk, ipa, aab, msix, appx, docx |
| `ustar`, gzip, xz, bzip2 headers | tar and compressed tar |
| `!<arch>` | ar archive (deb) |
| `xar!` | macOS pkg |
| `UnityFS`, `GDPC` | Unity bundle, Godot PCK |
| ESP image header, `UF2\n`, `:` Intel HEX lines, `S0` S-records | microcontroller images |
| Everything else | `file`, entropy, `binwalk` listing |

## 3. With the REA tools

- `inspect_artifact` (inventory) then `extract_artifact` (safe extraction into a fresh engine-owned folder); `detail` summary first, then `inspect_analysis_view` for pages. Covered kinds include zip family, ASAR, tar family, ar, PyInstaller archives, Bun, Deno and Node single-file executables, .NET single-file bundles, Godot, UnityFS, wxapkg, macOS pkg, DMG (listing only, no extraction), many firmware layouts (UEFI, ESP, FIT, uImage, bFLT, Android boot, OTA payloads, sparse and super images, UBI, ISO 9660), game ROM headers, GPU and media headers, Image4, and microcontroller formats.
- **Integrity policy**: the default fails when a member's digest contradicts its declaration (for example unpacked asar companions after re-signing). `integrity_policy: record-and-continue` keeps the observed bytes and records the contradiction; use it deliberately and note it.
- `occurrence_ids` select members to extract; symlinks and encrypted entries are reported as facts.
- **Firmware**: `inspect_firmware_regions` (Binwalk, listing), `extract_firmware` (Unblob into a new absolute folder, Linux), UEFI trio `inspect_uefi_firmware`, `extract_uefi_firmware`, `inspect_uefi_nvram`; ESP image and flash readers, `inspect_esp_nvs` (encrypted NVS is not decrypted), `inspect_firmware_vector_table`, `inspect_devicetree`, `inspect_byte_entropy`. Then `open_binary` on an extracted image.
- **Headerless images**: open a raw image only after choosing architecture, load address and entry point, from a header, a vector table or a documented memory map. Intel HEX, S-records, UF2, DfuSe, ESP and Mega Drive are containers: extract the region, then open it raw. Supported raw lanes include x86, x86_64, ARM, AArch64, 6502, 68k, 8051, Cortex-M and DOS COM. Seeds taken from byte patterns are inferences.
- `compare_artifacts` compares two inventories: [version comparison](version-and-artifact-comparison.md).
- `inspect_desktop_application` and `audit_release_exposure`: [js-electron](js-electron-web-bundles.md) and [release exposure](../release-exposure-audit.md).

## 4. Evidence rules

- Inventory counts need the "complete or paged" label. A missing member in a truncated page is Unknown.
- Name extractor and version: extractors differ on duplicates, long names and sparse files.
- Credentials, keys or certificates found in firmware: report rule id and location only; never reuse them against a device or service.
- Keep licence texts the vendor ships for the licence table.

## 5. Effects-ladder level

Rung 1. Extractors (Binwalk, Unblob, 7z) execute third-party parsers on hostile input; use a disposable VM or folder with no secrets. No emulation, no flashing, no boot of the image (that is rung 2 or 3 and a separate request).

## 6. Pitfalls

- Extracting twice into the same folder and mixing versions.
- Calling an encrypted section "empty".
- Treating an extracted filesystem path as the device's runtime path.
- DMG: mounting runs host code paths; list instead, or use a disposable machine.

## 7. Report snippet

> Container `<name>` (SHA-256 `<hash>`), `<kind>`, `<n>` members (`<complete or first N>`), flags: `<none or list>`. Extracted `<k>` members to a new folder with manifest `<file>`; encrypted `<n>`, links `<n>`. Extractor `<tool version>`.

## 8. Legal and safety

Firmware and installers may be licensed against inspection; confirm the right first. Never flash or boot a device you do not own. Secrets found are rotated by their owner, not tested.
