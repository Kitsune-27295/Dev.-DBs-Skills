---
name: weak-signal-synthesizer
description: "Identify emerging cross-domain trends and 3–6 month projections by connecting disparate signals across `00_Inbox/`, `03_Sources/`, and `02_Wiki/` notes with explicit confidence scores and source citations. Not for single-source summarization (use web-research-agent) or vault health checks (use verify-sb). Use when synthesizing weak signals, trend radars, or cross-domain opportunity memos in the Second Brain."
---

# Weak Signal Synthesizer (`Second_Brain-Template-Framework`)

One idea: **connect patterns appearing across 3+ independent sources (`00_Inbox/`, `03_Sources/`, `02_Wiki/`) before they become mainstream, and output evidence-backed 3–6 month projections.**

## 1. Synthesis Protocol

1. **Query Across Domains:** Run `sb_search` (MCP) or `sb search` across `00_Inbox/`, `03_Sources/`, and `02_Wiki/` to surface disparate notes (academic, GitHub, industry, regulatory).
2. **Cross-Connect:** Identify signals corroborated by 3+ independent sources; separate observed facts from inference and speculation.
3. **Output:** Write synthesis into `02_Wiki/` or `04_Memory/` with: signal description, cited `[[source-id]]` links, connection analysis, 3–6 month projection, confidence (`H/M/L`), and concrete next step. Run `sb audit` afterward (`Done when:` every claim cites a verified source and `sb audit` passes).

## Gotchas

- Never infer causation from two co-occurring weak signals or fabricate missing `[[source-id]]` citations.
- Keep speculative 3–6 month projections explicitly marked with confidence (`H/M/L`).

## Quick Decision Checklist

- [ ] Cross-signal hypothesis backed by concrete `[[source-id]]` links?
- [ ] `sb audit` clean after writing into `02_Wiki/` or `04_Memory/`?
