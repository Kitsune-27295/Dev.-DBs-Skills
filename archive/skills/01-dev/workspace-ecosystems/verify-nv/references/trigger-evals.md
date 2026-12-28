# Trigger evals for `verify-nv`

## Should trigger
1. "Verify narrative-vault-ecosystem with lint-imports, eco validate-map, mypy, ruff, and pytest."
2. "Check NV feature coverage and nv-harness-audit across the workspace."

## Should NOT trigger (near-miss)
1. "Verify Novo capability-ecosystem packages." -> `verify-cap`
2. "Draft a new narrative chapter inside the vault." -> `chapter-workflow`
