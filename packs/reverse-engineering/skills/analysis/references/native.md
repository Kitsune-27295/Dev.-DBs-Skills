# Native analysis traps

Contents: decompiler limits, comparing builds, legacy VB6.

## Decompiler limits

- Function boundaries: stripped binaries need unwind tables (`.eh_frame`, PE exception directory) or heuristics; leaf functions on x64 Windows have no entry.
- A body can have gaps; a range from first to last address is not all code. Cleanup code can sit far away.
- Loader fixups make analysis memory differ from file bytes; a file offset is not an address. An incomplete read is not zero-filled.
- Jump tables and switch recovery fail quietly in some releases of a decompiler: check the assembly when control flow looks short.
- Cold imports are slow: raise the startup deadline and the client deadline, not the retry count.
- Keep original and derived artifacts (unpacked, patched) distinct with their hashes.

## Comparing two builds

Match by content (bytes, structural fingerprints, unique strings), not by address or ordinal. Report added or removed only with complete coverage on both sides; otherwise unknown. A static difference is a candidate, not proof of changed behavior. A config or metadata file is a fact about the file read, not about what runs.

## Visual Basic 6 native code (OCX or DLL)

PE32 and `MSVBVM60.DLL` alone do not show native code versus P-Code; corroborate object metadata, method tables and entry instructions. Keep public TYPELIB facts apart from recovered bodies. Differences that change behavior: a WORD store leaves the rest of a Variant; Empty, Null, a null string and an empty string differ; a returned conversion is not the ByRef copy-back; a bounds-error helper may return; HRESULT, hidden return value and EAX are separate channels. Do not register or load the control just to read declarations.
