# Upstream

- Source: https://github.com/addyosmani/web-quality-skills, folder `skills/web-quality-audit`, commit `afa8da94` (2026-08-24).
- Licence: MIT, text kept in `LICENSE.txt`. Copyright (c) 2026 Addy Osmani. Files here match upstream except as listed under "Modified files".
- Modified files: `SKILL.md` (6 links). Only cross-skill links changed: a Markdown link to a sibling skill's folder became its label followed by the skill name and file in backticks, because the pack's `check_skills.py` rejects links that leave the skill folder. No other text differs from upstream.
- Omitted: nothing from this folder.
- Set: the six skills (accessibility, performance, seo, core-web-vitals, best-practices, web-quality-audit) link to each other with relative paths, so they ship together under `skills/01-dev/web-quality/`.
- Why this file exists: the pack's lint (`check_skill_lint.py`) skips the style checks on a folder that has an `UPSTREAM.md`, so the upstream text stays unmodified.

## Pack output eval

None run: only `accessibility` and `core-web-vitals` of this set were evaluated (2026-12-18; see their `UPSTREAM.md`).
