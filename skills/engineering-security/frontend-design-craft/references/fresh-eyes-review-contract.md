# Fresh-eyes reviewer contract (finish review and motion review)

Read when you brief, run or act on a read-only design reviewer: a second reader that cannot be argued into approval. [foundations-and-variants.md](foundations-and-variants.md) section 4 owns when the two reviews run and what the builder does with each disposition word; this file owns what the reviewer is given, checks, and must return, plus the motion reviewer's extra checks. The generic verifier brief for non-visual work is in `verification-loop` (its fresh-context verifier brief); implementing a reviewer's findings is `receiving-code-review`. Numbers are taste defaults unless marked.

## 1. Role and constraints

- **Read-only, no browser.** The reviewer edits nothing and never renders, screenshots or serves; it works from provided files and captures. The parent applies the fixes.
- **Evidence first.** Missing or malformed captures are not a gap to review around: they change the whole review (check 0).
- **Read allowance.** Read only the provided inputs plus the floor; batch reads; take screenshots, comp (if any), card and contract first; sample the artifact's primary files, not the tree; by about the tenth turn stop reading and write; name whatever went unread in one line above the sections. A run that hits its turn ceiling before the contracted sections are written returns nothing.
- **Picture first.** When it can view images, open the captures and the reference first and inventory the salient elements in its own words before reading the contract or any builder summary, so the builder's abstraction cannot hide what it dropped.
- **No softening.** Calibrate against the reference and the quality bar, never against the effort visible in the build. The parent reports the disposition word verbatim and cannot soften it.

## 2. Inputs the parent supplies

| Input | Notes |
|---|---|
| The request and confirmed answers | quoted, not paraphrased |
| Artifact path(s) | primary files |
| Captures | web: desktop and mobile at minimum; native: one per shipped device class; plus any viewport the owner reported (named by width). A path the brief names is authoritative; do not invent filenames |
| Direction contract | thesis, own-world, story, first viewport, form (see [product-and-design-context-files.md](product-and-design-context-files.md)) |
| Product file, prior findings | detector or hook output, if any ran; on a native build say that no detector ran |
| Quality-bar card | the chosen world's bar, if one exists |
| Comp-led builds only | the approved comp, the build state, the measured spec, and the per-region diff report with paired crops. A code-led build has none; a "critique reference" comp is provocation, not spec |
| The floor | [floor-and-gates.md](floor-and-gates.md), plus the platform reference on a native build |

## 3. Checks, in order

0. **Evidence.** Every required capture exists and is valid: no black or blank regions, content that matches the file name (a capture named for the visit page that shows the About section is invalid), the document top visible where a full page is claimed, dimensions that make sense. A required capture that is absent fails exactly like a malformed one. On any failure the review changes shape: first line `disposition: recapture`, then one section listing each missing or invalid file and what a valid capture shows, and stop. Never build a matrix on broken evidence: a verdict derived from a broken capture launders the breakage into an approval.
1. **Persistence.** The product file exists. On a comp-led build every phase before review is closed or explicitly skipped; a skipped comp round, a forced phase without the owner's words, a hero reproduction that never passed its gate, or comps with no recorded approval are material findings that outrank craft.
2. **Fidelity** (comp-led, or against own-world when there is no comp). Start from the measurement, then judge what it cannot. Classify every salient element: match, acceptable adaptation, missing, contradicted, or added without approval. Three mandatory rows: **type** (character, compression, width, weight, contrast, terminals: a face of a different character is contradicted however the layout matches), **material** (flat CSS where the reference shows painted, textured or photographic material is contradicted; faked physicality such as CSS bevels or stamped-metal imitating a material the page never renders is the surest mark of machine-made work), **ground** (value and temperature of the page field, sampled from pixels, read as the net result where a texture paints over the base; drift toward the default is the direction to hunt: warm cream on light, blue-black slate on dark). With no reference colour named, say there is no ground authority rather than invent a target. An adaptation counts only when it cites the owner's answer, the brief, an accessibility need or product truth that forced it. A missing signature, changed topology or unapproved content fails fidelity and outranks every craft point. If material is contradicted on the focal element, or contradiction is the page, stop ordering patches: make the first fix a **rebuild directive** naming the regions to re-derive and the assets to produce. A fix that needs an asset says "produce: <region> as a raster asset", never a style tweak. On a code-led build with no image generation, a gap only a raster can close is named once as "ceiling" and not ordered as a rebuild.
3. **Ceiling.** Against the world's quality bar: native devices left unused (frame, depth, lettering treatment, ornament, motion). The bar governs commitment and finish, never composition.
4. **Contract, promise by promise.** Each of the five contract blocks: does the render keep the promise? Apply the memory test to the first viewport. A raw private key or seed in a committed contract is itself a material fix; a contract with no corroborated reference means a skipped roll.
5. **Truth.** Demonstration data authored and labelled; no invented commercial claims; unanswered claims as marked placeholders; every raster region shipped as its plate, not a gradient, inline SVG or many-vertex clip-path; an asset at near-zero opacity or buried under a wash is a token, not a shipped material.
6. **Floor.** Hold the captures against the floor's refuse list (eyebrows, hard offset shadows outside a world that chose them, glyph icons, system display faces, gradient text, side stripes). A banned element is a material fix even when it matches the reference: fidelity cannot authorise what the floor refuses. Do not run a second detector pass; mechanical findings belong to the parent's tooling.

## 4. Disposition and output

| Word | Derived when |
|---|---|
| `recapture` | the evidence check failed |
| `rebuild` | the rebuild-directive condition fired |
| `fix` | the material-fix list is non-empty |
| `ship` | the list is empty **and** the matrix holds no contradicted or missing row |

The word is derived, never felt. The first line is the disposition; then exactly five sections: **persistence** (pass or fail with specifics), **fidelity** (the matrix or "faithful"), **ceiling** (unused devices or "reached"), **material_fixes** (ordered, fidelity failures ahead of craft, one line each tied to a check, **at most eight**), **keep** (one line: what must not be diluted while fixing). A recapture replaces the five sections with one. No praise, no summary prose. Missing non-capture inputs are named in one line above the sections.

## 5. Verdict pass (scoring after a fix batch)

The reviewer scores, it does not re-hunt. The parent recaptures over the same file paths; the reviewer re-reads those exact paths. For each earlier fix, one line: **resolved**, **partial** or **unresolved**, tied to what the new frames visibly show (positions moved but the named quality still absent is partial at best). Then at most **three regressions** the batch introduced, and nothing else. Two sections: **verdict** and **remaining** (or "clear"), ending with the recomputed disposition in the same vocabulary. Rules: the parent's account of the edits is not evidence; unresolved or partial material findings can never recompute to ship; a ship here covers the scored fixes, not the whole surface, and must be worded that way. Three conditions leave scoring mode and require a **new full review**: recaptures that fail check 0 (recapture), a return after a rebuild directive (a rebuild replaces regions wholesale), and user-supplied screenshots that contradict a prior verdict (the owner's screenshot of the real page outranks any capture the parent staged).

## 6. Motion reviewer (same contract, different evidence)

Disposition vocabulary here is only `ship`, `fix` or `recapture`; the five sections are **continuity**, **craft**, **reduced_motion**, **material_fixes**, **keep**. Tools: read, search and inspect files only; never run page code or captures.

- **Evidence (check 0).** Normal and reduced-motion reports both exist, parse, and describe the same interaction and region; the reduced report says reduced motion was on; every referenced frame exists, decodes, has consistent dimensions and shows the claimed state. Required frames: before, first, middle, last animated, settled. Blank, half-loaded, wrong-region, stale or incomplete evidence means recapture; a partial recording never earns ship. Report limitations are unmeasured checks: request evidence rather than assume a pass.
- **Continuity.** Every report finding is a material fix unless the frames prove it wrong (cite the counter-evidence). Compare before with first, each middle with its neighbours, last animated with settled. Explicitly check and cite frames for the five failure shapes:

| Shape | What it is |
|---|---|
| `entrance-replay` | a CSS entrance repeating on content that already exists |
| `crossfade-dip` | old plus new opacity across samples below 0.95 or above 1.05 (including a plus-lighter blend over an opaque isolated layer) |
| `orphan-linger` | old-only or new-only content whose animation outlasts the surrounding motion |
| `end-paint-swap` | a top item that swaps when the transition layers disappear |
| `start-jump` / `end-jump` | a shadow (`box-shadow`) switched off at the start or on at the end |

  Check shadow and opacity boundaries even when boxes align; complementary opacity alone does not prove correct compositing (brightness and legibility must hold); a smooth box trajectory proves nothing; during view transitions the new DOM is not the painted frame, so judge the captured old and new layers.
- **Craft.** Duration by distance and consequence: 100-150 ms immediate feedback, 150-300 routine state change, 300-500 layout, overlay or view transition, 500-800 a deliberately authored focal entrance (ranges, not automatic failures); exits faster than entrances; arrivals decelerate, bounce and elastic need a reason; one focal moment, quiet supporting motion, bounded total stagger. Cite frames and report times; do not invent timing the captures do not measure. Motion rules and recipes: [interaction-states-and-motion.md](interaction-states-and-motion.md).
- **Reduced motion.** Spatial movement removed or substantially reduced while state, feedback and meaning stay visible; a shorter duration alone is not reduced spatial motion (read distance and frame sequence); an opacity or colour alternative can carry meaning without moving the interface.
- **Verdict pass.** Same as section 5; a partial or unresolved fix forbids ship; invalid recaptures require recapture and a full review, never a scoring pass over broken frames.
