# Upstream

- Source: https://github.com/alirezarezvani/claude-skills, folder `research/deepread`, commit `40b19f3` (2026-12-03).
- Licence: MIT, text kept in `LICENSE.txt` (the repository's root licence). Copyright (c) 2025 Alireza Rezvani. Files here match upstream except as listed under "Modified files".
- Modified files: `SKILL.md` (2 places). The "Do not use this skill for ..." paragraph and the "Cross-References" section named three skills this pack does not ship (`meta-research`, `product-team/research-summarizer`, `notebooklm`). They now name `web-research-agent` (source discovery), `source-ingest` (turn a local file into Markdown first) and `technical-writing` (conventional brief). No other text differs from upstream. `references/` is unchanged.
- Omitted: nothing from this folder.
- Why this file exists: the pack's lint (`check_skill_lint.py`) skips the style checks on a folder that has an `UPSTREAM.md`, so the upstream text stays unmodified.

## Pack output eval (2026-12-18, smoke test)

Pack-added note, not upstream text. Prompt: a five-paragraph argumentative article (one statistic, one anecdote, a happiness-to-productivity leap, Slack volume as proof of collaboration) read in default `deep` mode, with and without `SKILL.md`.

| Assertion | Without | With |
|---|---|---|
| Claims, evidence and inference are kept apart with the four confidence labels (author's position, source fact, reasoned inference, unverified) | No: a critique in prose | Yes: a ledger with a confidence column using the four labels |
| Each claim has a location and absent evidence is written as missing | No locations; missing evidence implied | Paragraph markers on each claim and "None supplied" where evidence is absent |

Both assertions separated the arms. The without-arm found the same reasoning flaws (no control group, one anecdote, a proxy metric), so the skill's gain is structure and recall questions, not flaw detection. Limits: one run per arm, haiku, text only; prompt and assertions written by the same author and graded by the author (not blind); both arms inherited the session's project rules. Read it as an indication, not proof.
