# Trigger evals for `verify-cap`

## Should trigger
1. "Run full Novo verification (ruff, ty, DAG, purity, pytest) via scripts/verify.py."
2. "Audit Novo feature coverage against verify-cap/features/README.md before release."

## Should NOT trigger (near-miss)
1. "Create a new cap-* package in Novo." -> `package-authoring`
2. "Verify Second Brain 99_System tests and vault audit." -> `verify-sb`
