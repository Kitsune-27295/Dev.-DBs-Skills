# Trigger evals for `character-psychology-profiler`

## Should trigger
1. "Build a deep psychological profile, defense-mechanism map, and evidence ledger for Character X."
2. "Validate a character profile markdown file with scripts/check_profile.py."

## Should NOT trigger (near-miss)
1. "Synthesize an anime visual prompt pair for Character X." -> `anime-image-prompt-synthesis`
2. "Query simple canon facts about Character X." -> `canon-query`
