---
name: verify-sb
description: "Project-local verification skill and feature map for Second_Brain-Template-Framework: runs doctor checks, drives `sb status`, `sb --json audit`, and `99_System/scripts/verify.py`, and preserves evidence. Not for editing Obsidian Canvas or Bases syntax (use json-canvas or obsidian-bases). Use when verifying Second Brain template changes, engine upgrades, or vault capture integrity."
---

# Verify `Second_Brain-Template-Framework` (`sb`)

## Doctor (read-only health check)

```powershell
uv --directory 99_System run --no-sync sb --vault .. status
uv --directory 99_System run --no-sync python scripts/verify.py
```

## Drive & Evidence

1. Run architecture, purity, lint, typecheck, and unit tests:
   ```powershell
   uv --directory 99_System run --no-sync python scripts/verify.py
   ```
2. Run sealed-capture and frontmatter audit against the template vault:
   ```powershell
   uv --directory 99_System run --no-sync sb --vault .. --json audit
   ```

Confirm `sealed_mismatches: []`, `invalid_frontmatter: []`, and `format_issues: []`. (`Done when:` `verify.py` and `sb audit` both exit 0 with empty failure arrays.)

## Gotchas

- Always pass `--no-sync` inside `99_System` when verifying a locked environment, and never edit `.vault/*.db` directly.

## Quick Decision Checklist

- [ ] `99_System/scripts/verify.py` passed?
- [ ] `sb --vault .. --json audit` confirmed empty `sealed_mismatches`, `invalid_frontmatter`, and `format_issues`?

## Feature Map

Read [features/README.md](features/README.md) when looking up user-facing CLI commands, flags, or vault entrypoints.
