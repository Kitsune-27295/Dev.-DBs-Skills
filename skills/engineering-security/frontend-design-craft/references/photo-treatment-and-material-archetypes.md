# Photo treatment and material archetypes

Read when a page needs one consistent treatment on every photograph, when you must pick a starting material from a prompt, or when deriving a custom material and you want a named archetype to differ from. Companion to [imagery-and-material.md](imagery-and-material.md) (what fills a page, credits, frames) and [genres-and-themes.md](genres-and-themes.md) (genre registers, the theme anatomy). Everything here is a **taste default**; a pinned brand or an owner's photographs-as-supplied override it, on the record.

## 1. Photo-treatment grammar

One treatment on every photograph, the owner's own included, written once as CSS on the slot that holds the image. Grammar: `natural | warm | muted | mono | duotone <dark-token> <light-token> | tint <token>`, optionally followed by dials `con= sat= vib= exp= high= shad= sepia= blur=` with whole numbers (positive or negative). Pick what the material would do to a photograph: a newspaper prints it black, a riso press pulls it through two inks, a warm studio leaves it natural.

| Word | CSS effect (filter functions, defaults) |
|---|---|
| `natural` | none |
| `warm` | `sepia(0.28) saturate(0.94)` |
| `muted` | `saturate(0.65) contrast(0.97)` |
| `mono` | `grayscale(1) contrast(1.18)` |
| `duotone <dark> <light>` | `grayscale(1) contrast(1.08)` on the image, then a multiply plate in the light token under it and a lighten plate in the dark token over it: shadows land on the dark token, highlights on the light one |
| `tint <token>` | `grayscale(1)` plus the same two plates: on a dark paper the pair is (paper, token); on a light paper it is (token mixed with 55% black, token mixed with 82% white) |

| Dial | Meaning | Mapping (taste default) |
|---|---|---|
| `con=n` | contrast | `contrast(1 + n/100)` |
| `sat=n` | saturation | `saturate(1 + n/100)`, floor 0 (`sat=-100` is black and white) |
| `vib=n` | gentler saturation | `saturate(1 + n/200)`; stacks multiplicatively with a word that already saturates |
| `exp=n` | exposure | `brightness(1 + n/100)` |
| `high=n` / `shad=n` | highlights / shadows, approximated as brightness | `brightness(1 + n/300)` / `brightness(1 + n/400)` |
| `sepia=n`, `blur=n` | warmth, softness | `sepia(n/100)`, `blur(n/20 px)` |

Implementation notes: the frame is the material's (its radius, an inset outline of ink at 6-10%, its texture if any), never a border plus a wide shadow. A duotone or tint takes the slot's `::before` for the light plate, so draw keylines or scrims on `::after` or a sibling. A duotone or tint flattens a pale subject (snow, a white wall) into an empty field: choose frames with tonal range and look at each one through the treatment. A photograph inside a product the page draws takes the treatment only if the page adds it. In the 50-theme reference set the spread is natural 19, duotone 13, warm 6, muted 5, mono 5, tint 2: duotone and mono belong to print materials, natural to materials that want true colour.

## 2. Material to treatment

| Material cue | Treatment | Why it fits |
|---|---|---|
| Newsprint, broadsheet | `mono` | the press has no colour |
| Risograph, two-drum print | `duotone ink paper-2 con=14` | two inks only; con lifts the flat mid-tones |
| Blueprint, cyanotype | `duotone paper-3 ink con=30 exp=-10` | white line on prussian; darker than the ground |
| Darkroom, black-and-white prints | `mono high=-20 shad=-12` | prints sit deeper than the ground; never sepia or tint on top |
| Sport results sheet, race programme | `duotone ink paper con=20` | photographs print in the ink, never in their own colour |
| Kraft board, pasted-up zine | `mono con=45` | toner-hard copies |
| Poster or brutalist stock | `duotone ink paper con=24` | flat stock, hard contrast |
| Retro screen (CRT, terminal) | `tint accent` or `duotone paper accent con=20` | the screen colours the picture; at most one photograph where glyphs cannot be made |
| Warm studio, daylight, cloth, food | `natural` with small `con`, `sat` | true colour is the point |
| Golden-hour, cream and lamplight | `warm` (sometimes `high=-12`) | warmth without cast on skin and wood |
| Quiet SaaS, grey-warm paper | `muted sepia=8` | lowers photographic noise next to UI |
| Dark atmospheric, lamplit or smoked | `warm sepia=50 sat=-12` or `natural con=4 vib=6` | low-key, keep chroma restrained |
| Lavender or single-hue brand | `tint accent con=10` | pulls every picture into the one hue |

## 3. Material archetypes (about 12 recipes condensed from 50)

Read as "what is this material made of", not as a page plan. Fields: genre, posture, paper, display class, accent, photo. Keywords are a router sample; pick the archetype whose keywords the brief hits, then make the one the last build did not use.

| Archetype (example slug) | Defining traits | Genre / posture / paper | Display class, accent, photo | Router keywords |
|---|---|---|---|---|
| **Broadsheet** (newsprint) | justified columns under hairline column rules, a double rule, one dried-brick signal under 5% of the screen, no boxes, no shadows | editorial, restrained, light 94 hue 92 | slab serif, warm 32, `mono` | newspaper, magazine, journalism, op-ed, newsletter |
| **Specimen** (specimen) | razor-hairline high-contrast serif, 1px square rules, one ink-blue that also draws metric guides | editorial, restrained, light 96.5 hue 82 | high-contrast serif, cool 262, `duotone ink paper` | typography, foundry, letterform, portfolio, essay |
| **Darkroom** (darkroom) | print-black ground, light grain, hairline extra-condensed capitals at weight 200, zero radius, B&W prints deeper than the ground, one safelight accent on a control or a number | atmospheric, restrained, dark 12.5 hue 55 | display-condensed, amber 58, `mono high=-20 shad=-12` | photographer, film, prints, exhibition, gallery |
| **Terminal** (terminal) | one hue as a three-step lightness ramp, every glyph mono, pictures as character grids, no second hue, no rounded corner | atmospheric, committed, dark 12.5 hue 150 | mono, green 142, `duotone paper accent con=20` | cli, shell, tui, self-hosted, open-source |
| **Blueprint** (blueprint) | drenched prussian sheet, white line ink as the only signal, double keylines, dimension strings in mono, photographs as cyanotypes | modern-minimal, drenched, mid 35 hue 256 | geometric sans, neutral 240, duotone | architecture, engineering, planning, surveying |
| **Risograph** (riso) | bright uncoated stock with no black, a blue drum for words and a fluorescent pink drum for fills, purple where they overlap, grain, one word a hair out of register | editorial, committed, light 97 hue 90 | grotesk heavy, pink 356, `duotone ink paper-2 con=14` | riso, zine, print studio, small press, poster |
| **Brutalist poster** (brutal) | near-white stock, 3px ink rules, boxed cells and solid fills, zero radius, one acid-yellow fill, uppercase heavy grotesk | editorial, committed, light 97.5 hue 95 | grotesk heavy, yellow 105, `duotone ink paper con=24` | brutalist, raw, statement, agency, streetwear |
| **Results sheet** (sport) | cool concrete paper, blue-black ink, uppercase condensed over a humanist body, condensed figures and mono times, one volt fill that is never type on paper | editorial, restrained, light 98 hue 250 | display-condensed, volt 120, `duotone ink paper con=20` | running, race, training, league, fixtures, scoreboard |
| **Quiet tool** (cobalt, coral) | cool or warm near-white paper, hairlines, one control carries the single accent, a mono face for what was measured | modern-minimal, restrained, light 97-98.5 | grotesk sans, cool 256 or warm 30, `duotone graphite paper` or `muted sepia=8` | api, sdk, docs, saas, billing, dashboard |
| **Instrument night** (console, vantage) | graphite or blue-black ground in three lightness steps, pale ink, hairline panels cut from one surface, one hue for people and another for instruments | modern-minimal, restrained, dark 13.5-17 | grotesk sans, amber 80 or lime 126, `duotone paper-3 ink` | lab, monitoring, observability, protocol, research |
| **Light and water** (refract, ribbon) | sunlit plaster or off-white, a live generated light effect as the only ornament, light-weight display, one water or teal signal | atmospheric, restrained or committed, light 98 | grotesk sans, cool 232 or teal 190, `natural` or `muted sepia=14` | pool, spa, hotel, skincare, generative |
| **Drenched field** (hedgerow, squeeze) | one saturated ground owning the whole page, cream or warm-white ink, tiles a step lighter or deeper, one contrasting signal, fruit or botanicals photographed close | editorial or playful, drenched, dark 24 / mid 41 | high-contrast serif or geometric sans, chartreuse 118 or peach 56, `natural` | distillery, forager, grocer, food box, delivery |
| **Cloth and daylight** (loom, garden, atelier) | ecru or oat paper with sand steps, thin rules and one ink rule, roman serif heads over a grotesk, close daylight photographs in true colour, one deep indigo or leaf-green | editorial, committed or restrained, light 94-96 | roman serif, cool 266 or green 140, `natural` | weaving, textile, craft, handmade, garden |

Archetypes missing above and worth deriving your own version of when the brief asks: playful soft (rounded sans, torn-edge or card-stock controls, three accents that never blend), coin-op arcade (pixel capitals, hard offset shadows, two loud inks that take turns), and poster-condensed manifesto (warm near-black, a heavy condensed capital, a heavy ink bar, one fighting red). Their failure modes are in [material-donts-and-accent-budget.md](material-donts-and-accent-budget.md).

## 4. How to use the table

1. Match the brief's words to the router keywords; shortlist two archetypes, not one.
2. Choose the one furthest from the last build you know (genre, paper band, display class, accent band).
3. State the pick once with its reason; build tokens from the archetype's traits, not from its example page.
4. If the real brand or subject contradicts the archetype (a bookish subject drawn to cream, serif and clay), treat that first palette as spent and derive instead ([genres-and-themes.md](genres-and-themes.md) section 3).
