---
name: workspace-ops
description: "Running workspace-wide verification (`scripts/verify.py`), `ruff`, `ty check`, `pytest`, preparing diff-grounded PR/commit summaries, and keeping `main` and worktrees clean across `capability-ecosystem`. Not for editing `packages/cap-*` module internals (use package-authoring). Use when verifying the workspace, checking manifest parity, preparing clean commits/PRs, or finishing a branch."
---

# Workspace Ops Workflow

1. Sync dependencies cleanly: `uv sync --locked`.
2. Run `uv run python scripts/verify.py` first to execute manifest parity, DAG/purity AST checks, `ruff format --check .`, `ruff check .`, `ty check`, and `pytest --basetemp=.pytest_cache/tmp`; report exact outputs without claiming unrun checks or skipping assertions.
3. Inspect `git status --porcelain -uall` and `git diff` before commits, PR drafts, or branch/worktree cleanup: never delete uncommitted/untracked files (`rm`, `git clean`, `git stash`, `--force`) without explicit confirmation on that exact file list.
4. Keep PR/commit summaries strictly grounded in verified `file:line` diffs and `tests/consumer_surface.json` / `docs/flows.md`; do not `commit` or `push` without explicit user authorization (`Done when:` changesets validated and `scripts/verify.py` passes).

## Gotchas

- Never hand-edit `CHANGELOG.md` versions out of sync with `pyproject.toml`; use `.changesets/` + `tools.release version` with LF-only Markdown.
- Never run `git push --force` or create release tags before `scripts/verify.py` passes on the exact target commit.

## Quick Decision Checklist

- [ ] Explicit user authorization obtained before any `commit`, `tag`, or `push`?
- [ ] `tools.release changeset-check` and `scripts/verify.py` green on the exact commit?
