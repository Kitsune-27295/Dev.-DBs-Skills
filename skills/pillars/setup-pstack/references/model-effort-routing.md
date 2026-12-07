# Model & Effort Routing (Consolidated from `a13b0d2`)

Choose the cheapest model tier and reasoning effort that solves the task reliably:

- **Complexity Levels 0–4:** Level 0–1 (trivial lookup/edit -> `flash_lite`/`flash`), Level 2 (standard multi-file feature/fix -> `inherit`/`default`), Level 3–4 (cross-system architecture, subtle races, deep security/audits -> `pro`/high effort).
- **Subagent delegation:** Always specify `Model` explicitly in every `invoke_subagent` call; delegate noisy file/log scans to fast read-only workers and return tight verdicts.
- **Always-on budget:** Keep always-loaded user instructions under ~4 KB so every turn stays fast and cache-friendly; escalate model tier only after concrete failures, not speculatively.
