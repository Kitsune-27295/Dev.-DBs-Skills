# Layout, anatomy and macrostructures

Read when composing a page or a section, choosing a page shape, or fixing a page that feels thin, templated or empty. Every number here is a **taste default** (a calibration, not a standard) unless marked otherwise; a pinned brief or an established system overrides it, on the record. Sizes are quoted at a 1440 x 900 screen. For Operate screens use the app notes at the end; this file is mostly Persuade, Experience and Read.

## 1. Anatomy: what the page is built around

The visitor's job decides where the action lives, which sections belong to the category and how the page ends. Theme, shape and mode dress this anatomy; none replaces it. Across every job: the nav carries the job's own action word (Book, Tickets, Shop, Listen, Start free), the first screen shows the thing itself (the room, the cover, the dates, the screen), and proof arrives in the category's own form, never a generic strip of numbers.

| Job | Action lives | Category-native sections | Ends on |
|---|---|---|---|
| subscribe (newsletter, waitlist, podcast) | in the hero, often it is the hero (name, one line, the field; a podcast shows the latest episode with play) | a sample or latest issue set as it arrives; who writes it; the archive as an index with dates; a reader count only if given | the archive, or a second field: the one job whose close may be an email field |
| book (restaurant, class, clinic, studio) | a picker (party, date, time) or next free times as buttons, in nav and hero, repeated beside the menu or classes | the room or food as a photograph with little copy; the menu (switcher or rows with prices); timetable; how to find it; hours and address | hours, address and the booking again |
| visit (shop, gallery, venue) | today's hours and the address in nav or hero | what is on now as the lead picture; what is coming as dated rows; shelves for a shop; getting there | visit details, or the list for what is next |
| attend (event, festival, race, conference) | tickets in the nav from the first screen; date and place are the headline | lineup or speakers set large; the days as a schedule; ticket tiers with prices; venue and travel; questions | tickets again, questions, or the list for the next edition |
| buy (physical product, small shop) | the product with price and options, often the hero; or a sticky bar with the price | the range with prices; the product in use, close; how it is made; delivery and guarantee as plain facts; reviews only if given | the offer again or the guarantee; an email field belongs in the footer |
| try (app, game, desktop tool) | store or download buttons right under the head, one per named platform | key art or the main screen captured from the product; features as named moments shown in screens; before and after; platforms | the download again beside one last screen; games are short (five or six blocks) |
| sign up (software, API, dev tool) | start in nav and hero with terms in one line; for a dev tool the install command may be the action | the product at work; what it does as named moments; a code sample; pricing with a period switch; questions | the hero action again, or the code sample; never a newsletter |
| hire (studio, freelancer, architect) | a plain contact in the nav and once after the work; no form needed | the work as the page: an index of projects (name, client, year, place) with pictures, one opened as a case; what the studio does; where | contact details, per office |
| join (club, community, membership) | join or "your first visit" in the hero | what a session is like, shown; when and where; membership rows with prices; first-visit guidance; real people only | the first visit, options, or a sign-up field |
| listen (band, film, podcast, publication) | the new release or issue with listen, watch or order buttons side by side | the record or issue (cover, tracks or contents as an index); dates as rows with ticket links; earlier work as covers | dates, more catalogue, or the list; with no release, the act leads and the close is the enquiry |

**How pages end**, in the order real sites use them: the hero action again in a short band; practical details (hours, address, contacts); more of the catalogue; a short trust tail the brief supplied; a mailing list, which suits things that recur and is one close in five, never the default. **Missing content:** build the section as a sample the owner replaces (an example issue, plainly named candles, placeholder track titles), marked in the hand-off; a sample shows the shape of the real thing and never states a fact a visitor could take as true. A section whose whole content would be unsupplied facts (a lineup, a tour) is one line and a text slot, or it waits. Slot only the two facts a visitor needs to act; the rest wait in the hand-off.

## 2. The canvas

- **One container, centred and capped:** about 1440 px with 64 px gutters, so content stays about 1312 px wide at 1920 while gutters grow. Twelve columns inside it, 32 px apart; every section places its parts on them so left edges line up from nav to footer.
- **A section's outer element owns the background and the block padding; the inner container owns width and only inline padding** (a padding shorthand there silently zeroes the rhythm). A full-bleed band changes the background and keeps the container.
- **Type roles** (1.25 ratio from a 16 px body): hero head 84, long hero or statement head 60, section head 52, item title 25, lead 21, body 16, label and caption 14. A section head under 40 px at 1440 is the commonest reason a page looks unfinished; hero head about 1.5 times the section head, section head about twice the item title. Head and its line 16-24 px apart; head block to content 48-64 px (40 in a tight composition); grid items 32 across and 48-64 down; a card or well takes 32-40 px of padding.
- **Section rhythm:** gaps of about 120, 144 and 176 px, mixed (a band that changes paper takes 120 top and bottom). Space is earned by mass: 144 px frames a 700 px section and is a hole under a 200 px one. A page that looks empty wants a bigger head, visual or fuller section, not smaller gaps. Six to nine sections, hero and footer included (five on a thin brief, never fewer); never pad toward a height.

## 3. A section

One piece of content shown at its best (the menu, the lineup, the latest issue, the product at work, the room, the price). Decide the content first, then the composition. Never more than two neighbours with the same skeleton: head-block-then-body repeated is a template however good each body is.

- **Head block:** an `h2` of six words or fewer at section size and at most one lead line, on columns 1-6 or 1-7, or split (head on 1-5, line on 7-12, baselines aligned). Centred only over a symmetric body, and never more centred head blocks than left-aligned ones. A section whose content names itself (menu, timetable, track list) may carry its head inside the content.
- **The body fills the width:** its widest row reaches about ten of twelve columns. A narrow text block with the right half empty is the sparse page's signature: pair it with a visual, split it, or set it as a statement.
- **The body has mass:** a visual 360 px tall or more; three or four items across; a list or table of three or more rows; a working control on the brief's own facts; or a statement at section size or larger. A head and a paragraph are a head block, never a section.
- **A split balances:** text and visual centre on each other within about 60 px and neither column leaves more than a fifth of the row empty. Content sets height (usually 520-900 px; under 360 only for a band, at most twice a page).

## 4. Seventeen compositions

Layouts, not components. A page uses three to six different ones, never the same twice in a row (except in a one-composition shape, where neighbours change ratio). Under 60rem every composition stacks in reading order; visuals keep aspect ratio and lose their minimum height; nothing scrolls sideways except a rail or table that says so.

| Name | Shape (taste defaults) |
|---|---|
| Split | text block (head, line, two to four facts or one action) beside a visual on columns 6-12 or 7-12, 440 px or taller at 4:3 to 4:5; mirror at most once a page; change the ratio between two splits |
| Showcase | head block then one visual across all twelve at 16:9 to 21:9, 560 px or taller; at most two smaller visuals beneath (8+4 or 7+5), never three equal frames |
| Grid | three or four items (or 2x2): plans, products, rooms, dishes; each with photo, large figure or a title big enough to carry the cell, then one line; equal heights, aligned tops, 240 px or taller; never empty frames, stock faces or icon tiles |
| Bento | four to six tiles on six or twelve columns in mixed spans, rows 280-360 px, at least two with a visual, one clearly the lead |
| Rows | three to five full-width rows parted by hairlines, 72-120 px: title on columns 1-5, its line or figure on 6-12; a head block may sit on 1-4 (FAQ, index, timeline, price list) |
| Table | full width, four or five rows of 56-72 px, tabular numerals, the column naming the row one step heavier |
| Figures | three or four real numbers at the long-head size, labels beneath, vertical hairlines; only figures the owner gave |
| Steps | three or four stages, each a real ordered-list numeral (never a `01` label over a head), a title and a line, with a visual where the material has one |
| Statement | one sentence over eight to ten columns in two or three lines, section size up to hero size; with its attribution or one action; once a page |
| Band | a change of paper (or ink, or an accent field where the posture allows) edge to edge, container inside, holding what the job wants there (next free times, buy box, store buttons, next date and address); never an email field by default |
| Form | fields on six or seven columns beside the head block and two to four facts, inputs 48-56 px, one primary action |
| Rail | a horizontal run past the container edge, five or more items with the next cut by the edge, touch and keyboard scrollable, snap points |
| Pinned | one visual sticky on six or seven columns while three or four panels scroll past, each changing what it shows; static under 60rem |
| Switcher | one area, two to five states behind a segmented control (lunch/dinner, month/year); every state real, the first visible without script |
| Index | dense scannable list of the brief's own items with facts in columns, optionally filtered; 6-20 rows, lead row larger |
| Schedule | time against place or day (two-day festival, week of classes, opening-hours strip); current or next slot marked; only for times a visitor plans around |
| Offer | the thing for sale with what a buyer needs at that moment: picture, options, price, action, one line of delivery or terms; often the hero on a buy page |

Not every page has steps, figures or a schedule: steps only for a process the visitor really goes through, figures only for numbers the brief states outright (never one derived, such as 365 mornings from "every day"). Pace: a dense section is followed by a quiet one; the page ends on a real close, which is the job (the next times, the buy box, the latest issue), not a form.

## 5. The hero (first screen only)

Choose a posture from the job and vary it between builds; text beside a picture is the commonest generated hero, so take it only when the picture is the strongest thing you have.

| Posture | Height | Content |
|---|---|---|
| Settled | fills the screen under the nav | centred in the screen; text on six columns, visual on the other six |
| Stage | fills the screen | text on five, a visual on seven at 60-75% of screen height (may bleed off the outer edge) |
| Banner | 50-60% | the first section shows above the fold; references, docs, utilities |
| Ledge | fills | a tall field above, the head resting at the base |
| Corridor | fills | one centred column of 44ch or less, the head larger than usual |
| Poster | 92-100dvh | full-bleed photograph or canvas, content on its calmest part, low and left or centred |
| Counter | fills | the action is the visual: subscribe field with latest issue, booking times, buy box, download with the screen |
| Index | fills | the content is the visual: lineup, menu, issue list set as the lead, head small above |

For Settled, Stage, Banner and Corridor the space under the content is 1.0-1.5 times the space above, and the lowest content sits within about 160 px of the fold; spend spare height on a larger visual or larger type, never on copy. The visual is six or seven columns and 60% of screen height or more (a portrait object at 75% on four or five columns), its centre within about 60 px of the text block's, with 48-120 px between them. No visual: the head grows to display size across eight to twelve columns, or the posture is Banner. Text: head of seven words or fewer, one sentence, one or two actions. A working form is a section or a close, not the default hero.

## 6. The 21 macrostructures

A **vocabulary, not a menu**: design the page the brief asks for, then name the shape you designed; reaching into the list first collapses 21 shapes into the same three. If nothing fits, describe the shape by its fingerprint and name it yourself. Nav and footer belong to the shape, settled with the hero.

| # | Shape | What it is | Reach for | Avoid when |
|---|---|---|---|---|
| 1 | Bento grid | irregular modular blocks of mixed spans; rhythm from size variation, one gap, no rules | many small things to show, several equal entry points | one hero idea |
| 2 | Long document | memo or journal: continuous prose, inline section heads, one column at 60-65ch, line-height 1.65+ | case studies, founder posts, a sale that is philosophical | one decisive action is needed |
| 3 | Marquee hero | one statement or visual fills the fold at poster scale; below it the page becomes a list, grid or prose | the brand or person is the message | value needs explaining in seconds |
| 4 | Stat-led | the hero is a figure the owner gave plus the line saying what it means; everything supports it | proof in numbers (B2B, impact, fundraising) | no real number exists |
| 5 | Workbench | real product captures are the content, short factual captions, no marketing copy | SaaS, dev tools, anything where seeing it is the sale | the product is conceptual or services-led |
| 6 | Conversational FAQ | headings are questions, answers short and direct, disclosures open on `grid-template-rows` | near pricing, sceptical or regulated fields | as a page that opens nothing |
| 7 | Manifesto | polemical large type, one weight and colour, stress from line breaks; says what to believe before what to buy | repositioning, mission, beliefs page | checkout, pricing, product tour |
| 8 | Photographic | huge photographs lead each fold; text is small annotation; photos up to about 45% of the page below the hero | hospitality, fashion, photography, feeling-led brands | nothing to photograph |
| 9 | Quote-led | the hero is a supplied quote with attribution | strong customer voices | no quote supplied: never write or paraphrase one |
| 10 | Specimen | large serif display, asymmetric spans, hairlines, typographic CTA | only when the subject is type, publishing, writing | any other subject (most-copied look) |
| 11 | Catalogue | uniform grid of variants of one thing (3-5 across), hairlines between rows, link per card | foundries, palettes, SKUs, collections | narrative brands, items with hierarchy |
| 12 | Letter | first-person note opening with a greeting, 50ch measure, no button | personal brands, founder announcements, appeals | transactional commerce |
| 13 | Index-first | the page is a list of links; navigation as design | doc hubs, archives, link pages with substance | a hard sell |
| 14 | Narrative workflow | numbered stages with one full-size object each; number inside the heading | products with an explicit workflow | tools that work in one moment |
| 15 | Split studio | diptych: text one side, proof the other, proof keeps its side down the page | feature pages where every claim wants proof | narrative or photographic brands |
| 16 | Feature stack | sticky heading pane with scroll-synced captures; stacks in flow under 60rem | premium products, complex feature stories | mobile-first audiences without a fallback |
| 17 | Type specimen | the typeface at many sizes is the design | foundries, systems with a custom face | off-the-shelf faces |
| 18 | Portfolio grid | filterable project cards, link per card, no global CTA | studios, designers, photographers | products |
| 19 | Map / diagram | one large spatial diagram (system map, floor plan) carries the page; text legend; collapses to an ordered list under 60rem | system overviews, ecosystem maps | stories that should not be read spatially |
| 20 | Ecosystem index | several discovery rails (featured, latest, by category, by people), each with its own heading | marketplaces, community platforms | single-product pages |
| 21 | Component playground | previews with their code, copy button that swaps its label, tab row for frameworks | design systems, snippet and framework docs | marketing pages |

**The fingerprint** (six axes, one choice each, so two builds can be compared): heading placement (left margin, hanging, centred display, bottom-aligned, overlapping, sticky, numbered by structure, inline); body composition (single column, asymmetric two column, justified with hyphenation, marginalia, three equal, full-bleed with margin reset, asymmetric spans); divider language (hairline, ornament, negative space, bleed colour, double rule; one language, varied weight per seam); button voice (solid, outlined, unstyled link, oversized, typographic only, form as CTA); image treatment (full-bleed, tight crop, inline, margin-aligned, none); reveal (fade-up stagger, horizontal sweep, type unmask, number tick on real figures only, typewriter for a terminal only, none). Keep choices from one world (a justified newspaper body wants a typographic CTA) and share no more than three of six axes with the last three builds you know of.

**Domain to a trio** when no shape is named (take the one most distant from the last build): podcast/music: photographic, quote-led, letter; shop: catalogue, photographic, bento; docs/CLI/API: workbench, long document, playground; platform/B2B: bento, workbench, stat-led; agency/portfolio: portfolio grid, split studio, index-first; personal one-pager: long document, letter, index-first; restaurant: photographic, long document, catalogue; fintech: stat-led, workbench, long document; cause: manifesto, quote-led, stat-led; magazine/foundry: specimen, long document, type specimen; event: marquee, manifesto, photographic. Developer docs and developer marketing are different briefs (walkthrough wants workbench; the landing wants bento plus stat-led).

**SaaS section deck** (for shapes 1, 3, 4, 5 on a B2B page): deal cards by role, not position. Base cards that need no invented content: spec sheet (limits, formats, regions), worked example (a real command and its output), changelog (last three or four dated entries), comparison anatomy (row by row, no scores), pricing table (the real price; "contact sales" on every tier signals distrust), FAQ, one CTA strip, footer. Material cards that exist only if supplied: real-capture hero, the owner's own logo row, three named capabilities each with a capture, verbatim testimonials. Every deal deviates twice: drop at least one base card (naming it) and promote a second card into the hero's place or reorder one adjacent pair meaningfully; keep at least five cards or it is a landing strip.

## 7. Nav, footer, chrome

- **Nav:** one line, 56-80 px, sized to the real destinations. Decide it rather than defaulting: edge-aligned (wordmark and one or two links or an action at opposite edges), floating pill, masthead (large centred wordmark over a rule), heavy slab bar, search-led bar with a visible command pill, a banner that retracts on scroll, three-part bar only for four or more real destinations. A side rail only where a sticky object earns it. Text links one weight across states; a tab row scrolls sideways rather than wrapping; under 60rem the links that no longer fit go behind a menu.
- **Footer:** 200-400 px: a mast (large wordmark over the links), a statement (one closing sentence, links beneath), a colophon block (credits and address as one paragraph), newsletter-first only for a subscribe page, a letter close (sign-off and date), index columns only for a hub with a real sitemap. A single line under a hairline suits a letter, document or manifesto.
- **Two sticky tops collide:** the second sticky element takes `top` equal to the nav height, and the nav sits on a higher layer.

## 8. Before shipping, and app notes

Scroll the page one screen at a time: is something on each screen big enough to be its reason? A screen holding only a heading and a line wants a bigger visual, the line set as a statement, or two sections merged. Then squint: with words blurred each section still has a shape and the page a rhythm of heavy and light.

**App screens (Operate)** drop the shape catalogue, the hero, the screen word budget and section rhythm. What replaces them: the shell is the project's own (a new one is a top bar; a sidebar is earned by more than about seven destinations and collapses to a menu under 60rem); standard patterns beat invented ones (tabs, breadcrumbs, command palette) and a modal is the last answer after inline editing and disclosure; density is the design (controls 32-40 px with a 44 px hit target, tables before cards); every region that loads data has four states (loading skeleton in the shape of what comes, empty with the one action that fills it, error with recovery, full); state lives in the URL (filters, tabs, pagination); a fixed type scale at 1.125-1.2 with no fluid heads; the signature is still owed, the one object the tool is known by (the ledger, the timeline, the queue), not a greeting above four stat cards. Mode details: [modes-and-direction.md](modes-and-direction.md); the checkable floor: [floor-and-gates.md](floor-and-gates.md).
