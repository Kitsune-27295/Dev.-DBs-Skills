---
name: verify-nv
description: "Project-local verification skill and feature map for narrative-vault-ecosystem: runs doctor checks, drives `eco run verify-all` and `nv validate`/`nv audit` against `narrative-template`, and records evidence. Not for authoring engine internals (use component-authoring) or repo release ops (use ecosystem-ops). Use when verifying changes across narrative-engine, narrative-harness, narrative-standards, or narrative-template."
---

# Verify `narrative-vault-ecosystem` (`nv`)

## Doctor (read-only health check)

```powershell
uv --directory narrative-engine run nv --help
uv run eco run verify-all
```

## Drive & Evidence

1. Run the 12-gate ecosystem verifier:
   ```powershell
   uv run eco run verify-all
   ```
2. Drive vault audit against the template vault (`audit` verifies seals, frontmatter, and formatting; `validate` also checks eval recall once a vault is indexed):
   ```powershell
   uv --directory narrative-engine run nv --vault ..\narrative-template audit
   ```

Verify JSON/exit status is `ok: true` with zero schema or seal mismatches (`Done when:` `eco run verify-all` and `nv audit` both pass).

## Gotchas

- Never edit `templates/vault-v9/` without keeping `nv audit` / `nv validate` aligned, and never weaken `lint-imports` or `mypy` contracts.

## Quick Decision Checklist

- [ ] `eco run verify-all` passed all ecosystem gates?
- [ ] `nv audit` confirmed `ok: true` with zero seal or frontmatter mismatches?

## Feature Map

Read [features/README.md](features/README.md) when looking up user-facing CLI commands, flags, or package entrypoints.
