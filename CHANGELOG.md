# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/); versions follow [SemVer](https://semver.org/).

## [7.0.0] - 2026-12-29

Breaking. See [Migrate from v6](docs/how-to/migrate-from-v6.md).

### Changed

- The server is built on the official MCP TypeScript SDK and serves legacy and `2026-07-28` clients.
- Node 22 or later. Dependencies are pinned and locked.
- Skills live in `skills/<name>/`.

### Added

- 49 domain skills in 13 opt-in packs, synthesised from the sources left out of the core (ADR 0008);
  `--packs` on the server, `--pack` on the installer, one marketplace plugin per pack. `install` warns when the installed descriptions pass 15,000 characters.
  Trigger and effect measurements are in `docs/packs/`; the effect eval showed no gain.

- Every rule of `upstream/pstack` and `upstream/superpowers` is carried, with a parity ledger held by a test (ADR 0007).
- Skills `formal-verification` and `session-diagnosis`, references and portable scripts in the other skills.

- `skill-creation-workflow` covers sets of skills and skills that must hold under pressure.
- `upstream/evaluating-ai-systems` as a submodule pointer to an unlicensed source (no file is committed).
- References in 11 foundation skills from the other upstream repositories and the archive
  (docs/explanation/integration-matrix.md). No new skill.
- 26 mechanisms from a full read of the 293 ECC skills (docs/explanation/ecc-triage.md). No new skill.
- Further mechanisms from a full read of every other file in `upstream/` and `archive/`
  (docs/explanation/full-read-verdicts.tsv), including `reviewing-changes/references/untrusted-input-and-local-access.md`.
- A foundation of 13 skills synthesised from `pstack` and `superpowers` (ADR 0006), and a 5,000 character budget for
  descriptions.
- `ai-evals` is served again, with lessons from a second audit of its course source.
- `check` enforces rules the skills state about themselves: size, a done condition per step, a declared kind,
  front matter first in examples.
- Upstream mirrors of `obra/superpowers`, `ChromeDevTools/chrome-devtools-mcp` (BSD-3-Clause) and
  `microsoft/markitdown`; `upstream_sync.py sync --only`.
- `bin/cli.mjs` (`doctor`, `check`, `install`, `sync`), the MCP skills extension, `docs/`, `LICENSE`.

### Removed

- 147 skills, moved to `archive/`.
- Numbered scopes, per-scope servers, `install_skills` and `check_installed_skills`, the Python tooling for the
  catalog, `MANIFEST.sha256` and the generated catalog table.

### Fixed

- The server advertised `2026-07-28` without implementing it.
- Catalog listings could be stale after an update.
- The upstream mirror workflow failed when its branch already existed, and would then have reused a merged pull
  request.

## [6.0.0]

The last version with the full catalog, tagged `legacy-v6.0.0`.
