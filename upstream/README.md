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
- **`evaluating-ai-systems/` (git-ignored, never committed):** `MarinaWyss/evaluating-ai-systems` carries **no `LICENSE` file** (all rights reserved), so this public repository cannot redistribute it. It is cloned here for local reading only, and the script refuses to sync it unless `.gitignore` lists the folder. The folder is absent on a fresh clone: run `python scripts/upstream_sync.py sync --include-local --only marina-wyss-evaluating-ai-systems`. A private backup is kept at `Kitsune-27295/evaluating-ai-systems-mirror` (`private: true`); clean-room notes live in the archived [`ai-evals/references/`](../archive/skills/01-dev/cloud-native-ai/ai-evals/references/).
- This folder is isolated from [`archive/skills/`](../archive/skills/), [`package.json`](../package.json) `files`, and the MCP server.

## Commands (run)

```bash
python scripts/upstream_sync.py --selftest
python scripts/upstream_sync.py sync --public-only                      # refresh upstream/ from the public remotes
python scripts/upstream_sync.py sync --include-local                    # also clone the unlicensed repo into its ignored folder
python scripts/upstream_sync.py sync --include-local --mirror-private   # also sync private GitHub mirror (fails if not private)
python scripts/upstream_sync.py sync --only <source_id>              # refresh one source, keep the rest of the lock
python scripts/upstream_sync.py --check-lock                            # verify lockfile matches files on disk
python scripts/upstream_sync.py verify-foundation                       # compare archive/skills/ against upstream/ & archive/FOUNDATION.sha256
```

## Autonomous GitHub Actions sync (`sync-upstream.yml`)

- Runs daily (every 24h, `cron: "0 8 * * *"`) and manually via `workflow_dispatch` on `ubuntu-latest` (unlimited minutes on public repositories).
- Add a repository secret named `UPSTREAM_SYNC_TOKEN` (a Fine-Grained PAT with **Contents: Read & Write** and **Pull requests: Read & Write** on `Dev.-DBs-Skills`, plus **Contents: Read & Write** on private `evaluating-ai-systems-mirror`) so automated PRs trigger `ci.yml`, auto-squash-merge into `main` on green `verify`, and keep the private backup mirror synced automatically. Without `UPSTREAM_SYNC_TOKEN`, the workflow falls back gracefully to refreshing `upstream/` via `GITHUB_TOKEN`.
