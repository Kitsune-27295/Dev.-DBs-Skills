---
name: ui-design-system
description: "Build systematic UI design systems: generate primary/secondary/neutral/semantic design tokens from a brand hex color, calculate 8pt spacing grids, modular 1.25x type and fluid clamp() scales, specify atomic component variants/states, audit WCAG AA/AAA color contrast and 44x44px touch targets, and export tokens to CSS custom properties, SCSS, Tailwind config, or JSON for Figma/Tokens Studio. Not for bespoke one-off aesthetic direction or editorial copywriting (use frontend-design) or quick preset doc themes (use theme-factory). Use when creating design tokens, scaling typography/spacing, verifying contrast accessibility, or preparing component developer handoff."
---

# UI Design System Engineering

One invariant: **derive every color step, spacing unit, font size, radius, elevation, and component state from a single verified token table whose text pairs pass WCAG AA contrast before export.**

## 1. Generate and audit the token system

1. **Choose brand base & style preset:** lock the brand hex (`#RRGGBB`) and style preset (`modern`, `classic`, or `playful`).
2. **Generate tokens deterministically** (Python stdlib only; no network):

```bash
python scripts/design_tokens.py --selftest
python scripts/design_tokens.py "#0066CC" --style modern --format css
python scripts/design_tokens.py --contrast "#1F2937" "#FFFFFF"
```

   Supported formats: `json` (Figma Tokens Studio / Tailwind), `css` (`:root` custom properties), `scss` (`$token` variables), `summary`.

3. **Verify accessible color contrast:** every body-text/surface token pair must reach **>= 4.5:1** (`AA`), large text (`>= 18pt` regular or `>= 14pt` bold) and UI focus borders **>= 3.0:1** (`AA`), and target `>= 7.0:1` where `AAA` is required.

Color ramp math, 8pt spacing grid, modular 1.25x typography & fluid `clamp()` formulas: read [references/tokens-scales-and-accessibility.md](references/tokens-scales-and-accessibility.md).

## 2. Specify responsive layout & component matrices

- **Fluid spacing & breakpoints:** keep semantic spacing (`--space-md`, `--space-lg`, `--space-section`) aligned to the 8pt grid across breakpoints (`xs: 0`, `sm: 480px`, `md: 640px`, `lg: 768px`, `xl: 1024px`, `2xl: 1280px`).
- **Component contracts:** organize components (primitives -> field/card composites -> shell/tables -> page templates), mapping zero hardcoded hex/px literals inside components—only semantic token references across `sm`/`md`/`lg` sizes and `default`/`hover`/`active`/`focus-visible`/`disabled`/`error` states.
- **Floor invariants:** interactive targets >= `44x44px`, visible `:focus-visible` indicator with >= 3:1 contrast against adjacent surface, semantic HTML landmarks/controls, and reduced-motion overrides for animations.

Component prop specs, framework wiring (React CSS vars, Tailwind, styled-components), and Figma/developer handoff checklist: read [references/components-and-handoff.md](references/components-and-handoff.md).

## Gotchas

- Dark/tinted brand hexes kept as `primary-500` on white text often fail WCAG 4.5:1; run `--contrast` and move filled button backgrounds to `600`/`700` when needed.
- Hardcoding pixel values for one breakpoint drifts from the 8pt grid; emit fluid `clamp(min, preferred, max)` custom properties once at the token layer.
- Separating bespoke aesthetic craft from token tooling matters: use `frontend-design` when deciding creative layout, copy, or visual character, and keep `ui-design-system` focused on reusable scale/token invariants.

## Quick Decision Checklist

- [ ] Token files generated for the chosen brand hex and exported cleanly (`json`, `css`, or `scss`) with `scripts/design_tokens.py --selftest` passing.
- [ ] All foreground/background pairs pass WCAG AA (`>= 4.5:1` normal text, `>= 3.0:1` large text and focus outlines).
- [ ] Modular 1.25x type scale, fluid `clamp()` headings, and 8pt spacing scale defined without magic px values.
- [ ] Components cover all required sizes (`sm`/`md`/`lg`) and interactive states using semantic tokens only, with `>= 44x44px` touch targets.

## Deep references

- [references/tokens-scales-and-accessibility.md](references/tokens-scales-and-accessibility.md) — read when tuning color scale generation, WCAG contrast formulas, 1.25x typography, fluid `clamp()`, or responsive breakpoints.
- [references/components-and-handoff.md](references/components-and-handoff.md) — read when specifying component variant APIs, React/Tailwind/CSS integration, or Figma Tokens Studio handoff.
- [references/trigger-evals.md](references/trigger-evals.md) — read when testing or tuning this skill's description.
- [references/visual-verification-checklist.md](references/visual-verification-checklist.md) — read when inspecting rendered web pages in a browser (`375px`/`768px`/`1440px` viewports, horizontal overflow, broken media, focus contrast).
- [references/sources.md](references/sources.md) — read when checking W3C WCAG contrast formulas and upstream licence attribution.
