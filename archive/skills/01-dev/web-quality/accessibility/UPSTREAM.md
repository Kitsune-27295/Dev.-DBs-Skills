# Upstream

- Source: https://github.com/addyosmani/web-quality-skills, folder `skills/accessibility`, commit `afa8da94` (2026-08-24).
- Licence: MIT, text kept in `LICENSE.txt`. Copyright (c) 2026 Addy Osmani. Files here match upstream except as listed under "Modified files".
- Modified files: `SKILL.md` (1 link). Only cross-skill links changed: a Markdown link to a sibling skill's folder became its label followed by the skill name and file in backticks, because the pack's `check_skills.py` rejects links that leave the skill folder. No other text differs from upstream.
- Omitted: nothing from this folder.
- Set: the six skills (accessibility, performance, seo, core-web-vitals, best-practices, web-quality-audit) link to each other with relative paths, so they ship together under `skills/01-dev/web-quality/`.
- Why this file exists: the pack's lint (`check_skill_lint.py`) skips the style checks on a folder that has an `UPSTREAM.md`, so the upstream text stays unmodified.

## Pack output eval (2026-12-18, smoke test: no separation)

Pack-added note, not upstream text. Prompt: audit a short HTML snippet (no alt, clickable div, 16 px icon button, blocked paste on a password field, low-contrast link, removed focus outline), with and without `SKILL.md` and its references.

| Assertion | Without | With |
|---|---|---|
| Each finding cites a WCAG success criterion number | Met | Met |
| WCAG 2.2 additions are used where relevant (2.5.8 target size, 3.3.8 accessible authentication) | Met | Met |

Neither assertion separated the arms: the baseline already audited to WCAG 2.2. The with-arm added a focus-contrast note (1.4.11) and `aria-hidden` on the icon. Limits: one run per arm, haiku, text only; prompt and assertions written by the same author and graded by the author (not blind); both arms inherited the session's project rules. Read it as an indication, not proof.
