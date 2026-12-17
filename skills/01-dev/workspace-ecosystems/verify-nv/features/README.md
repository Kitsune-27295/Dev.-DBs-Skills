# `narrative-vault-ecosystem` Feature Map

| Feature | Surface | Entry / Driver | Observable Proof |
|---|---|---|---|
| Ecosystem 12-Gate Check | CLI (`eco`) | `uv run eco run verify-all` | JSON output shows `"ok": true` across all 12 gates |
| Vault Seal & Link Audit | CLI (`nv`) | `uv --directory narrative-engine run nv --vault ..\narrative-template audit` | `sealed_mismatches: []`, `invalid_frontmatter: []`, `format_issues: []` |
| Full Vault Eval Gate | CLI (`nv`) | `uv --directory narrative-engine run nv --vault <indexed-vault> validate` | `ok: true` with non-zero eval recall on an indexed vault |
| Template Parity & Sync | Harness | `narrative-harness` | Covered by `eco run verify-all` |
