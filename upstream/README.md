# Upstream Reference Mirror

Read-only mirror of permissively licensed upstream repositories (skills and the tooling around them) referenced in [`NOTICE.md`](../NOTICE.md), kept beside [`archive/skills/`](../archive/skills/) so maintainers can inspect original texts, audit foundation parity after edits, and retain an offline snapshot if an upstream repository is later privatized.

## Separation & licensing invariant

- **`upstream/` (tracked; each source proves the licence it declares, MIT or BSD-3-Clause):** holds pinned copies plus each repository's `LICENSE` for:
  - [`pstack/`](pstack/) — `cursor/plugins` (`pstack/skills`, `pstack/LICENSE`, `pstack/README.md`; MIT)
  - [`ponytail/`](ponytail/) — `dietrichgebert/ponytail` (`skills/`, `benchmarks/`, `docs/`, `scripts/`, `LICENSE`, `README.md`; MIT)
  - [`mattpocock-skills/`](mattpocock-skills/) — `mattpocock/skills` (`skills/`, `LICENSE`, `README.md`, `SCOPE.md`; MIT)
  - [`ecc/`](ecc/) — `affaan-m/ECC` (`skills/`, `LICENSE`, `README.md`; MIT; pinned to tag `v2.2.3`)
  - [`agy-fast/`](agy-fast/) — `INK-Q/agy-fast` (whole repository; MIT; pinned to tag `v0.4.0`; inert reference, never run from here)
  - [`superpowers/`](superpowers/) — `obra/superpowers` (skills, hooks, host plugins, tests, docs; MIT; `assets/` logos left out)
  - [`chrome-devtools-mcp/`](chrome-devtools-mcp/) — `ChromeDevTools/chrome-devtools-mcp` (skills, docs, sources, manifests; **BSD-3-Clause**; tests left out)
  - [`markitdown/`](markitdown/) — `microsoft/markitdown` (package sources and READMEs; MIT; tests and their binary documents left out)
- **[`evaluating-ai-systems`](https://github.com/MarinaWyss/evaluating-ai-systems) (git submodule, no file committed here):** the repository carries **no `LICENSE` file**, so all rights stay with its author. GitHub lets others view and fork it ([terms, D.5](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service)), not republish it. This repository therefore records only the address of a GitHub fork, [`Kitsune-27295/evaluating-ai-systems`](https://github.com/Kitsune-27295/evaluating-ai-systems), and a commit. A public fork stays if the original is deleted; it does not update by itself, so the sync job runs `gh repo sync` first. `.gitmodules` sets `update = none`, so no clone or `npm` install fetches it. To read it locally: `git submodule update --init --checkout upstream/evaluating-ai-systems`. A private backup is kept at `Kitsune-27295/evaluating-ai-systems-mirror`. If the author adds a licence, move the source to `public` in the sync script.
- This folder is isolated from [`archive/skills/`](../archive/skills/), [`package.json`](../package.json) `files`, and the MCP server.

## Commands (run)

```bash
python scripts/upstream_sync.py --selftest
python scripts/upstream_sync.py sync                                    # refresh mirrors and submodule pointers
python scripts/upstream_sync.py sync --mirror-private   # also sync private GitHub mirror (fails if not private)
python scripts/upstream_sync.py sync --only <source_id>              # refresh one source, keep the rest of the lock
python scripts/upstream_sync.py --check-lock                            # verify lockfile matches files on disk
python scripts/upstream_sync.py verify-foundation                       # compare archive/skills/ against upstream/ & archive/FOUNDATION.sha256
```

## Autonomous GitHub Actions sync (`sync-upstream.yml`)

- Runs daily (every 24h, `cron: "0 8 * * *"`) and manually via `workflow_dispatch` on `ubuntu-latest` (unlimited minutes on public repositories).
- Add a repository secret named `UPSTREAM_SYNC_TOKEN` (a Fine-Grained PAT with **Contents: Read & Write** and **Pull requests: Read & Write** on `Dev.-DBs-Skills`, plus **Contents: Read & Write** on private `evaluating-ai-systems-mirror` and on the fork `evaluating-ai-systems`) so automated PRs trigger `ci.yml`, auto-squash-merge into `main` on green `verify`, and keep the private backup mirror synced automatically. Without `UPSTREAM_SYNC_TOKEN`, the workflow falls back gracefully to refreshing `upstream/` via `GITHUB_TOKEN`.
