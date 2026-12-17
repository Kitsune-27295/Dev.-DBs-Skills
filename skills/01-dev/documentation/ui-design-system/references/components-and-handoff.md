# Component Contracts & Developer Handoff

Read when defining UI component hierarchies, props/variant contracts, CSS/Tailwind/React integration, or synchronizing design tokens with Figma Tokens Studio.

## Contents
- Component hierarchy & state coverage
- Token-to-component mapping
- Framework handoff snippets
- Handoff sign-off checklist

## Component hierarchy & state coverage

Structure components cleanly in four tiers so lower layers hold zero layout assumptions:
- **Primitives:** `Button`, `Input`, `Badge`, `Icon`, `Text`
- **Composites:** `FormField`, `SearchBar`, `Card`, `ListItem`
- **Shells & Organisms:** `Header`, `NavSidebar`, `DataTable`, `Modal`
- **Layout Templates:** `DashboardShell`, `AuthShell`

Standardize sizes and semantic intents across primitives:
- **Sizes:** `sm` (height `32px`, paddingX `12px`, `14px` text), `md` (height `40px`, paddingX `16px`, `16px` text), `lg` (height `48px`, paddingX `20px`, `18px` text), plus `min-height: 44px` or invisible hit-slop expansion where touch accessibility requires.
- **Required states:** `default`, `hover`, `active`, `focus-visible`, `disabled`, `loading`, `error` (where input applies).

## Token-to-component mapping

| Component | Token groups required |
|---|---|
| `Button` | `colors` (surface, ink, border per intent), `sizing`, `spacing`, `radii`, `shadows`, `animation` |
| `Input` | `colors` (surface, border, placeholder, error ring), `sizing`, `spacing`, `radii`, `typography` |
| `Card` | `colors` (surface, border), `radii`, `shadows`, `spacing` |
| `Modal` | `colors` (backdrop, surface), `shadows`, `spacing`, `zIndex`, `animation` |

## Framework handoff snippets

- **CSS Custom Properties:** import `design-tokens.css` once at app entry and consume `var(--color-primary-600)`, `var(--space-4)`, `var(--radius-default)`.
- **Tailwind CSS:** map `tokens.colors`, `tokens.spacing`, `tokens.typography.fontFamily`, `tokens.borderRadius` from generated `design-tokens.json` into Tailwind `theme.extend` (or emit `@theme` CSS custom properties in Tailwind v4).
- **Figma / Tokens Studio:** import `design-tokens.json` directly into Tokens Studio so designers and code share identical token names without manual translation.

## Handoff sign-off checklist

- [ ] `design-tokens.{css,scss,json}` generated from `scripts/design_tokens.py` and checked into version control.
- [ ] Tailwind / CSS / JS theme bindings consume semantic tokens with zero inline hex/px overrides.
- [ ] Keyboard focus order, `:focus-visible` outlines, and WCAG AA contrast ratios verified across light/dark surfaces.
