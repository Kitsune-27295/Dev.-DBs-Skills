# ADR 0002: Flat catalog and one runtime for repository tooling

- Status: accepted (2026-12-28)

## Context

Validation, installation, hashing and frontmatter parsing existed twice, in JavaScript and in Python, with
different limits. Numbered scopes and per-scope entry points organised seven domains that are now archived.
`MANIFEST.sha256` was written by the same commit it verified, so it detected a bad copy but not tampering, and
every pair of skill changes conflicted on it.

## Decision

1. Skills live in `skills/<name>/`. No scopes, categories or per-scope servers. Add a level only when a second
   domain exists and the flat list is hard to read.
2. Repository tooling is Node only (`bin/cli.mjs`). Python stays as a CI dependency for the two
   checks bundled with `skill-creation-workflow` and for `scripts/upstream_sync.py`.
3. JavaScript ESM with JSDoc, type checked by `tsc --noEmit`. No build step, so
   `npx github:...` runs the sources as they are.
4. No committed manifest. Git proves content; `install` compares the copy with its source.
5. Node 22 or later. CI runs 22 and 24 on Ubuntu and Windows.

## Rejected

- TypeScript sources: needs a build before `npx github:` can run them.
- Keeping the Python tooling: two sources of truth for the same rules.
