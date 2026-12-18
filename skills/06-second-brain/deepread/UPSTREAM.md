# Upstream

- Source: https://github.com/alirezarezvani/claude-skills, folder `research/deepread`, commit `40b19f3` (2026-12-03).
- Licence: MIT, text kept in `LICENSE.txt` (the repository's root licence). Copyright (c) 2025 Alireza Rezvani. Files here match upstream except as listed under "Modified files".
- Modified files: `SKILL.md` (2 places). The "Do not use this skill for ..." paragraph and the "Cross-References" section named three skills this pack does not ship (`meta-research`, `product-team/research-summarizer`, `notebooklm`). They now name `web-research-agent` (source discovery), `source-ingest` (turn a local file into Markdown first) and `technical-writing` (conventional brief). No other text differs from upstream. `references/` is unchanged.
- Omitted: nothing from this folder.
- Why this file exists: the pack's lint (`check_skill_lint.py`) skips the style checks on a folder that has an `UPSTREAM.md`, so the upstream text stays unmodified.
