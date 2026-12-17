# Upstream

- Source: https://github.com/anthropics/skills, folder `skills/canvas-design`, commit `c82f95bc` (2026-12-04; still the head of the upstream repository when read on 2026-12-11).
- Licence: Apache License 2.0, text kept in `LICENSE.txt` (copyright line: "Copyright 2026 Anthropic, PBC."). `SKILL.md` and `LICENSE.txt` are byte-identical to upstream (git blob ids `9f63fee8` and `4f881c52` match).
- Copyright holder: Anthropic, PBC, per the upstream repository.
- Modified files: none.
- Omitted: `canvas-fonts/` (about 54 font files, about 5 MB, each with its own SIL OFL text). The fonts are binaries under a different licence from the skill, so they are not redistributed here. `SKILL.md` tells the agent to pick fonts from `./canvas-fonts` and also to "download and use whatever fonts are needed": without the folder, use fonts installed on the host or download open-licence fonts (OFL) and keep their licence text with the output. To restore the original set, copy the folder from the upstream commit above after reading each font's OFL file.
- Trademarks: Apache-2.0 section 6 grants no right to the Anthropic or Claude names beyond describing the origin.
- Why this file exists: the pack's lint (`check_skill_lint.py`) skips the style checks on a folder that has an `UPSTREAM.md`, so the upstream text stays unmodified.
