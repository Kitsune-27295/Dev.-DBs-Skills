# Per-material do-nots, accent budget and colourway dials

Read when you write the Do-nots section of a material, when a page in a named material drifts toward the generic version of it, or when an accent must be budgeted and a colourway chosen. The gates that bind every page live in [floor-and-gates.md](floor-and-gates.md); a do-not here is a failure specific to one material that no gate would catch. Anatomy of a material: [theme-material-contract.md](theme-material-contract.md). All figures are taste defaults from nine worked materials; a pinned brand overrides them.

## 1. How to write a do-not that works

A usable do-not names (a) the tempting default for this material, (b) a test someone can run (a grep, a count of hues, a measured size, a look at a crop), and (c) what to do instead. Three to five per material; never restate a gate. If the rule can only be answered "does it feel right?", rewrite it until it can be answered by looking at one thing.

## 2. The bank (nine materials)

| Material | Do-not | Test | Why this one fails |
|---|---|---|---|
| **Vellum** (parchment, blackletter heads, ultramarine pigment) | never the blackletter face below 30px, at paragraph length, or opening a head on a capital I | measure the size; read the first letter | it closes up when small and reads as J |
| | never clay, terracotta or oxblood as the pigment on parchment (oxblood is a ground only) | count the hue | slides into the cream, serif and clay page |
| | never a deckled edge, vignette, coffee ring, burn or a second texture | look for filters | the material is one fibre wash, not a costume |
| **Sport** (cool concrete, condensed caps, volt fill) | never volt as type or a hairline on paper; the volt is always a fill under ink and under 5% of a screen | grep for the accent as `color`; measure fill area | yellow-green type on pale paper fails contrast and shouts |
| | never slant the display, never loosen its tracking past zero or tighten it until two capitals touch | read the CSS | speed comes from upright condensed capitals |
| | never warm paper (ground hue stays near 250); photographs print in the ink | sample paper hue; look at crops | a warm ground reads as sportswear advertising |
| | never a medal, trophy, podium or jersey texture | look | the race is the road and the runners |
| **Arcade** (aubergine CRT, RGB-split capitals) | never magenta and cyan as the pair, never a starfield | count the hues; look for a background image | the screen is the texture |
| | never a soft shadow, phosphor glow or gradient on a button | grep `box-shadow` | the shadows are hard offsets, the light is the screen layer |
| | never two tinted photographs back to back | look at the sequence | an ember picture beside an ember picture is one orange wall |
| | never a drawn sprite, joystick or pixel character | look | the night is photographed |
| **Halftone** (butter stock, one spot colour, dot screen) | never a second ink; a blue link on the cream is a different printer | count the hues | the print has one spot |
| | never a gradient that is not dots; a fade is a screen from solid to nothing | grep `linear-gradient` | gradients are screens in this material |
| | spot type never smaller than a section head on the cream; small spot type takes the deep spot | measure; check contrast | spot prints weak when small |
| | never a synthesised bold on the heavy face, a soft shadow or a rounded well | grep `font-synthesis`, `box-shadow`, `radius` | the face has one weight |
| **Darkroom** (print-black, extra-condensed hairline caps, amber safelight) | never an amber wash, band, glow or amber head; the safelight lights a control or a number, never a section | measure amber area | a wash kills the dark |
| | never a sprocket hole, film strip, grease-pencil ring or drawn frame | look | the prints are the picture |
| | never the display face above weight 400 for a head, nor any figure in anything but the 200 | read the CSS | the hairline at scale is the look |
| | never sepia, duotone or a tint on a picture, and never flat screen black under the prints | look at crops | prints are neutral black-and-white, deeper than the ground |
| **Newsprint** (pale stock, slab heads, brick signal) | never a sans-serif body or label voice; the serif body does all the small work | grep font stacks | the register is a broadsheet |
| | never a cool or bright accent; brick is furniture, not a shout | check the hue | warm and dried, under 5% |
| | never boxed cards, shadows or rounded corners; rules carry the structure | grep `border-radius`, `box-shadow` | columns and rules, not panels |
| | never the slab head below its single bold weight or in italic; never a coloured or toned photograph, never one without its caption | read the CSS; look | one blunt weight; photographs are mono and captioned |
| **Terminal** (green phosphor, all mono) | never a proportional face, and never a box-drawing glyph from a fallback font | grep font stacks; look at rendered rules | fallback glyphs break the grid |
| | never a second hue: no amber, no cyan, no red for a removed line | count the hues | one hue in a lightness ramp |
| | never a rounded corner, pill, soft card or light section | grep radius; look | the material has no paper |
| | never more than one photograph, and only where glyphs cannot be made | count images | pictures are printed in the page's own glyphs |
| **Solstice** (cream, brown ink, gold hairlines, one vermilion) | never a second warm colour; a second orange makes a fruit stand | count the hues | one signal |
| | never a neutral grey-black ink | sample ink chroma | it kills the cream |
| | never clay or terracotta in place of vermilion; past hue 28 the page becomes the generic cream, serif and clay page | check the hue | keep the accent at hue 24 |
| | never a cold or flat-lit photograph | look at crops | a blue noon sky or a flash turns the cream sickly |
| **Coral** (warm grey paper, stationery built in CSS) | never cool paper, a blue signal or a second light; every shadow falls the same way | check the hue and shadow direction | one window, one light |
| | never a pill or flat square button; controls are pressed cards | look | the pressed-stationery control is the material |
| | never a photograph of paper; build stationery in CSS | look | an image of paper is a costume |
| | never the accent as a band, a fill behind text or a head; it is the pressed ink of one settled state | measure | spent only on the settled state, link underlines and focus |

## 3. Accent budget patterns

| Pattern | Rule of thumb | Source materials |
|---|---|---|
| Area cap | the accent stays under 5% of a screen (links, focus ring, a short tick on a rule, one figure) | newsprint, solstice, sport |
| Fill, not type | on paper the accent is a fill under ink, never the colour of a letter | sport, solstice (gold never colours text) |
| Deep variant for small text | a stronger sibling token carries small text, a hover underline or a quiet fill, checked at 3:1 or 4.5:1 against the ground | sport, darkroom, halftone, vellum |
| Where it may sit | name the places: primary control, focus ring, selected row, one highlighted figure; everything else is ink | all nine |
| Scarcity as hierarchy | one filled control per view, a selected plate, a hover caption; a second accent use must replace the first | darkroom, coral |
| Hue guard | state the hue ceiling that keeps the accent from sliding into the generic version (vermilion stays at or under hue 28) | solstice, vellum |
| Never a band | the accent never colours a section or a head; it marks what is actionable or settled | coral, darkroom |

## 4. Colourways and dials

A material may ship up to three named colourways and, if it carries a texture, one or two **dials**. Rules: state the choice in the page header comment (`darkroom: amber`, `arcade: ember/grille`); never mix two colourways or two dial values on one page; every alternate lists only the tokens that change; re-check the contrast pairs for each.

| Material | Colourways (what changes) | Dials |
|---|---|---|
| Darkroom | **amber** (default); **red** (signal `oklch(62% 0.19 32)`, deep `oklch(44% 0.16 32)`); **fibre paper** (light ground `oklch(95% 0.01 80)`, ink `oklch(14% 0.006 40)`, signal `oklch(50% 0.2 30)`, dark specks at 0.12) | none (the grain value moves with the colourway) |
| Vellum | **parchment** (default); **oxblood reversed** (ground `oklch(27% 0.09 20)`, ink `oklch(94% 0.02 80)`, gold pigment `oklch(84% 0.11 85)` texted in the ground, fibre 0.25); **indigo ledger** (cool ground `oklch(93% 0.012 240)`, same ultramarine, fibre 0.14) | none (the fibre value moves with the colourway) |
| Arcade | **ember** (default), **sodium** (lead `oklch(80% 0.165 72)` over answer `oklch(60% 0.145 242)` on `oklch(14% 0.030 300)`), **oxblood** (lead `oklch(83% 0.150 90)` over answer `oklch(58% 0.200 25)` on `oklch(16% 0.028 330)`): colour is "lead over answer on ground" | screen: **grille** (1px vertical RGB stripes at low alpha) or **mask** (triad dot lattice on a 3px pitch) |

Rules of thumb: a colourway changes ground, ink and signal together (never one of them alone); the alternate for a light material is another light one, a reversal is declared as its own colourway; a dial changes a layer, never a layout.
