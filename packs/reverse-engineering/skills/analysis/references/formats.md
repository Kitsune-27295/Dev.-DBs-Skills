# Triage and packaged formats

Contents: snippets, magic numbers, packaged applications, firmware.

```python
import collections, hashlib, math, re, sys

data = open(sys.argv[1], "rb").read()
print(len(data), hashlib.sha256(data).hexdigest(), data[:8].hex())
counts = collections.Counter(data)
print("entropy", round(-sum(c / len(data) * math.log2(c / len(data)) for c in counts.values()), 2))
for m in list(re.finditer(rb"[ -~]{6,}", data))[:40]:
    print(hex(m.start()), m.group().decode())
```

Also search UTF-16LE strings (`rb"(?:[ -~]\x00){6,}"`) in Windows binaries.

| Leading bytes | Usually |
|---|---|
| `MZ` | PE (or plain DOS); check the PE header offset at 0x3c |
| `7f 45 4c 46` | ELF |
| `cf fa ed fe`, `ce fa ed fe`, `ca fe ba be` | Mach-O (the last also Java class) |
| `50 4b 03 04` | ZIP: APK, JAR, IPA, wheel, VSIX, NuGet |
| `64 65 78 0a` | Android DEX |
| `00 61 73 6d` | WebAssembly |
| `1b 4c 75 61` | Lua bytecode |

## Packaged applications

- **Electron:** `resources/app.asar` holds JavaScript. Header: little-endian u32 fields, JSON length at byte 12, JSON from byte 16, file data after `8 + u32 at byte 4`; offsets in the JSON are strings. `npx @electron/asar extract` does it, but that downloads a package: ask first. Source maps may reveal original files. Unpacked companions sit in `app.asar.unpacked`. Static IPC, preload and window settings show wiring, not runtime behavior; a disabled inspect fuse means `--inspect` is ignored.
- **Android:** manifest, resources (Apktool) and code (JADX). With a release `mapping.txt`, check it matches the build. JNI registered at runtime is invisible statically. Update Apktool before decoding untrusted APKs: path traversal advisories were fixed in 2.9.2, in 2.9.3 (Windows) and in 3.0.2 (regression in 3.0.1); check current advisories.
- **.NET:** metadata and IL decompile well unless obfuscated; NativeAOT is native code. Serialized resources must not be deserialized.
- **PyInstaller, Bun `--compile`, Deno `compile`:** the native executable only boots; the application is in an embedded archive. Extract, then analyze the scripts. `.pyc` headers name the interpreter version.
- **Go:** module list and build settings are embedded; strings are not NUL-terminated (pointer and length pairs).
- **Rust:** a `cargo-auditable` section, when present, lists crates; its absence says nothing.

## Firmware

Carve headers first (uImage, SquashFS, UBI, vector tables). A raw image needs architecture, load address and entry point; an ARM Cortex-M vector table gives the initial stack and reset address (odd address means Thumb). Signature presence is not verification. Encrypted regions stay unknown: do not guess keys.
