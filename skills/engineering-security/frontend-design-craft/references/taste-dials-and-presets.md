# Taste dials: variance, motion, density

Read when a Persuade or Experience page (landing, portfolio, editorial redesign) needs a quick, numeric way to set how bold, how animated and how packed it is, or when a brief uses vibe words ("minimal", "Awwwards", "premium", "serious B2B") and you must turn them into concrete layout, motion and spacing choices. Every number here is a **taste default** from a user-level skill that was folded into this pack; a pinned brief, a locked design file or an established system overrides it, on the record. The floor in [floor-and-gates.md](floor-and-gates.md) binds at every dial value. For Operate screens only the density dial is useful.

## 1. Read the room first (short form)

The authority order, the direction block and the one-time ask live in [modes-and-direction.md](modes-and-direction.md). This file only adds the dial step and a one-line summary to print before code:

`Reading this as: <page kind> for <audience>, <vibe> language, leaning toward <system or aesthetic family>; dials V/M/D = x/y/z.`

Signals that set the dials, in the order they usually appear: page kind (SaaS landing, consumer, agency, event, designer or developer portfolio, editorial); the user's vibe words; reference URLs, screenshots and named competitors; the audience (a procurement panel, a design-conscious buyer and a recruiter scanning a portfolio want different pages: the audience picks, not your taste); brand assets that already exist; and **quiet constraints** (accessibility-first audiences, public sector, regulated trade, trust-first commerce, children's products). A quiet constraint overrides aesthetic preference.

## 2. The three dials

| Dial | 1 | 10 | Baseline |
|---|---|---|---|
| `DESIGN_VARIANCE` | perfect symmetry | asymmetric, chaotic | 8 |
| `MOTION_INTENSITY` | static | cinematic, physics-driven | 6 |
| `VISUAL_DENSITY` | gallery, airy | cockpit, packed data | 4 |

The baseline (8 / 6 / 4) is for a generic marketing page with no other signal. State the chosen values with the reason; silently using the baseline is a miss. Overrides arrive in conversation ("calmer", "wilder"), never by asking the user to edit a file. Keep the three names exactly; do not invent aliases, so later rules can refer to them.

### 2.1 From vibe words to values

| Signal in the brief | Variance | Motion | Density |
|---|---|---|---|
| minimalist, clean, calm, editorial, Linear-like | 5-6 | 3-4 | 2-3 |
| premium consumer, Apple-like, luxury, brand-led | 7-8 | 5-7 | 3-4 |
| playful, wild, Dribbble, Awwwards, experimental, agency | 9-10 | 8-10 | 3-4 |
| landing, portfolio or marketing site with no other signal | 7-9 | 6-8 | 3-5 |
| trust-first, public sector, regulated, accessibility-critical | 3-4 | 2-3 | 4-5 |
| redesign, preserve the brand | read from the existing site | existing + 1 | existing |
| redesign, overhaul | existing + 2 | existing + 2 | existing |

### 2.2 Presets by use case (variance / motion / density)

| Use case | V | M | D |
|---|---|---|---|
| Landing, mainstream SaaS | 7 | 6 | 4 |
| Landing, agency or creative | 9 | 8 | 3 |
| Landing, premium consumer | 7 | 6 | 3 |
| Portfolio, designer or studio | 8 | 7 | 3 |
| Portfolio, developer | 6 | 5 | 4 |
| Editorial or blog | 6 | 4 | 3 |
| Public-sector service | 3 | 2 | 5 |

## 3. What each band means in the build

**Variance**
- 1-3 predictable: symmetric twelve-column grid, equal fractions, equal padding, centred alignment.
- 4-7 offset: small negative-margin overlaps, mixed aspect ratios (4:3 beside 16:9), left-aligned heads over centred data.
- 8-10 asymmetric: masonry, unequal fractions (`2fr 1fr 1fr`), large deliberate empty zones (a left offset around 20vw).
- **Mobile override:** from level 4 up, anything asymmetric above the tablet breakpoint collapses to one full-width column with ordinary gutters below it. Declare the fallback per section in the same component rather than trusting the framework to "handle it".

**Motion**
- 1-3: nothing moves by itself; only `:hover` and `:active`; reduced motion is effectively the default.
- 4-7: fluid CSS: a single arrival easing (an exponential ease-out such as `cubic-bezier(0.16, 1, 0.3, 1)`), cascaded `animation-delay` for load-ins, only `transform` and `opacity`.
- 8-10: choreography: scroll-triggered reveals, parallax, scroll-driven animation; recipes and the scroll-listener ban in [taste-motion-patterns.md](taste-motion-patterns.md).

**Density**
- 1-3 gallery: very large section gaps (roughly 128-192 px between sections), expensive-feeling space.
- 4-7 everyday app: ordinary web spacing (roughly 64-96 px).
- 8-10 cockpit: tight padding, no card boxes, 1 px lines separate data, tabular or monospaced numerals everywhere. Generic card containers are out above 7.

## 4. Rules the dials gate

| Rule | Gate | Where it lives |
|---|---|---|
| Avoid a centred hero (use a split, asymmetric or pinned structure) | variance above 4; a manifesto, launch note or message-is-the-design page may stay centred | [taste-layout-and-cta-rules.md](taste-layout-and-cta-rules.md) |
| No card containers for data; plain layout with rules | density above 7 | [taste-type-color-shape-locks.md](taste-type-color-shape-locks.md) |
| Magnetic hover, perpetual micro-loops | motion above 5 and a brief that reads premium, playful or agency; never on informational blocks | [taste-motion-patterns.md](taste-motion-patterns.md) |
| The page must actually move (entrance, scroll reveal, hover physics on CTAs) | motion above 4; if you cannot ship working motion, drop the dial to 3 and ship a clean static page | [taste-motion-patterns.md](taste-motion-patterns.md) |
| Reduced-motion branch | **every** animation (the pack floor item 4 is stricter than a "motion above 3" gate) | [floor-and-gates.md](floor-and-gates.md) |

## 5. Using the dials with a mode

Persuade: use as above. Experience: variance and motion in service of the work (the artifact leads); keep density low. Read: motion 1-3, density 3-5. Operate: ignore variance and motion presets; density follows the task, and the pack's app-screen notes win ([layout-anatomy-and-macrostructures.md](layout-anatomy-and-macrostructures.md) section 8). A dial value is a calibration, not a quality claim: a page at 9 / 9 / 2 that ignores the floor is still generated-looking.
