# Responsive, dark mode and data visualisation

Read when a layout must hold from 320 to 1920 px, when a page ships a second colour scheme, or when it shows charts, figures or a dashboard. Numbers are **taste defaults** unless marked as a standard (WCAG contrast ratios and touch-target minimums are standards; conformance claims go to `frontend-design-craft`).

## 1. Responsive

Every page renders without fault from 320 to 1920 CSS px, with no desktop-only interaction. Mechanical halves (horizontal scroll, wrapping controls, bare `1fr` tracks, display heads) are floor items 6, 7 and 23; the eye checks what a script cannot: every desktop sidebar or filter column collapses into a menu or disclosure, section heads stack to one column, and per-theme overrides carry their own mobile rule.

- **Two breakpoints for the whole page, in `rem`** so they follow the user's font size: under 60rem (about 960 px) the layout breakpoint (gutters 24 px, section gaps step down to about 80/96/120); under 40rem (about 640 px) the type breakpoint (gutters 16, section gaps about 56/72/96, column gaps 16). Write component rules against the same two widths in one direction. Add a third only where the content itself breaks; breakpoints follow content, never device names, and never `px`.
- **Under 60rem:** multi-column grids go to one column, tilts and clip effects drop, sticky panes unstick, every hero posture collapses to content height (a poster hero may stay full-bleed). **Under 40rem:** display sizes step down, margin captions move inline, annotations consolidate.
- **Fluid versus discrete:** `clamp()` for sizes that change continuously, media queries for layouts that change discretely. Detect capability, not width: hover-capable and fine/coarse pointer queries (`@media (hover: hover)`, `(pointer: coarse)`); a laptop with a touchscreen and a tablet with a keyboard both exist. Never hover-only functionality.
- **Clickable text never wraps** (buttons, primary nav, CTAs at every width; footer links, tabs and breadcrumbs too unless a real phrase cannot shorten). Fix in order: shorten the label ("Get started free" to "Start free"); `white-space: nowrap` and let the row reflow; collapse the row (links that no longer fit go behind a menu, two or three short ones stay).
- **Units and safe areas:** `dvh` or `svh` for heights that meet mobile browser chrome, never `vh` on a hero; `width: 100%`, never `100vw`; with `viewport-fit=cover`, fold the safe-area inset into the gutter token (`max(16px, env(safe-area-inset-left))`) and pad sticky and fixed bars by the inset.
- **Tables** on a phone keep the column that names the row and the one that acts on it in view: restack each row as a labelled block, or pin the first column. Ten columns on a phone is a redesign, not a squeeze. **Images:** `srcset` with width descriptors, `<picture>` for a different crop, intrinsic size attributes, lazy below the fold and never on the LCP element. **Languages:** logical properties (`margin-inline-start`, `padding-block`, `inset-inline`), room for 30-40% longer strings, no hard-coded date or number formats; a centring trick that uses a physical `translateX` does not mirror, so leave `left: 50%` centring alone.
- **Content parity:** about 40 words or more shown at desktop and hidden at phone width is a defect unless it is navigation.

### Adapt: rethink for the new context, do not scale pixels

Name the source assumptions (large screen, mouse, fast connection) and the target context (device, input method, orientation, connection, usage posture, user expectations), then decide what will not fit, not work or not belong.

| Target | Strategy |
|---|---|
| Mobile | one column, vertical stacking, full-width components, bottom or compact navigation, touch targets 44 px, thumb-reachable primary controls, bottom sheets instead of dropdowns, progressive disclosure (secondary content in tabs or accordions), shorter copy, 16 px text |
| Tablet | two columns (not one or three), side panels, master-detail, orientation-adaptive, touch and pointer both supported, denser than phone |
| Desktop | multi-column use of width with a max-width cap (do not stretch to 4K), persistent side navigation, several panels at once, hover reveals, keyboard shortcuts, context menus, drag and drop, multi-select, richer tables and charts |
| Print | page breaks at logical points, navigation and interactive elements removed, black and white or limited colour, margins for binding, expanded content (full URLs, hidden sections), page numbers and print date |
| Email | 600 px max, one column, inline CSS, table layouts, large obvious buttons, no hover, deep links for complex actions (details: `transactional-email-engineering`) |

Layout techniques: grid and flex reflow, container queries when the same component appears in different contexts, `clamp()`, display swaps used sparingly (hidden content still downloads), responsive images, three stages of navigation (drawer on mobile, compact horizontal on tablet, full labelled on desktop). Do not hide core functionality on mobile (if it matters, make it work); keep one information architecture across contexts; remember landscape, and touch on desktop. Verification: real devices (one real iPhone, one real Android, a tablet if relevant), both orientations, several engines, throttled network; emulation proves layout, not touch, CPU or browser chrome. **Custom controls** (sliders, drag surfaces, scrollable strips) need their gestures exercised: tap, complete a drag, swipe along the page scroll axis across them (the page scrolls, the control does not activate), and a drag that starts on the control moves it, not the page; say what produced the evidence (emulated viewport, synthesised touch, which engine, a device) and what stayed untested.

## 2. Dark mode: parity, never inversion

Only when the owner asks for both modes or the project already has a mode system; never emit dual-mode unprompted. A dark-only theme is not a dual-mode page. Dark is a second, equally designed rendering of one token system: every token re-derived by recipe, every contrast target held identically, the anchor hue never moving. If a token fails after re-derivation, fix the derivation, never the requirement.

| Token | Dark derivation (taste defaults, in OKLCH) |
|---|---|
| paper | lightness about 12-18%, chroma 0.008-0.015 toward the anchor; never `#000` |
| paper levels 2 and 3 | lighter, about +3% lightness per elevation level (light mode steps darker) |
| ink | lightness 92-96%, anchor-tinted; never `#fff` |
| secondary ink and muted | re-space lightness steps between the new paper and ink, keep the tint |
| rule | lightness about 26-34%; must survive against paper-2, not just paper |
| accent | chroma down 0.02-0.04, lightness up 5-10% (saturated light accents glare on dark) |
| accent ink | re-verify 4.5:1 body or 3:1 large on the new accent fill |
| focus ring | follows the accent; 3:1 against both papers |
| hue | never moves between modes on any token |

Also reduce body weight by about 50 units (400 to 350) on dark, and add slightly more line height and tracking: light-on-dark reads optically heavier.

- **Emission:** the light block as is, then a mode attribute block with only the tokens that move and an OS-preference media block for the no-attribute case (attribute wins by construction); a toggle sets the attribute, persists it, and a tiny inline script reads it before first paint so the page never flashes the wrong mode; declare `color-scheme: light dark` so native controls and scrollbars follow.
- **Dark discipline:** shadows off (elevation is lightness steps or an inset 1 px hairline ring; a drop shadow on dark reads as glow); cards lighter than the canvas, never darker (a darker card reads as a hole); one heading colour; never CSS invert or brightness on raster images (choose photographs that hold on dark, or set a light one in a paper-2 well); multiply-style plates and textures need a dark pair; chart marks re-derive like accents.
- **Verification:** the full contrast pass on every pairing in both modes (a screenshot only sees the default mode, so check dark pairings numerically), the pure-black/white ban on the dark block too, and note `modes: light + dark` in the report. On native platforms dark appearance is first-class and uses semantic system colours ([native-platforms.md](native-platforms.md)).

### Colour as a system (adding or strengthening colour)

Colour is hierarchy, meaning and atmosphere, added without replacing a confirmed brand or semantic convention. Audit first (confirmed brand colours; current surface, text, action and semantic roles; places where grey hides hierarchy or state; contrast failures and colour-only signals; light, dark and chart needs; whether the ask is really a new identity). Name the strategy before editing (restrained, committed, full palette, drenched; emotional temperature, contrast range, dosage). Build **roles, not a bag of swatches:** canvas and elevated surfaces; primary and secondary text; action, focus and selection; borders and separators; success, warning, error and info; data categories when needed. Prefer OKLCH for a new web palette; let the strongest colour own a deliberate region, keep the primary action easy to find, derive secondary text on coloured surfaces from the surface hue (never washed grey), vary lightness and reduce chroma near white and black when deriving ramps, prefer explicit colours over stacked alpha when contrast would become context-dependent, and make data distinguishable by lightness, shape, label or pattern so colour is never the only code. Check contrast in every state (hover, disabled, overlay, text on images, both themes) and simulate common colour-vision deficiencies.

## 3. Data visualisation: charts that read as set, not generated

A tabular spine, hairline grids, one series that argues, and no decorative dashboards (no donut walls, gauge rows or confetti of KPIs).

**Form first**

| The data is | The form is |
|---|---|
| one value | a stat tile (large figure plus a worded qualifier), never a one-bar chart |
| two to five values compared | a stat row or horizontal bars |
| a series over time | a line, or a sparkline when it rides inside another component |
| more than about seven categories | a table; more colours is not an answer |
| parts of a whole | a stacked horizontal bar; never pie, donut or gauge |

Emphasis is the most underused form: one accent series, everything else neutral; if every series is loud, none is.

**Construction (taste defaults; inline SVG written for the data is enough)**
- Bars at most 24 px thick with 2-4 px gaps, baseline at zero always, rounded only at the data end (2 px at most). Lines 2 px; markers only at annotated points (6 px or more); a sparkline may fade-fill to transparent, the one sanctioned gradient. Gridlines 1 px solid in the rule colour, never dashed, three to five horizontal lines; the axis can be the grid's first line. **One y-axis:** never dual axes (the classic way to fake correlation); two units get two small charts. No mark shadows, no 3D, no gradients in marks. Sparklines inside components have no axes, no grid, no second colour.
- **Colour:** single series in the accent; multi-series as a lightness ramp on the accent hue (steps of about 12-15% lightness, chroma constant) assigned in fixed order and never cycled, context series in the muted colour; a second hue only under a declared full-palette posture. **Text never wears the data colour:** labels, values and axis text are ink or muted; a series is identified by a swatch beside its label. Tabular numerals on every numeric surface.
- **Honesty:** real numbers or a labelled text slot; a fabricated series is worse than an empty slot. Bars start at zero; a truncated axis that exaggerates a delta is the numeric version of an invented metric, so annotate a zoomed view ("axis starts at 94%") when the data genuinely lives in a narrow band. Sample data lives only in a built product sample or code surface, reads as a sample (totals sum, dates sequence), and is never a figure a visitor could take as a claim.
- **Dark:** marks re-derive like accents, gridlines come from the dark rule colour, a fade-fill drops to half opacity.
- **The dashboard bar:** fewer, truer figures: one hero figure (stat tile), one supporting chart, one table. A KPI wall with six gauges is the tell. A stat is a figure plus its label in tabular numerals; no icon tile, no gradient, no trend arrow nobody measured.
See [floor-and-gates.md](floor-and-gates.md) for items 6, 7, 17, 18, 23 and 24, and [layout-anatomy-and-macrostructures.md](layout-anatomy-and-macrostructures.md) for how the stat-led and workbench shapes carry data.
