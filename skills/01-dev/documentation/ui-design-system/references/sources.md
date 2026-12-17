# Sources

Read when verifying W3C WCAG contrast formulas and upstream attribution for `ui-design-system`.

| Topic | Source | Retrieved Status |
|---|---|---|
| W3C WCAG 2.1 Relative Luminance & Contrast Ratio (`4.5:1` / `3.0:1` / `7.0:1`) and Target Size | https://www.w3.org/TR/WCAG21/#dfn-relative-luminance ; https://www.w3.org/TR/WCAG21/#contrast-minimum | Standard W3C formula implemented in `scripts/design_tokens.py` |
| Design-token workflow, preset styles, 8pt scale, 1.25x scale & Tokens Studio handoff structure | `alirezarezvani/claude-skills` (`ui-design-system`, GitHub API confirmed `license: MIT` on 2026-12-17) | Ideas restated clean-room in own words; token generator script written independently in Python stdlib |

## Claims Not Adopted Without Environment Verification
- Downstream framework config details (Tailwind v3 JS `module.exports` vs Tailwind v4 CSS `@theme`) depend on the target repository's installed version; verify `package.json` before wiring tokens.
