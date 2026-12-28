# Trigger evals for `component-authoring`

## Should trigger
1. "Add a new nv-* domain package to narrative-vault-ecosystem respecting the 5-layer hexagonal DAG."
2. "Register a new component module in ecosystem.map.yaml and verify lint-imports boundaries."

## Should NOT trigger (near-miss)
1. "Run the full narrative-vault verification suite across all packages." -> `verify-nv`
2. "Create a new package inside capability-ecosystem (Novo)." -> `package-authoring`
