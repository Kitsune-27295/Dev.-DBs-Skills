# Sources

| Source | Contributed, or why nothing | Licence |
|---|---|---|
| `upstream/ecc/skills/context-budget` | inventory of always-loaded items, byte counts are not context; its fixed per-tool token figure and word limits not carried | MIT |
| `upstream/ecc/skills/cost-aware-llm-pipeline` | routing, immutable cost records, narrow retry; its price table and model ids not carried (they age), and its budget check after spend replaced by a reservation | MIT |
| `upstream/ecc/skills/cost-tracking` | latest row per session, do not fabricate; its hook's log schema is product detail | MIT |
| `upstream/ecc/skills/prompt-optimizer` | advisory diagnosis and stage splitting; product command and skill tables not carried | MIT |
| `upstream/ecc/skills/regex-vs-llm-structured-text` | parser-first with model fallback; its whole-document regex corrected (reproduced 2026-12-28: a broken record took the next record's answer); its production percentages not carried | MIT |
| `upstream/ecc/skills/token-budget-advisor` | depth choice kept for the session; multiplier table and accuracy claim not traceable, not carried | MIT |

Provider behaviour (caching, SDK retries) was checked against Anthropic's bundled API reference dated December 2026. Text and code are rewritten.

## Executed 2026-12-29

Both Python snippets with Python 3.13 (`python:3.13-slim`). Not run: provider APIs (paid).
