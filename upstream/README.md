# Upstream Reference Mirror

Read-only mirror of the open-source MIT upstream skill repositories referenced in [`NOTICE.md`](../NOTICE.md), kept beside [`skills/`](../skills/) so maintainers can inspect original texts, audit foundation parity after edits, and retain an offline snapshot if an upstream repository is later privatized.

## Separation & licensing invariant

- **`upstream/` (tracked, MIT-verified only):** holds pinned copies plus each repository's `LICENSE` for:
  - [`pstack/`](pstack/) — `cursor/plugins` (`pstack/skills`, `pstack/LICENSE`, `pstack/README.md`; MIT)
  - [`ponytail/`](ponytail/) — `dietrichgebert/ponytail` (`skills/`, `benchmarks/`, `docs/`, `scripts/`, `LICENSE`, `README.md`; MIT)
  - [`mattpocock-skills/`](mattpocock-skills/) — `mattpocock/skills` (`skills/`, `LICENSE`, `README.md`, `SCOPE.md`; MIT)
- **`.upstream-local/` (git-ignored, never committed publicly):** local offline backup of `MarinaWyss/evaluating-ai-systems`, because that repository carries **no `LICENSE` file** (`all rights reserved`) and cannot be redistributed in this public MIT repository.
- This folder is isolated from [`skills/`](../skills/), [`MANIFEST.sha256`](../MANIFEST.sha256), [`FOUNDATION.sha256`](../FOUNDATION.sha256), [`package.json`](../package.json) `files`, and the MCP server.

## Commands (run)

```bash
python scripts/upstream_sync.py --selftest
python scripts/upstream_sync.py sync --public-only      # refresh upstream/ from MIT remotes
python scripts/upstream_sync.py sync --include-local    # also back up unlicensed repo into .upstream-local/
python scripts/upstream_sync.py --check-lock            # verify lockfile matches files on disk
python scripts/upstream_sync.py verify-foundation       # compare skills/ against upstream/ & FOUNDATION.sha256
```
