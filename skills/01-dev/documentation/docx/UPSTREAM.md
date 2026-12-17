# Upstream

- Source: https://github.com/anthropics/skills, folder `skills/docx`, commit `c82f95bc` (2026-12-04).
- Licence: Apache License 2.0, text kept in `LICENSE.txt` (placeholder-copyright variant). Files here are byte-identical to upstream except as listed under "Omitted".
- Copyright holder: Anthropic, PBC, per the upstream repository (the appendix of this LICENSE.txt is: placeholder-copyright variant).
- Modified files: none.
- Omitted: `scripts/office/schemas/` (about 1 MB of ISO/IEC 29500, ECMA-376 and Microsoft `.xsd` files; their licence is not stated in the upstream repository, so they are not redistributed here). `scripts/office/validate.py` needs them: restore the folder from the upstream repository at the commit above (after reading its licence terms) before using the validator.
- Trademarks: Apache-2.0 section 6 grants no right to the Anthropic or Claude names beyond describing the origin.
- Why this file exists: the pack's lint (`check_skill_lint.py`) skips the style checks on a folder that has an `UPSTREAM.md`, so the upstream text stays unmodified.
