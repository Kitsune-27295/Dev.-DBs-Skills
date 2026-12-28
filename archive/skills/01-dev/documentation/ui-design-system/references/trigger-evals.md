# Trigger Evals: `ui-design-system`

> **Scored run, 2026-12-17 (3 runs, 83-skill shuffled catalog, fresh-context `flash` router + deterministic `search_skills`):** should-trigger 2/2 (`ui-1` 3/3, `ui-2` 3/3), near-miss (`ui-nm` -> `frontend-design`) 3/3 avoided false activation.
> **Paired output eval, 2026-12-17 (fresh-context `flash` baseline vs with-skill):** exposed a non-monotonic lightness bug in `scripts/design_tokens.py` (`primary-600` `#006bd6` lighter than `#0066cc`); fixed `_color_scale` to interpolate strictly from the base luminance and added monotonic assertions across `#0066CC`, `#FACC15`, and `#1E3A8A` in `--selftest`. With-skill output added deterministic JSON/CSS/SCSS generation, secondary/neutral/semantic ramps, and exact WCAG contrast verification (`5.57:1` vs darker `700`).

## Should Trigger
1. "Generate CSS custom properties, JSON design tokens, and a 50-900 color scale from our brand hex #0066CC."
2. "Calculate a fluid clamp() type scale and 8pt spacing tokens for our React + Tailwind design system."
3. "Check whether #6B7280 text on #F3F4F6 passes WCAG AA contrast and fix failing shades."
4. "Specify Button and Input size/state variants and prepare developer handoff tokens for Figma Tokens Studio."

## Should NOT Trigger (Near Misses)
1. "Design a distinctive editorial landing page for our boutique coffee brand with expressive typography and copy." -> `frontend-design`
2. "Apply one of the 10 preset color/font themes to our HTML slide deck." -> `theme-factory`
3. "Eliminate Next.js Server Component waterfalls and trim our React bundle size." -> `react-nextjs-performance`
