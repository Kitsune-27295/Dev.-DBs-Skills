# Version and Artifact Comparison

Read when you must say what changed between two builds, two installs, two bundles or two functions. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. When to use

Release notes are missing or untrusted, a regression appeared, or a security fix must be located. Output is a set of candidate changes with evidence tiers, not a cause. Template: [assets/rea/version-comparison-report.md](../../assets/rea/version-comparison-report.md).

## 2. Without the engine

1. Fingerprint both (`artifact_fingerprint.py`); equal hashes end the work.
2. Inventory diff: `python -I scripts/rea_version_diff_inventory.py OLD NEW --strip N --ignore '*.map'`: added, removed, changed, rename candidates, unchanged count, unknown (unhashed) members. Folders, zip, tar and asar are accepted.
3. Tiered identity, strongest first: content digest, then structure (exports, imports, manifest keys, source-map identity), then names. A same-named member with a different digest is a candidate change; a same digest is unchanged, wherever it sits.
4. For each changed member of interest, compare like with like: manifests with manifests, JS with beautified JS and source maps, native with function inventories (`nm`, `objdump -d` per function hash), managed with member tables (`ilspycmd`, `monodis`).
5. Function matching by hand: pair by unique symbol, then by identical bytes after masking relocations; leftovers stay unpaired. Unpaired is not added or removed.
6. Rank candidates by the question (for example, a security fix: parsing, auth, crypto). Read the changed bodies, record the behaviour change as input, condition, output, effect.
7. If a run is allowed, check one case on both builds (rung 2) and note identical conditions.

## 3. With the REA tools

| Scope | Tools |
|---|---|
| Whole artifact inventories | `inspect_artifact` on each (summary), then `compare_artifacts` (path, content, metadata and graph relations; needs complete, compatible pages to claim equivalence or absence) |
| Application level (JS, Electron, Android, Apple graphs) | `compare_application_versions`, `compare_javascript_export_shapes`, `compare_source_to_bundle`, `project_*_application_graph` on each side |
| Native functions | `list_procedures` for each target (retain both), `match_native_functions` (unique symbol, then identical bytes), `compare_functions`, `find_changed_behavior` |
| Managed members, WASM interfaces | `compare_managed_members`, `compare_wasm_interfaces` |
| Web captures, process captures | `compare_web_captures`, `compare_web_screenshots`, `compare_process_captures`, `compare_static_and_observed_endpoints` |
| Sessions | `compare_bundles` for two evidence exports |

Prompt `compare_application_versions` outlines the workflow. Retain the procedures evidence from each target BEFORE switching targets: a session holds one engine target at a time.

## 4. Evidence and ledger rules

- Both sides get the same tool, version, settings and coverage; otherwise differences may be tooling artifacts.
- Absence of a call path with an incomplete frontier is Unknown. Truncated pages cannot prove "unchanged".
- A matching name across builds does not mean unchanged code; compare bodies as independent evidence and leave auto-generated names out of matching.
- A static difference is a candidate change; co-change is not causation; a build timestamp change is not a behaviour change.
- Record excluded groups (ignored globs, unhashed members) in the report.

## 5. Effects-ladder level

Rung 0 to 1 for everything above. Behavioural confirmation is rung 2 and a separate request: [runtime](runtime-instrumentation-frida-gdb-rizin.md).

## 6. Pitfalls

- Comparing an installed (patched, re-signed) tree against a pristine archive.
- Hashing resources that embed build time and calling everything changed.
- Treating a decompiled diff as a source diff.
- Declaring "security fix" from a size change.

## 7. Report snippet

> `<old>` (SHA-256 `<h1>`) versus `<new>` (SHA-256 `<h2>`): `<a>` added, `<r>` removed, `<c>` changed, `<n>` rename candidates, `<u>` unknown, ignored `<globs>`. Candidate behaviour changes: `<ids>` (static). Not established: runtime effect, intent, causes.

## 8. Legal and safety

Diffing a vendor's update to locate a vulnerability is security research: follow a disclosure route and do not publish exploit details. Redistributing either build or its extracted files is not allowed by this work.
