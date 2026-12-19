# Sources

Clean-room synthesis (ideas only, pack wording):
- `github-actions-hardening` (`github-copilot`): trust boundary matrix (`pull_request` vs `pull_request_target`/`workflow_run`), `${{ }}` pre-shell expansion injection, `env:` mitigation, `$GITHUB_ENV`/`$GITHUB_OUTPUT` newline injection, `permissions: {}`, 40-char SHA pinning, `persist-credentials: false`, OIDC.
- `github-actions` (`callstack`): composite actions, artifact IDs via `actions/upload-artifact@v4` + `gh run download`, and deterministic CI matrix gate structure.

## Three-role signing fold (2026-12-19)

`references/three-role-signing.md` restates, in the pack's own words, release-pipeline ideas read from two open-source repositories. No text or code was copied; short quotes, if any, are under 15 words.

| Topic | Source read | Licence | Retrieved status |
|---|---|---|---|
| Build without secrets, sign without building, verify without secrets; refusal of signing variables in build and verify; no signing fallback; exclusive output creation; archive intake limits; exact-output verification with an empty environment | Craft Anything (`storytold/craft-anything`) nightly packaging scripts (shared library, macOS sign and verify scripts, Windows signing script) | MIT OR Apache-2.0 | Read in full from the local extract on 2026-12-19; nothing executed |
| Workflow wiring (reviewed secret list, environment only on the signing callee, dispatch as transport only, serialization, no cache in the trusted closure, reviewed actor list) and the mutation tests that prove it | Craft Anything nightly release test module and workflow files | MIT OR Apache-2.0 | Test module read by structure and key assertions; workflow files spot-checked; the policy file and the shared workflows in another repository were not read |
| Per-download SHA-256 pins, SHA-pinned actions, `persist-credentials: false`, `--ignore-scripts`, claim-before-publish, published-bytes comparison, fail on missing required tools | REA (`morluto/rea`) CI, scripts and testing guide; Craft Anything packaging scripts | REA: MIT. Craft Anything: MIT OR Apache-2.0 | Read via internal batch reports; action pins spot-checked in the REA workflow files |
| Review points left open (unpinned signing client, `http://` timestamp, password arguments, `@main` shared workflows, Flatpak host-talk permission, unsigned-fallback exit code) | Craft Anything signing script, packaging scripts, Flatpak manifest, workflow files and their tests | MIT OR Apache-2.0 | Confirmed in the files named; reported as observations about the source at read time, not as defects of the product |

Not adopted: certificate subjects, key fingerprints, team ids, release-manager account names, workflow and repository ids from the policy and test files (public but organizational), branding, and any code. Not verified: no pipeline was run; claims describe what the files state, and the validity of pinned hashes and URLs was not checked.
