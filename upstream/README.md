# Upstream Reference Mirror

Read-only mirror of the open-source MIT upstream skill repositories referenced in [`NOTICE.md`](../NOTICE.md), kept beside [`skills/`](../skills/) so maintainers can inspect original texts, audit foundation parity after edits, and retain an offline snapshot if an upstream repository is later privatized.

## Separation & licensing invariant

- **`upstream/` (tracked, MIT-verified only):** holds pinned copies plus each repository's `LICENSE` for:
  - [`pstack/`](pstack/) — `cursor/plugins` (`pstack/skills`, `pstack/LICENSE`, `pstack/README.md`; MIT)
  - [`ponytail/`](ponytail/) — `dietrichgebert/ponytail` (`skills/`, `benchmarks/`, `docs/`, `scripts/`, `LICENSE`, `README.md`; MIT)
  - [`mattpocock-skills/`](mattpocock-skills/) — `mattpocock/skills` (`skills/`, `LICENSE`, `README.md`, `SCOPE.md`; MIT)
  - [`ecc/`](ecc/) — `affaan-m/ECC` (`skills/`, `LICENSE`, `README.md`; MIT; pinned to tag `v2.2.3`)
- **`.upstream-local/` (git-ignored, never committed publicly):** local offline backup of `MarinaWyss/evaluating-ai-systems`, because that repository carries **no `LICENSE` file** (`all rights reserved`) and cannot be redistributed in this public MIT repository. A private cloud backup is also maintained at `Kitsune-27295/evaluating-ai-systems-mirror` (`private: true`), while clean-room theoretical notes live in [`skills/01-dev/cloud-native-ai/ai-evals/references/`](../skills/01-dev/cloud-native-ai/ai-evals/references/).
- This folder is isolated from [`skills/`](../skills/), [`MANIFEST.sha256`](../MANIFEST.sha256), [`FOUNDATION.sha256`](../FOUNDATION.sha256), [`package.json`](../package.json) `files`, and the MCP server.

## Referenced, not mirrored (no licence)

- [`google-antigravity/antigravity-cli`](https://github.com/google-antigravity/antigravity-cli) (read at `d39486385bb56a253078beda56e7f311a568a9a8`, 2026-12-22): the Antigravity CLI. The repository has no `LICENSE` file, so none of its content is redistributed here. `sync --include-local` keeps a copy in the git-ignored `.upstream-local/antigravity-cli/`.

## Commands (run)

```bash
python scripts/upstream_sync.py --selftest
python scripts/upstream_sync.py sync --public-only                      # refresh upstream/ from MIT remotes
python scripts/upstream_sync.py sync --include-local                    # also back up unlicensed repo into .upstream-local/
python scripts/upstream_sync.py sync --include-local --mirror-private   # also sync private GitHub mirror (fails if not private)
python scripts/upstream_sync.py --check-lock                            # verify lockfile matches files on disk
python scripts/upstream_sync.py verify-foundation                       # compare skills/ against upstream/ & FOUNDATION.sha256
```

## Autonomous GitHub Actions sync (`sync-upstream.yml`)

- Runs daily (every 24h, `cron: "0 8 * * *"`) and manually via `workflow_dispatch` on `ubuntu-latest` (unlimited minutes on public repositories).
- Add a repository secret named `UPSTREAM_SYNC_TOKEN` (a Fine-Grained PAT with **Contents: Read & Write** and **Pull requests: Read & Write** on `Dev.-DBs-Skills`, plus **Contents: Read & Write** on private `evaluating-ai-systems-mirror`) so automated PRs trigger `ci.yml`, auto-squash-merge into `main` on green `verify`, and keep the private backup mirror synced automatically. Without `UPSTREAM_SYNC_TOKEN`, the workflow falls back gracefully to refreshing `upstream/` via `GITHUB_TOKEN`.
