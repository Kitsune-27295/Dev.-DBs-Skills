---
name: why
description: "Investigate design rationale, regressions, postmortems, or primary-source technical questions (commit/PR archaeology, primary-source Markdown notes, and reproduce-and-bisect root-cause debugging): cite commits, PR discussions, official docs/specs, or bisect diffs. Not for runtime execution walkthroughs (`how`). Use when asked why X works this way, investigating regressions, or researching primary sources."
---

# Why & Primary-Source Research (`pstack` + Matt Pocock Research / Debugging)

Answer from the record, not guesses: read the commits, PR discussions, and primary sources (official docs, specs, first-party APIs) that introduced the target and each later change. Cite every claim's source, mark inferences explicitly, and say what the record does not answer.

- **Regressions / bugs:** Reproduce with a minimal script first, narrow the diff with `git bisect` or log history, and trace to root cause before proposing fixes (`tdd` / `correct`).
- **Background research:** Spin up a fresh-context background subagent against primary sources and save cited findings to a repo Markdown note matching local conventions. Read [references/deep-web-research-and-arc42.md](references/deep-web-research-and-arc42.md) for multi-wave web research citation ledgers, arc42/OpenAPI contracts, and Zabbix host triage.
