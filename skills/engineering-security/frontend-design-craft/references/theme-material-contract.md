# Theme and material spec: authoring and validating one

Read when you must write, extend or audit a reusable visual material (a theme, preset, skin or design-system-lite) as a file other pages will inherit. [genres-and-themes.md](genres-and-themes.md) section 2 owns what a theme is, its header fields, its body order, the "may not carry" list and the seven AI-look contradictions; this file adds the working skeleton, the validation checklist and the failure patterns, and does not repeat those lists. A pinned brief or an existing system overrides everything here, on the record. Numbers are taste defaults unless marked.

## 1. Skeleton to copy (header, token block, body headings)

```
---
name: <Name>            slug: <kebab>        genre: editorial | modern-minimal | atmospheric | playful
paper: <light|mid|dark> <L> <hue>            display: <class> <face>
accent: <warm|cool|neutral|chromatic-name> <hue>
posture: restrained | committed | full-palette | drenched
keywords: <10-25 lowercase routing words>
material: <paper, ink, faces, surface, signal: materials only, no objects>
photo: <treatment, see photo-treatment-and-material-archetypes.md>
---
# <Name>
<one paragraph: what it feels like and what it is not; no brand names>
## Tokens   ## Type   ## Surfaces   ## Range   ## Controls
## Motion   ## Voice   ## Do-nots   ## Build hint
```

Token block, one `:root` in OKLCH with no comments inside it (it is copied verbatim into a page's token file):

| Group | Tokens |
|---|---|
| Colour | `paper`, `paper-2`, `paper-3`, `ink`, `ink-2`, `muted`, `rule`, `accent`, `accent-ink` (text on an accent fill), `focus` |
| Optional colour | `accent-deep` (the stronger variant that small text or a hover underline needs on paper), `rule-2`, `slot` (the wash for an empty picture slot when it should not take the accent) |
| Type | three font tokens (display, body, outlier), `tracking-display`, `display-weight` (the one weight every head takes) |
| Shape | `radius-card`, `radius-pill`, `rule-hair`, optionally `rule-bar` or `rule-double`, `shadow-card` (`none` is a legal value) |

## 2. Validation checklist (all must pass before the material ships)

- **Header:** paper band is one of light, mid, dark; display class is one of the thirteen; accent band is warm, cool, neutral or `chromatic-<name>`; genre and posture from the four values each. **Keyword count:** the authoring rule says 10-25; the shipped validator only refuses fewer than 8. Write 10-25.
- **Required tokens present:** paper, ink, muted, rule, accent, accent-ink, focus, the display and body fonts, `radius-card`, `tracking-display`, `display-weight`.
- **Contrast pairs at 4.5:1 or better:** `ink-2` on `paper`; `muted` on `paper` and on `paper-2`; `accent-ink` on `accent`. Compute from the OKLCH values; an accent that fails as small text on paper must ship an `accent-deep` and say where each is used.
- **Neutrals tinted:** paper, ink and muted chroma at least 0.005 unless the file names the waived rule (pure grey is the exception to declare, not the default).
- **Body:** all nine sections present, in order, 3,000-8,000 bytes (the hard cap is 8,000); no em or en dash in the file.
- **Build hint:** at most about 20 lines of CSS and every colour, duration, easing and space a token: no raw `ms`, no bare `ease`, no `black` or `white` keyword, no raw spacing in px where a space token exists, no uppercase label rule, no tracking above about 0.045em on uppercase.
- **Photo line parses** and every token it names exists (see the photo reference).
- **Refused wording:** a drawn-illustration prescription, a signature object or move, a rule about space or density ("air carries the page"), an eyebrow, kicker or overline, small caps, an arrow or "Learn more" copy, a label-tracking token, a second font link that loads more than one family from a host that drops all but the first.
- **A picture** (hero screen plus one lower screen) shows the material at work with real photographs or the product built, never an empty slot; a theme without one validates with a warning.

## 3. Failure patterns when writing a material

| Pattern | Symptom | Fix |
|---|---|---|
| Layout leaking in | "three columns", "full-bleed hero", "generous space" | move to the layout rules; keep only paper, ink, rule, radius, depth, texture |
| Component leaking in | a named plate, ticket, sticker sheet or drawn object | describe the surface it would sit on; a material has no parts a page must include |
| Do-nots that restate gates | "never use `transition: all`" | keep only failures specific to this material (see [material-donts-and-accent-budget.md](material-donts-and-accent-budget.md)) |
| Hidden second accent | a "support" hue used as a fill beside the accent | declare it as posture `full-palette` or `drenched`, or cut it |
| Face by reputation | serif because the subject is a book, mono because tech | choose by the real headline set in the face; see genres-and-themes section 4 |
| Photo-less material | the page looks empty without pictures | fill the Range section: what this material makes alone (a figure in the display face, rules as a table, the accent as a form band) |
| Dial and variant sprawl | six colourways | at most three, stated by name, never mixed on one page |

## 4. Using a finished material

State the pick once with its reason (nearest keywords, then most distant from the last build). Write the chosen colourway and dials in the page's header comment so a later pass can check them. Inherit the material's tokens; do not edit them per page: a change belongs in the material file. When a pinned brand exists, the brand's tokens replace the material's colours and faces and the material survives only as rule, radius, depth and motion character.
