# Redesign record: proving what was kept

Read when a redesign or polish must show that behaviour survived: every link, form, field, handler, test hook and script a page had. What a redesign keeps, the depth table, the procedure and the hand-off block are in [redesign-and-audit-verbs.md](redesign-and-audit-verbs.md) section 1; this file is the record that makes "kept" checkable, how losses are put on the record, which findings become notes when the layout stays, and the comparison page. Committed browser tests for the kept behaviour belong to `playwright-qa-orchestrator`.

## 1. The before record

Take it before touching any file, from a clean working tree (ask the owner to commit or stash; never do it for them). In a framework project record against the running dev server: the empty shell of an HTML file proves nothing. Look at the screenshots before reading any finding, so a checker does not write the verdict. Record:

| Item | How it is identified | Strength when lost |
|---|---|---|
| Links | every `href`, `to` and `action` value, not bare `#`; leading `./` stripped; same-page hashes keyed by the hash, same-origin by path plus query plus hash, external by full URL | fail |
| Fields | by `name`; else by `#id` (ignore ids a framework generates, such as `radix-`, `headlessui-`, `react-aria-`, or starting `:`); else by test hook; else by position ("unnamed input 2") | fail |
| Forms | key (id, else method plus action, else "form 3"), method, action, `novalidate`, its fields, hidden inputs as `name=value`, the count of submit controls, the list of controls | fail |
| Handlers | inline `onClick=`, `onclick=`, `@click`, `v-on:`, `on:click` attributes with their text squashed | fail |
| Test hooks | `data-testid`, `data-test`, `data-cy`, `data-qa`, and tracking hooks `data-track*`, `data-analytics*`, `data-event*`, `data-gtm*` | fail |
| Scripts | every `<script src>`, query string removed | fail |
| Selectors scripts query | string literals passed to `getElementById`, `querySelector(All)`, `closest`, `matches`; which of them still match the markup | fail when a script still queries what the page no longer has |
| Ids | every `id` | warn |
| Headings | `h1`-`h4` text, lower-cased, emoji removed | warn |
| Figures | prices, percentages, "N+" counts, thousands, clock times, years, durations with units, phone numbers | warn |
| Images | file names | warn |
| Size | control count and word count per rendered page | warn when words fall below 60% of before on a page that had over 80 |

Without a linter, produce the same lists with `rg -o --no-filename` over the target and keep them in a file to diff after: links `'(href|to|action)="[^"#][^"]*"'`; fields `'name="[^"]+"'`; handlers `'\bon[A-Z]\w*=\{?[^ >]*'`; hooks `'data-(testid|test|cy|qa)="[^"]+"'`; scripts `'<script[^>]*src="[^"]+"'`; script-queried selectors `"querySelector(All)?\(['\"][^'\"]+"`. Add the findings by floor item and screenshots at the shipped sizes (320-390, 768, 1280 x 800, 1440, 1920) with the real copy.

## 2. After: grade the diff

Sweep against the record. Anything the page had and no longer has is a **fail** (link, form or one of its attributes, field, hidden input, submit control, handler, test hook, script, a selector a script still queries) or a **warning** (heading, figure, image, id, a large drop in words). Fails bind like the floor: restore the item or put it on the record. Also fail: a script that hides elements with the `hidden` attribute while no rule pins `[hidden] { display: none !important; }`, because any display rule re-shows them. Say plainly what was not compared (pages not rendered, files not read) rather than reporting a clean diff. Run the project's own type check, build and tests; a redesign that breaks one is not finished, and no test is edited to make it pass.

## 3. Putting a loss on the record

| Loss | One line (in the hand-off, or a comment at the top of the stylesheet) | Valid when |
|---|---|---|
| A thing is gone on purpose | `dropped <item>, <item>: <the owner's reason>` | the reason is at least 12 characters and says why; a bare "cleanup" does not count |
| A line was reworded | `reworded "<old>" to "<new>": <the rule that named it>` | a copy rule named the old line, never taste |
| A line a copy rule cuts whole | `dropped "<the line>": <the rule>` | same |
| The owner says keep every word | `copy: verbatim` | the copy gates (cliche and buzzword copy, screen budget, the echo) report as notes, nothing is reworded |

An item matches a record entry by exact text (case-insensitive) or, for tokens of four characters or more, by containing it. Recorded losses appear in the tally as "dropped on record" so the count of kept items is honest: "links 12/14 (2 dropped on record)". Terms, disclaimers and consent text are never reworded. An eyebrow is never just deleted: where its heading is figurative, the plain label becomes the heading.

## 4. Depth decides what becomes a note

| Depth | Layout gates reported as notes, not fixed | Also notes |
|---|---|---|
| Polish | the structural set: hero shape (G6b), page shape (G8), section rhythm (G9), composition repeat (G32), chrome (G42), hero fit and dead band (G44a, G44c, G79), screen budget (G58), thin sections (G77) | spacing and scale: off-scale spacing (G24b), section gaps (G59), small section heads (G78) |
| Restyle | the same structural set | none beyond it |
| Full | only the screen budget (G58): the words are the owner's and only a copy rule may cut one | none |
| App screens | these gates do not run | the hand-off's layout row comes from the read and the review |

Notes are printed with the depth that would settle them; they are not rebuilt. A depth that finds the concept wrong says so and recommends the full run: it never smuggles one in. A theme's own composition rules yield to a kept layout; the theme lends its system and every page takes one set of dials. Gate meanings: [gates-extended.md](gates-extended.md).

## 5. Reviews, pages and the comparison page

- **More than one page:** lock the system once ([product-and-design-context-files.md](product-and-design-context-files.md) section 6); pages share theme, type and accent and differ only in shape; one stylesheet for several pages lists the hero posture per route. Past three pages give each page its own agent where the harness has them, with the design file, the page's files and this file.
- **The fresh-context review** also receives the before screenshots and answers what the old page did better. A polish hands it only the full pages at 1440, before and after, and takes at most five findings. A plain defect (a misalignment, a broken glyph, a label that lies) is fixed at any depth; a finding that asks for a new composition joins the layout notes; one that asks for content the page never had goes to the owner.
- **Comparison page:** one static page, one section per page, each with before and after screenshots side by side at the same size: the first screen at 1440, the whole page at 1440, the whole page on a phone. Put the kept and floor tallies in its note and give the owner its path. Keep it out of version control with the other screenshots.

## 6. Hand-off

```
Redesign: full, 3 pages
Before:   floor failures N, reflexes N
After:    floor failures 0, reflexes waived N (item, source)
Kept:     14/14 links, 5/5 fields, 9/9 handlers, 11/11 headings, every figure
Changed:  the system and the composition
Dropped:  none, or each item with the owner's reason
Layout:   (when it stayed) the findings only a full redesign would settle
Yours:    claims kept as found (to verify), lines reworded (listed before and after)
Compare:  before and after screenshots side by side
```
