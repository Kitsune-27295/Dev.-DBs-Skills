# Floor and gates

Read when walking the floor (SKILL.md section 6) before handing back, or when a floor item is disputed. Numbers match SKILL.md. Check classes: **M** mechanical (grep, ripgrep, the project's stylelint or eslint), **M+J** mechanical candidates then a human look, **R** needs a render at a stated size, **J** judged. Patterns are starting points for `grep -rnE` or `rg`; adapt to the stack (CSS, SCSS, CSS-in-JS, Tailwind utilities) and always run them on the files that ship, not on vendored or generated code.

## How a rule binds

| Tier | Meaning | Who may override |
|---|---|---|
| **Hard** (unmarked in SKILL.md) | protects access, honesty or robustness | nobody; fix it |
| **D** (default) | a model-made default, or a house taste rule | a pinned brief or brand, recorded as a "brief override: item, source of the pin, reason" |
| **Reflex** | a judged habit | a real reason tied to this page, recorded |

An override is about this page and names its source ("brief pins uppercase labels", "brand guide gradient"). "It looks better" is not a reason. Past three overrides on one build, the taste belongs in the project's design file, not in repeated exceptions.

## The 24 items

| # | Rule | Class | Hint (adapt) | Fix | Why |
|---|---|---|---|---|---|
| 1 | Colour and font-family only via tokens at `:root` | M | literals: `#[0-9a-fA-F]{3,8}\b`, `rgba?\(`, `hsla?\(`, `oklch\(`, `font-family:` outside the token block; Tailwind arbitrary values `\[#` | lift to a named token, name by role (`--ink-muted`) not value | one place to change, audit and theme |
| 2 | No `transition: all` | M | `transition(-property)?:\s*all`, `transition-all` | list properties | `all` animates layout and every future property by accident |
| 3 | Only `transform` and `opacity` animate | M | `transition[^;]*\b(width\|height\|top\|left\|margin\|padding)\b`, `@keyframes` bodies | move with `transform`; reveal with `opacity`; for size changes, `grid-template-rows` 0fr to 1fr or a fixed-height morph | layout properties force reflow every frame |
| 4 | Reduced-motion fallback; visible with scripting off | M | files with `@keyframes\|transition\|animation` but no `prefers-reduced-motion`; reveal classes with `opacity:\s*0` or `visibility:\s*hidden` not scoped under `.js` | media query that removes movement (keep opacity changes short); `.js .reveal { ... }` or animate from visible | vestibular safety; a failed script must not ship a blank page |
| 5 | `:focus-visible`, instant, 3:1 | M+R | `outline:\s*(none\|0)`, count of `:focus-visible`; any `transition` on the ring | a ring in an accent or ink token with offset; measure against the surface it sits on | keyboard users lose their place otherwise |
| 6 | `overflow-x: clip` on html and body | M+R | `overflow-x:\s*hidden`, `100vw`, missing `overflow-x:\s*clip`; render at 320, 768, 1280, 1920 and check `scrollWidth > clientWidth` | `clip` on both, `width: 100%` | `hidden` on body breaks sticky and makes a scroll container; `100vw` includes the scrollbar |
| 7 | `minmax(0, 1fr)` tracks; heads wrap | M | `grid-template-columns[^;]*\b1fr` without `minmax`; display headings lacking `overflow-wrap` | `minmax(0, 1fr)`; `overflow-wrap: break-word; min-width: 0` (not `anywhere`) | a bare `1fr` grows to the content's minimum and pushes the page wide |
| 8 | Capped, centred container | M+R | no `max-width` on the page wrapper; render at 1920 and count columns | cap 1360-1520 px, centre, hold column counts, cap `vw` visuals | an uncapped layout stretches lines and scatters content |
| 9 | Hero fits the first screen | R, `vh` M | `[0-9]+vh` on hero; render 1280 x 800 | `svh`/`dvh`; lower the display clamp, tighten leading, a two-line sentence, trim padding | the headline and action are the page |
| 10 | No invented facts, no fake success | J | search the diff for figures, quotes, company names, `Thanks`/`Sent`/`You're on the list` with no request | the user's number, a labelled text slot, or nothing; leave the form's endpoint empty and say so | trust; fabricated proof is the most expensive tell |
| 11 | No card in card | M+J | nested elements both carrying `border`, `shadow` or panel background; class names `card` inside `card` | one containment layer; use spacing and a hairline inside | nesting flattens hierarchy and wastes width |
| 12 | No emoji icons; one icon set | M | `rg -P "[\x{1F300}-\x{1FAFF}\x{2600}-\x{27BF}]"` in markup; imports from two icon packages | one library, custom SVG or type | emoji render differently per OS and read as placeholder |
| 13 | No default purple-blue gradient, no gradient text, no pure black/white | M | `linear-gradient` with hues roughly 250-330, `background-clip:\s*text`, `#000\b`, `#fff\b`, `#ffffff`, `#000000` outside tokens | one anchor hue, solid ink; tint neutrals toward the anchor (chroma around 0.005 or more) | the most common machine-made look; pure black on pure white also vibrates |
| 14 | Labels are not tracked caps | M | `text-transform:\s*uppercase`, `font-variant(-caps)?:\s*small-caps`, `letter-spacing:\s*0?\.(0[4-9]\|[1-9])`, Tailwind `uppercase`, `tracking-(wide\|wider\|widest)` on labels, nav, tags, table heads | body face, one step smaller, sentence case, untracked. Legal: a wordmark; a control on a page whose display type is itself uppercase | the reflex "small tracked capitals" label is the strongest generated-page signal; legibility at small size drops with caps |
| 15 | No eyebrow; no lone accented word in a head | J | a short inert line above a heading; a heading containing one `<em>`, `<span>` or `<mark>` | open with the heading; set the head one way, or break the line | the head carries its own weight; the highlighted word is a template |
| 16 | Copy budget (Persuade) | R+J | count visible words per 900 px window at 1440; hero text blocks | headline, one sentence, actions; a section is a head block then its composition; fullness from scale and pictures, not words | one idea per screen reads as design; walls of text read as generated |
| 17 | Readable type | M+R | prose `max-width` outside 45-75ch, body under 16 px, running text leaded under 1.3, anything under 12 px | `max-width: 65ch`, body 16 px at 1.5-1.65 | reading comfort and zoom resilience |
| 18 | Contrast measured | M+R | compute pairs from tokens; check text over images and tinted surfaces | fix the pair; secondary text on a coloured surface is tinted from that surface, never grey | unreadable text is the plainest defect. Formal conformance: `frontend-design-craft` |
| 19 | No template punctuation | M | ` · ` between three or more items, `→` or `&rarr;` inside link or button text, `::before` dots on labels | line breaks, columns, hairlines; a verb as the label | an instantly recognisable generated cadence. One dot in a byline or a live status is fine |
| 20 | No fake window chrome or drawn product | J | traffic-light dots, URL pills, drawn "dashboard" made of divs in a hero | a real screenshot of the running product in a `figure`, or no frame; one device frame at most, real content inside | drawn products signal that nothing real exists |
| 21 | Real shadows | M | `box-shadow:\s*0\s+0\s+\d+px` with a colour, `box-shadow:\s*\d+px\s+\d+px\s+0` (hard offset), blurred orbs, `filter: blur` blobs behind text | offset plus blur, elevation by lightness on dark | glow and hard-offset shadows are costumes; allow them only when the brief's world is that |
| 22 | States | J | each control class has `:hover`, `:focus-visible`, `:active`, `:disabled`, and loading/error where data moves | add the eight states once as a shared component rule | stateless controls feel dead |
| 23 | No wrapping buttons and nav | R | render 320 to 1920 and check label heights | shorten; `white-space: nowrap` | wrapped labels break rhythm and tap targets |
| 24 | Media hygiene | M | `<img` without `alt`, `width`/`height` or `aspect-ratio`; `<video autoplay` without `muted`; `loading="lazy"` on the hero image | size attributes, alt, `muted playsinline`, priority on the largest above-the-fold image | layout shift, broken autoplay, slow first paint |

## Reflexes: defaults to question, not floor items

Each is legitimate when the brief earns it; reaching for one with the axis free means you were not deciding. Fix by deciding something specific to this subject.

- Equal three-column cards of icon over heading over text as the page structure; an icon in a rounded tile above a heading; a thick coloured bar down one side of a card.
- The hero-metric template (big number, small label, supporting stats). A bare figure as the only headline.
- Everything on one centred axis (title, lede, action, mark); the same separation and gap between every section.
- The AI page shape: hero, three features, call to action, footer; an email-signup band as the close on a page whose job is not subscribing; section numbers (`01 / 02`) with no sequence meaning.
- The same lift or scale on every card; hover on non-interactive elements; images scaling on hover; bounce or overshoot easing on state changes.
- Glass and blur as decoration; glow; zero-blur offset shadows outside a world that chose them.
- Monospace as costume on labels; a system face as display voice; Inter, Roboto or Poppins as the display face when the face is free.
- A modal for a task that needs neither interruption nor protected focus; a celebratory toast for something the user already sees.
- Decoration text: rotated vertical text, scroll cues, a version or beta pill in the hero, a decorative count on tiles; a fact printed in four sections.
- A drawn object, plant, person or building as an illustration; an empty gradient picture slot; a row of 24 or more identical marks standing for a quantity (set the number in type); a photo wall where photographs cover over a third of the page below the hero.
- Symbols of hate movements or militarism as motif or ornament, from any "world": use the world's neutral forms.

## Browser-default surfaces

The parts nobody drew still carry the design, and defaults here are the cheapest signal that a page was assembled: `::selection` colours, caret colour (`caret-color`), scrollbar (`scrollbar-color`, `scrollbar-width`), underline offset and thickness on links, `accent-color` on native controls, `font-variant-numeric: tabular-nums` in tables and figures, `color-scheme` for dark UIs. Theme them from the palette tokens.

## Floor scope by mode

| Item | Persuade | Operate | Read | Experience |
|---|---|---|---|---|
| 9 first-screen fit | hero | first working region | title and first paragraph | the work itself |
| 16 copy budget | applies | exempt | exempt | exempt (the work carries it) |
| 20 drawn product | applies | applies (screenshot, never a mock of a reachable product) | applies | applies |
| 22 states | primary actions | every control and data state | links, code copy, search | navigation and controls |
| Control height (judged default) | 44-52 px | 32-40 px with enlarged hit area | 44 px | 44 px |
| Reflex "AI page shape" | applies | not applicable | not applicable | not applicable |
