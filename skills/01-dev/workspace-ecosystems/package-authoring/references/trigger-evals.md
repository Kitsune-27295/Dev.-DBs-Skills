# Trigger evals for `package-authoring`

## Should trigger
1. "Create a new cap-* package in Novo respecting the 4-layer DAG and uv workspace wiring."
2. "Add pyproject.toml, src/ tests, and manifest entries for a new capability package."

## Should NOT trigger (near-miss)
1. "Run scripts/verify.py and check workspace hygiene across Novo." -> `verify-cap`
2. "Author a new nv-* package in narrative-vault-ecosystem." -> `component-authoring`
