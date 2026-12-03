# Render measurements

Read when the sweep ([sweep-and-evidence.md](sweep-and-evidence.md)) must measure instead of eyeball: contrast over images, focus rings, the fold at three desktop sizes, density, mass, spacing, pictures. Every method below works from any browser, headless or DevTools: a screenshot plus a few lines of script run in the page. Numbers are the source author's taste defaults except contrast (WCAG 2.2), the 44px hit area and the 16px body, which are standards owned by `frontend-design-craft` for conformance claims. The gate each measurement feeds is named in brackets and described in [gates-extended.md](gates-extended.md) or [floor-and-gates.md](floor-and-gates.md).

## 1. Capture protocol

| Step | Rule |
|---|---|
| Widths | 320, 375, 414, 768, 1024, 1280, 1440, 1920 |
| Heights | 800 up to 1280 (812 for the 375 phone first screen), 900 at 1440, 1080 at 1920 |
| Motion | emulate `prefers-reduced-motion: reduce` so every reveal shows its end state; what must still run takes an explicit keep-motion class |
| Settle | wait for fonts to be ready (cap 3 s), then two animation frames; for full-page shots flip lazy images to eager, scroll the document in 700px steps, wait up to 15 s for loads, decode, return to top; hide dev-server overlays; force `scroll-behavior: auto` |
| Shots to keep | first screens at 1280 x 800, 1440 x 900, 1920 x 1080; full pages at 375 and 1440; hero-only passes at 375 x 812 and 1280 x 800 before any section below the fold exists |
| Dedupe | the same finding at several widths is one finding; keep the first width that shows it |

What each size measures:

| Size | Measures |
|---|---|
| every width | horizontal scroll (`scrollWidth` over `innerWidth` by more than 1px), a button or primary nav link wrapping to two lines (text rectangles whose tops differ by over 0.6 of a line) |
| 320, 375 | text within 8px of the screen edge; an element past the edge hidden only by the page's clip; collapsed slots; stub last lines |
| 1280 x 800 | the fold (section 4), computed contrast and its pixel check, accent footprint, two sticky tops, stub last lines |
| 1440 x 900 | everything in sections 4 to 8: density, rhythm, mass, boxes, pictures, focus ring walk, hidden-at-rest text, overlap |
| 1920 x 1080 | container cap, gutters, measure (section 4) |

## 2. Contrast from pixels, not from CSS

1. **Computed pass.** For each element with its own text, take the text colour (skip text under 90% opacity) and the nearest ancestor background that is 90% opaque or more (else the body, else white). Threshold 4.5:1; large text (24px, or 18px at weight 700) 3:1. Report only when the ratio is under threshold minus 0.05. One finding per selector, 10 a page at most.
2. **Gradients.** Read the colour stops of the gradient behind the text (ignore hairline gradients of 6px or less), blend each over the base: best stop under threshold is a fail; only the worst stop under is a warning to check where the gradient is darkest or lightest.
3. **Pixels behind the text.** For every computed failure: make the text invisible (colour transparent, text-shadow none, text-stroke width 0, decoration colour transparent), scroll the element to the centre, screenshot only its box, take the **median of each colour channel**, restore the styles, then compute the contrast of the original text colour against that median. At threshold minus 0.05 or better the computed finding is dropped (the real backdrop, an image or a gradient, is fine); otherwise the finding keeps the measured ratio. This is the only trustworthy method for text over photographs, tints and gradients.
4. **Field edges** (inputs, selects, textareas of the text types): take the best of the fill against the surround, any border of 1px or more against what is behind it, and a hard 1px ring shadow, looking up to three ancestors no taller than the field plus 48px. Under 2.95:1 fails [G40].
5. **Button text near its fill:** a ratio under 1.6 is a fail [G41].
6. **One scheme only.** A render sees the active colour scheme. Check the other numerically from the tokens ([responsive-dark-and-dataviz.md](responsive-dark-and-dataviz.md)).

## 3. Focus ring sampling [floor item 5, G26a]

Clear focus, then press Tab up to 16 times, waiting two frames per press; de-duplicate by tag, first class and text. Disable transitions on the focused element before reading (rings must be instant). A target under 4px square measures its label or parent.

- **Nothing shows:** if the element has no outline, compare the computed look (outline, box-shadow, border colours, background, colour, text decoration, opacity) of the element, its five nearest ancestors and their pseudo-elements, focused versus blurred. Identical means no visible focus: fail, list up to four.
- **Ring present:** ring colour (ignore under 50% opacity) against the nearest 90%-opaque background. Under **2.95:1**, re-measure from pixels: hide the outline and shadow, screenshot the control plus its offset, width and 3px, take the channel medians of the surrounding pixels excluding the control's own rectangle, recompute. Still under 2.95:1 fails. (2.95 rather than 3.0 only absorbs rounding.)

## 4. The fold at three sizes

| Size | Measurement | Verdict |
|---|---|---|
| 1280 x 800 [G44b, Fl] | `h1` bottom past 800 or top above 0; the first visible link or button in the hero past 800. Judged by eye: the lede and the visual's focal point are also visible | fail. Fix: lower the display clamp, tighten leading, a two-line lede, trim padding |
| 1440 x 900 [G44c, Rx] | hero (the section or header around the `h1`) ends past 908, or before 756 when more than one section exists (the target: the next section starts at 760-900). Free postures (poster, ledge, banner, custom) are exempt | the hero is exactly one screen and fills only its screen |
| 1440 x 900, visual | take the largest element of 160 x 120 or more beside the text (not overlapping it by more than 40px). Its centre more than 60px from the text block's centre; the text ink ending over 240px short of it while the column gap is 120px or less; a gap over 120px, or the visual within 8px of the viewport edge with a gap over 48px (a stage that bleeds off the edge is allowed) | the visual sits 48-120px from the text, centred on it, never pinned to a corner |
| 1440 x 900, vertical [G44a, Rx] | space from nav bottom to first content over 24px and the space below the content (to the next section's content, at most 240px) more than 8px smaller | content centred in its screen: space below 1.0-1.5 times the space above (a ledge sits low on purpose) |
| 1440 x 900, dead band [G79, Rx] | last hero content ends above the fold and more than 160px of nothing separates it from the next section or the fold. Ledge and poster postures exempt | centre it and grow the visual or the head; never fill with copy |
| 1920 x 1080 [G44d, Fl] | hero text starts under 120px from the screen edge; hero runs past 1088; any text block over 1600px wide; a grid that gained columns | cap the container 1360-1520, hold column counts; gutters grow, the measure does not |

Hero postures (settled, banner, corridor, stage, ledge, poster, counter, index) are described in [layout-anatomy-and-macrostructures.md](layout-anatomy-and-macrostructures.md).

## 5. Density, rhythm and mass (1440)

| Measure | Method | Threshold |
|---|---|---|
| Words per screen [G58, Fl] | count words of two or more letters in visible text (not slots, credits, hidden); slide a 900px window down the page in 50px steps, each text box weighted by its overlap | over 95 fails, over 80 warns; the hero holds at most 2 text blocks (headline, lede, small, label-like) before its actions; 450 words a page |
| Section gap [G59, Rx] | between the painted content of one section and the next (not box edges); count gaps over -50px | any gap under 120 minus an 8px tolerance (64 where the paper, colour or painted image, changes); more than 2 gaps that are all equal |
| Section count | outermost `section`, direct `main` children, footer, taller than 40px | over 9 warns; under 5 warns (a strip, not a page) |
| Section heads [G78, Rx] | median `h2` font size below the hero | under 40px |
| Thin section [G77, Rx] | for each section below the hero: its painted width as a share of the whole page's span; and whether it has **mass** | under 72% wide and not a statement, or no mass. One painted band of 40 words or fewer holding a link or button is allowed once |

**Mass** is any one of: a visual (image, SVG, canvas, video, figure, slot) 300px tall or more; a filled or bordered box 240px tall and 35% of the page width or more; a table of four or more rows at 60% width or more; three or more siblings in a row (tops within 12px, distinct lefts) spanning 70% of the width, or in a column set spanning 40% and 120px tall; two or more form fields; a **statement** (type 40px or more, 40 words or fewer, at least 1.8 lines, half the width or more; or any text of 72px or more).

## 6. Boxes, heads and text

| Measure | Method | Threshold |
|---|---|---|
| Crowded head [G71] | each `h2`-`h4` outside nav, footer, tables, slots and boxes under 200px tall: nearest text or media box above and below that overlaps it horizontally | below gap 6-160px, above gap under 0.75 times below and at least 12px short; fail only when two heads do |
| Cramped box [G72] | blocks over 100 x 30px (and under 90% of the width) with a fill unlike what is behind them, or borders left and right: ink extents of their own text (type of 40px or more trimmed 0.2em top and bottom) against the padding box | sides under max(8px, 0.5em, capped 24) or top and bottom under max(4px, 0.3em, capped 12) |
| Phone gutter [G72] | at 375, a paragraph, list item, head or quote with 40+ characters of own text whose ink spans over 120px | within 8px of either screen edge |
| Control height [G39b] | buttons and text inputs outside nav, header, dialogs, tablists | marketing under 42 or over 54px (target 44-52); app UI under 30 or over 54 (target 32-40 with a 44px hit area) |
| Strain [G75] | any text under 11px; prose of 60+ characters under 12px; multi-line prose leaded under 1.3 | warn |
| Measure [G25] | paragraphs of 240+ characters, three or more lines (count columns) | over 88 characters a line |
| Sliver [F17] | a block of 24+ characters narrower than 8 font-sizes and 3.6+ lines tall | warn |
| Weights [F19] | round to hundreds, count those carrying 30+ characters | over 3 |
| Orphan [F20] | equal-width grid or wrapping row of 3+ items: rows by top (4px) | last row holds one item under a row of two or more |
| Stub [F26] | at 375 and 1280, heads of 2-3 lines and paragraphs, skipping blocks with `br`, under 4 words, under 200px wide, flex or grid children | head: last line under 35% of the one above; paragraph: last line is one word under 30% of the widest. Fix with `text-wrap: balance` on heads, `pretty` on copy |
| Card tiles [G3] | three or four children in one row, equal widths within 4%, each 160px+ wide with an icon of 96px or less above its heading | warn |

## 7. Pictures and accent

- **Accent footprint [G23].** Divide the 1280 x 800 viewport into 16px cells. A cell is accent when an element covering it has a background, or text of 32px or more, within 30 of the accent (or second accent) token on summed RGB distance; hit-test rotated elements; stop after 4,000 elements. Only when the posture is restrained. Over 5% warns, over 8% fails; atmospheric registers 20% and 30%. A declared surface colour is not accent.
- **Photo share [G83].** Sum, below the hero and above the footer, the area of photographs (not SVG, not images under 200px natural width, not captures marked as product) and large background images (each at least 160 x 80), counted as visible height times the smaller of its width and the container; divide by the container width times the page height below the hero. Over **36%** (45% on a photograph-led shape) with 3+ pictures warns.
- **Drawn illustration [G80], empty picture [G81], counting device [G82]:** thresholds are in [gates-extended.md](gates-extended.md); measure by element size and shape count. A picture "shows" something when image, video or canvas area covers a quarter of its box, or it holds 4+ text-bearing leaves or 80+ characters.
- **Broken images [G76]:** `complete` with `naturalWidth` 0. **Slots [F18]:** under 40px either way.

## 8. Phone parity [F25]

At 1440 list the paragraphs, list items, heads, descriptions, cells and captions that are visible (outside nav, header, dialogs, hidden, aria-hidden). Resize to 375 x 800. Count words of items hidden (display none, hidden, zero size) whose text no longer appears in the page: 40 words or more warns. A table whose first row has two or more cells starting at the right edge warns: keep the column that names the row and the one that acts on it in view.

## 9. Load health and overlap

| Check | Method | Verdict |
|---|---|---|
| Script error | listen for uncaught page errors during load | fail: a page that throws ships half-working |
| Fallback face | any stylesheet or font request that failed or returned 400+ | warn: never sign off or review a fallback face; recapture |
| Hidden at rest [G62, Fl] | after load, characters of text that are still invisible (`opacity` 0, `visibility` hidden) over total, when total is over 500 and hidden over 150 | over 30% fails |
| Text under another element [G73, Fl] | scroll in steps of max(200, viewport height minus 100); for each text rectangle at least 6px square centred in view, not in fixed or sticky chrome, hit-test its centre (make `pointer-events: none` text temporarily hit-testable); the top element is neither the text, an ancestor, a descendant, an invisible empty box nor pinned chrome | fail, list up to 3 |
| Did not render | navigation error, HTTP 400+ | fail: an unrendered page is never a pass |

## 10. What a render cannot see

The other colour scheme; hover and active states; real data lengths and empty or error states; scripting-off behaviour; screen-reader order; print; widths between the eight sizes. Say so in the report ([sweep-and-evidence.md](sweep-and-evidence.md) section 4) and use `frontend-design-craft` for the access and worst-case-data findings. When no browser is reachable, mark every row here "not verified".
