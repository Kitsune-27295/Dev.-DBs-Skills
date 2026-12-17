# Design Tokens, Scales & Accessibility Math

Read when computing brand tonal scales (50–900), verifying W3C WCAG 2.1 contrast ratios, setting up modular typography and fluid `clamp()` formulas, or defining the 8pt grid and breakpoints.

## Contents
- Color palette & tonal scale rules
- W3C WCAG 2.1 contrast & touch targets
- Modular 1.25x typography & fluid clamp()
- 8pt spacing grid & responsive breakpoints

## Color palette & tonal scale rules

From a validated brand `#RRGGBB` primary color:
- **Tonal ramp (`50`–`900`):** derive lighter background tints (`50`–`400`, stepped lightness/reduced saturation) and darker interactive/text shades (`600`–`900`, stepped lightness/preserved saturation) around `500`.
- **Secondary & neutral scales:** compute a complementary or analogous accent ramp plus an 11-step neutral gray scale (`0`/`50`–`950`) slightly warm- or cool-tinted toward the brand hue.
- **Semantic roles:** map explicit `success`, `warning`, `error`, and `info` palettes (surface tint + border + foreground ink), keeping semantic roles separate from brand hues so error/success affordances never collide with primary CTAs.
- **Style presets (`modern` | `classic` | `playful`):** switch base font pairings (`Inter`/`Fira Code`, `Georgia`/`Courier New`, `Poppins`/`Source Code Pro`), default corner radii (`8px`, `4px`, `16px`), and elevation layers without changing semantic token names.

## W3C WCAG 2.1 contrast & touch targets

- Compute relative luminance `L = 0.2126*R + 0.7152*G + 0.0722*B` where linearized channel `C = c/12.92` if `c <= 0.04045` else `((c + 0.055)/1.055)^2.4` (`c = srgb_byte / 255.0`).
- Contrast ratio `CR = (max(L1, L2) + 0.05) / (min(L1, L2) + 0.05)`:
  - **AA Normal Text (< 18pt / < 14pt bold):** `>= 4.5:1`
  - **AA Large Text (>= 18pt or >= 14pt bold) & Focus/UI Graphics:** `>= 3.0:1`
  - **AAA Normal / Large:** `>= 7.0:1` / `>= 4.5:1`
- Minimum interactive hit target: `>= 44x44px` on touch/pointer controls.

## Modular 1.25x typography & fluid clamp()

- Major Third modular ratio (`1.25x` around `16px` base): `xs` `10px`, `sm` `13px`, `base` `16px`, `lg` `20px`, `xl` `25px`, `2xl` `31px`, `3xl` `39px`, `4xl` `49px`, `5xl` `61px`.
- Fluid responsive scale using `clamp(min, preferred, max)`:
  - `--fluid-h1: clamp(2rem, 1rem + 3.6vw, 4rem);`
  - `--fluid-h2: clamp(1.75rem, 1rem + 2.3vw, 3rem);`
  - `--fluid-h3: clamp(1.5rem, 1rem + 1.4vw, 2.25rem);`
  - `--fluid-body: clamp(1rem, 0.95rem + 0.2vw, 1.125rem);`

## 8pt spacing grid & responsive breakpoints

- **8pt scale:** `0` (0px), `1` (4px half-step), `2` (8px), `3` (12px), `4` (16px), `6` (24px), `8` (32px), `12` (48px), `16` (64px).
- **Breakpoints:** `xs` 0px (compact phone), `sm` 480px (large phone), `md` 640px (tablet portrait), `lg` 768px (tablet landscape / small laptop), `xl` 1024px (desktop), `2xl` 1280px+ (wide screen).
- **Responsive spacing overrides:** step section gaps cleanly (e.g., `--space-lg`: `16px` mobile -> `24px` tablet -> `32px` desktop; `--space-section`: `48px` -> `80px` -> `120px`).
