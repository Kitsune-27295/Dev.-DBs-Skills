# Upstream

- Source: https://github.com/addyosmani/web-quality-skills, folder `skills/core-web-vitals`, commit `afa8da94` (2026-08-24).
- Licence: MIT, text kept in `LICENSE.txt`. Copyright (c) 2026 Addy Osmani. Files here match upstream except as listed under "Modified files".
- Modified files: `SKILL.md` (3 links). Only cross-skill links changed: a Markdown link to a sibling skill's folder became its label followed by the skill name and file in backticks, because the pack's `check_skills.py` rejects links that leave the skill folder. No other text differs from upstream.
- Omitted: nothing from this folder.
- Set: the six skills (accessibility, performance, seo, core-web-vitals, best-practices, web-quality-audit) link to each other with relative paths, so they ship together under `skills/01-dev/web-quality/`.
- Why this file exists: the pack's lint (`check_skill_lint.py`) skips the style checks on a folder that has an `UPSTREAM.md`, so the upstream text stays unmodified.

## Pack output eval (2026-12-18, smoke test: weak separation)

Pack-added note, not upstream text. Prompt: a mobile page with LCP 4.8 s, CLS 0.25 and INP 450 ms (lazy-loaded hero, unsized images, a late cookie banner, a 300 ms click handler); name what fails and give prioritized fixes with verification, with and without `SKILL.md`.

| Assertion | Without | With |
|---|---|---|
| Good and poor thresholds are stated at p75, with lab versus field kept apart | Good thresholds only; no p75; lab versus field mentioned | A table with good and poor bands at p75 and a warning not to compare one lab value with a field p75 |
| The hero is fixed with no `loading="lazy"`, `fetchpriority="high"` and a conditional preload | Met | Met, with the preload only if a trace shows late discovery |

One assertion separated the arms, weakly. Limits: one run per arm, haiku, text only; prompt and assertions written by the same author and graded by the author (not blind); both arms inherited the session's project rules. Read it as an indication, not proof.
