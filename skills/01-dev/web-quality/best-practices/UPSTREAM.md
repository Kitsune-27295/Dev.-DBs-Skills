# Upstream

- Source: https://github.com/addyosmani/web-quality-skills, folder `skills/best-practices`, commit `afa8da94` (2026-08-24).
- Licence: MIT, text kept in `LICENSE.txt`. Copyright (c) 2026 Addy Osmani. Files here match upstream except as listed under "Modified files".
- Modified files: `SKILL.md` (1 link). Only cross-skill links changed: a Markdown link to a sibling skill's folder became its label followed by the skill name and file in backticks, because the pack's `check_skills.py` rejects links that leave the skill folder. The `description` line was also rewritten: upstream lists "security audit" as a trigger, which made a search for a security audit return this web-page skill before `interrogate`; the new text names the browser-side scope and adds a "Not for" clause. The body is otherwise unchanged.
- Omitted: nothing from this folder.
- Set: the six skills (accessibility, performance, seo, core-web-vitals, best-practices, web-quality-audit) link to each other with relative paths, so they ship together under `skills/01-dev/web-quality/`.
- Why this file exists: the pack's lint (`check_skill_lint.py`) skips the style checks on a folder that has an `UPSTREAM.md`, so the upstream text stays unmodified.

## Pack output eval

None run: only `accessibility` and `core-web-vitals` of this set were evaluated (2026-12-18; see their `UPSTREAM.md`).
