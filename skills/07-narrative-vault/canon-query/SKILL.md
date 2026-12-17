---
name: canon-query
description: "Query story canon, characters, and worldbuilding without fanon bleed using nv search, nv context, and nv ask. Not for editing chapters (use chapter-workflow) or clipping URLs (use source-ingest). Use when answering continuity questions, verifying canon facts, or assembling cited RAG briefs."
---

# Canon Query & Anti-Bleed

One idea: **always isolate canon from `Simulations/` fanon and abstain when indexed evidence is missing.**

## 1. Run Canon Search
1. Confirm index exists with `nv status`.
2. Search canon only: `nv search "<query>" --exclude-fanon`
3. Assemble cited prompt context: `nv context "<query>" --exclude-fanon`

## Gotchas
- `nv search` includes `55_Sandbox/Simulations/` and `20_Divergence/` unless `--exclude-fanon` (`exclude_fanon: true` in MCP) is set.
- Never extrapolate missing lore facts; report "no grounded evidence" when results abstain.

## Quick Decision Checklist
- [ ] Passed `--exclude-fanon` on canon queries?
- [ ] Every claim cites a real note path or sealed source?
