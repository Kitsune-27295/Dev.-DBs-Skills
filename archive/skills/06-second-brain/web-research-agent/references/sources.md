# Sources for `web-research-agent`

## Contents
- What came from where
- Not adopted, and why
- Licences and reuse
- Reading limits

## What came from where

| Source | Read | Contributed to |
|---|---|---|
| `Second_Brain-Template-Framework/.agents/skills/web-research-agent/SKILL.md` and `narrative-vault-ecosystem/.../web-research-agent/SKILL.md` (the maintainer's own repositories) | earlier unified synthesis | vault capture flow (`sb clip`, `nv clip`, promote, compile, sealed sources), `SKILL.md` section 7 |
| `web-research-agent.skill` package, version 2.0 (zip supplied by the maintainer on 2026-12-22: `SKILL.md`, seven references, `scripts/check_report.py`, `scripts/reach.py`) | all ten files read in full; no script executed | ideas only, restated: the one-rule framing, the six `content_scope` labels, stop-instead-of-work-around table, "a summary is not the article" warnings, platform limit notes, report and ledger shape, the idea of an offline consistency check. `scripts/check_research_ledger.py` is a new implementation written for this pack, not a copy of `check_report.py` |
| affaan-m/ECC v2.2.3 `skills/deep-research` (MIT, Copyright (c) 2026 Affaan Mustafa; mirror `upstream/ecc/`, commit `c05b2d6`) | read in full | sub-questions, untrusted-source rules (never let a source redirect scope or send data out, flag agent-directed text), source tiers, report sections and quality rules; restated in own words |
| affaan-m/ECC v2.2.3 `skills/research-ops` (MIT, same) | read in full | start from what the user gave, classify the ask into lanes, four evidence kinds, recommend a monitor for recurring questions; restated in own words |
| affaan-m/ECC v2.2.3 `skills/scientific-thinking-literature-review` (MIT, same) | read in full | rigor levels, protocol before search, search log, dedupe order, screening passes, extraction table, confidence grades, citation verification (`systematic-review-protocol.md`); restated in own words |

Validated with this pack's checkers (`check_skills.py`, `check_frontmatter_strict.py`, `check_skill_lint.py --strict`) and the script's own `--selftest`.

## Not adopted, and why

- **`scripts/reach.py` and `references/agent-reach.md` of the package.** Not shipped. Security review (2026-12-22, read in full, never executed): by default it hands every call to an external `agent-reach` CLI found on `PATH` (unpinned, 1900-second timeout, inherits the whole environment), whose documented setup copies a site's login from the user's Chrome into a dedicated browser; it sends user URLs and queries to unauthenticated third-party services (Jina Reader, a hosted Exa endpoint) without a consent step; its URL guard checks literals only, with no DNS-resolution check, so a public hostname that resolves to a private address would pass (the direct fetches it makes go to fixed hosts, which limits but does not remove this); it calls `gh api` with the user's ambient GitHub credentials; and `REACH_MODE` disables its own web-mode refusal. The pack's capture path is the DNS-pinned `cap-ingest` gateway (`sb clip`, `nv clip`) plus the host's own search and fetch.
- **Mode detection (Claude.ai vs Claude Code, sandbox markers).** Host-specific heuristics tied to the script; the route order in `SKILL.md` section 2 works in every host without them.
- **Per-platform action table for 14 named platforms and the hosted paid connector.** Vendor-specific and time-sensitive; only the generic limits are kept (`research-method.md` section 5).
- **ECC `deep-research` tool calls (`firecrawl_*`, `*_exa`) and "aim for 15 to 30 sources".** Tool names belong to the host; the pack keeps `maxSources` 5 by default.
- **ECC `research-ops` hand-offs to ECC skills (`exa-search`, `market-research`, `lead-intelligence`).** Those skills are not in this pack.
- **ECC literature-review database list with vendor names and PICO-only framing.** Generalized to index types; PICO kept as one option.

## Licences and reuse

- ECC: MIT License, Copyright (c) 2026 Affaan Mustafa (`upstream/ecc/LICENSE`). Ideas restated in this pack's own words; no paragraph, table or code block copied.
- `web-research-agent.skill` package: **licence of the package itself not stated (INCÓGNITA)**. Its own `references/sources.md` says `reach.py` adapts Agent-Reach 1.6.2 (MIT, Copyright (c) 2025 Agent Eyes, https://github.com/Panniantong/Agent-Reach); the origin of the remaining text is the maintainer's earlier `web-research-agent` 1.0.0 (not verified here). Treated as unclear: ideas only, no text or code copied.

## Reading limits

- The Agent-Reach repository and its 1.6.2 release were not read; claims about them come from the package's own notes and are unverified.
- No network route of the package was exercised (scripts not executed by policy).
- Trigger evals for the new description were written but not run on the simulated router in this change.
