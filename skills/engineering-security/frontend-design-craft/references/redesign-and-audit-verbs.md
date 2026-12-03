# Redesign and audit verbs

Read when asked to redesign an existing page or site, to "audit" it, or to critique with more depth than the base scoring. The base critique scoring, polish and harden lists are in [critique-and-polish.md](critique-and-polish.md); this file adds the redesign procedure, a technical audit report, personas and cognitive-load detail, and re-run handling. Thresholds are **taste defaults** unless marked as a standard.

## 1. Redesign: the build whose material is the page that exists

A redesign request means "new look". The target is the owner's own code (a file, folder or route on a running server). A live URL with no source behind it can only be audited. A restyle, new colours, a polish or a small edit that does not say "redesign" is done as asked inside the project's own system.

**What it keeps**
- **The content:** every fact, claim, name, price, date and quote. Figures, quotes and logos already there are the owner's material: carry them over as found and list them in the hand-off to verify (including one you doubt, such as a trend nobody measured). Add nothing: no action, section, claim or picture the page did not have, beyond what the owner hands over and what a floor item requires (a pause on a loop, a focus ring).
- **The wiring:** every link, form, field, handler, route, id and test hook; every script, data call and analytics call. Edit markup inside the component that owns it. Never move logic, rename a prop, or drop a `name`, `id`, `key`, `type`, `href` or test attribute that a script or test reads. A prop the floor empties (an emoji passed as an icon) may go, named in the hand-off. A state the screen has no logic for (failed load, undo) is listed for the owner, never built.
- **The files:** no file deleted, no route removed, no component tree replaced without a file-level plan the owner approved; no test edited to make the redesign pass. Start from a clean working tree so the redesign is one readable, revertible diff (ask the owner to commit or stash; never do it for them). The stylesheet is the redesign's to edit.
- **The brand, when there is one.** A brand is chosen: a logo, colour or face the project names (brand file, named tokens, a font file of its own) or the owner states. It stays at every depth, its values read from the project's files, never from memory. A framework default or a look the floor names (a purple-to-blue gradient, a stock display face, a stock swatch) is not a brand: restyle or replace it, and say so in case it was.
- **The words,** unless a floor rule names them. Wording that fails a copy rule is tightened from facts already on the page and every changed line is listed before and after. An eyebrow is never just deleted: where its heading is figurative, the plain label becomes the heading ("Opening hours" over "When to find us" becomes "Opening hours"). Terms, disclaimers and consent text are never reworded. If the owner says keep every word, copy rules report as notes.

**Depth** (the default verb is full; a lighter depth only when the same request says so):

| Depth | Stays | Changes | Say when |
|---|---|---|---|
| **Full** | content and wiring | the system and the composition: shape, hero, section objects, chrome | the verb itself |
| **Restyle** | the layout | the system: colour, type, radius, shadow, motion, controls | "keep the layout", "reskin", "only colours and type" |
| **Polish** | system and layout | only what a floor rule names: tells, contrast, states, motion, tokens | "polish", "keep our look", "only fix what looks generated" |

Depths do not blend: a polish that finds the concept wrong says so and recommends a full run. Where the layout stays, structural findings (hero shape, section rhythm, page shape, chrome, screen budget, thin sections) print as notes with the depth that would settle them; they are not rebuilt. Full depth on an app screen recomposes inside the shell it has; routes, destinations and each component's logic stay and there is no hero stage.

**Procedure**
1. **Pre-flight and inventory:** list the pages in scope (route, file, page or app screen). In a framework project run the dev server and record against it; the empty shell of an HTML file proves nothing. An unstamped page has no genre: infer one and say so.
2. **Record the "before":** a list of findings by floor item, screenshots at the shipped sizes, and a record of every link, form, field, handler, test hook, script, selector a script queries, heading and figure. Look at the screenshots **before** reading the findings so a checker does not write the verdict, then give the read in four lines: what the page is for (audience, the one action); what works and stays (at least one thing); what reads as generated (worst tells); what is broken.
3. **The ask** (skip if the request answers it or nobody can answer): (a) what must stay, with "keep the layout" meaning restyle only; (b) what is wrong in the owner's words and the feeling wanted instead; (c) anything new to show (screenshots, photographs, numbers, a quote); or "go ahead".
4. **The plan,** shown before anything is deleted: depth and pages; the before read; what is kept; the files to edit, create and delete (delete: none unless approved); then the direction rows the depth reaches (theme at restyle and full; shape, chrome, hero, signature and sections at full only, with the existing page's own content as the inventory).
5. **Build:** polish fixes in place (single elements and tokens, never restructure). Restyle and full lay down the new tokens and base styles beside the project's stylesheet, then shared components and chrome, then pages most visited first, each swept before the next. More than one page: lock the system once ([product-and-design-context-files.md](product-and-design-context-files.md)); pages share theme, type and accent and differ only in shape. Past three pages, give each page to its own helper with the locked system and that page's files.
6. **After:** sweep against the record. Anything the page had and no longer has is a **failure** (link, form, field, handler, test hook, script, a selector a script still queries) or a **warning** (heading, figure, image, id): restore it, or put it on the record in one line (dropped item and the owner's reason, or reworded line and the rule that named it). Run the project's own checks (type check, build, tests): a redesign that breaks one is not finished. Ask the finish reviewer to answer "what did the old page do better?" Plain defects found are fixed at any depth; a finding that wants a new composition joins the layout findings; one that wants content the page never had goes to the owner.
7. **Hand-off block:**

```
Redesign: full, 3 pages
Before:   floor failures N, reflexes N
After:    floor failures 0, reflexes waived N (item, source)
Kept:     14/14 links, 5/5 fields, 9/9 handlers, 11/11 headings, every figure
Changed:  the system and the composition
Dropped:  none
Yours:    claims kept as found (to verify), lines reworded (listed below)
Compare:  before and after screenshots side by side
```

**Audit only:** stop after the "before" record and the four-line read. Report findings by tier with file and line, the lightest depth that settles them and what only a deeper depth would, and change nothing.

## 2. Technical audit report (report only)

A code-level audit of what is measurable, not a design critique, and not a conformance claim: formal WCAG triage and worst-case data stress are `frontend-design-craft`. Score each dimension 0-4 and fix nothing.

| # | Dimension | What to check | 0 | 4 |
|---|---|---|---|---|
| 1 | Accessibility | contrast; reduced-motion alternative that preserves state and hierarchy (a blanket near-zero-duration kill is a finding); missing roles, labels, states; focus indicators, tab order, traps; semantic headings and landmarks; alt text; form labels and error messaging | fails the basics | meets AA fully |
| 2 | Performance | layout thrash; casual layout-property animation; unbounded blur or shadow; unoptimised and unlazy images; will-change overuse; bundle and re-render waste | severe | fast and lean |
| 3 | Theming | hard-coded colours; broken dark mode; inconsistent or wrong tokens; values that do not update on theme change | none | full token system, dark works |
| 4 | Responsive | fixed widths; touch targets under 44 px (the WCAG 2.2 AA floor is 24 px with spacing exceptions); broken touch gestures; horizontal scroll; text scaling; missing breakpoints; on right-to-left pages, physical left/right properties (verify the rendered result before flagging), directional icons | desktop-only | fluid, gestures work |
| 5 | Implementation integrity | repeated shortcuts, design-system drift, misleading or decorative content, structure interchangeable with an unrelated product; verify each mechanical finding in context and name false positives | systemic drift | coherent and intentional |

**Report order:** score table with total out of 20 and band (18-20 excellent, 14-17 good, 10-13 acceptable, 6-9 poor, 0-5 critical); **the integrity verdict first** (pass or fail: does the implementation express a coherent product-specific system, with evidence); executive summary (score, counts by severity, top three to five issues, next steps); findings by severity P0-P3, each with location, category, impact, standard violated if any, recommendation and the refinement pass that fixes it; patterns and systemic issues ("hard-coded colours in 15+ components"); positive findings; recommended actions in priority order, ending with a polish pass if fixes were recommended. Keep P3s few; every finding explains its impact; verify before reporting; never everything P0. For desktop shells that embed a web view, audit the rendered window through a local debugging port kept on loopback, and say if the rendered check did not run.

**Native apps** swap two dimensions: accessibility becomes screen-reader labels, order, scaling and reduce-motion; theming becomes appearance and system colours; "responsive" becomes **adaptivity** (size classes, orientation, keyboard insets, multitasking, foldables); and the integrity verdict becomes **platform conformance** (does it read as a native app or a ported website: broken system gestures, inset violations, off-platform navigation, web-shaped controls, mixed icon sets). See [native-platforms.md](native-platforms.md).

## 3. Critique extras (beyond the base scoring)

- **Two independent assessments.** A judgment pass (specificity first, holistic design, cognitive load, emotional journey, heuristics, personas) is made **before** looking at mechanical evidence (floor greps, measured contrast, screenshots), because deterministic output anchors judgment. Synthesize afterwards, noting what each caught alone and any false positives. If you cannot separate them (one context), say so at the top of the report. On native apps the judgment pass runs alone.
- **Emotional journey:** peak-end (the peak moment and the ending matter most), emotional valleys, reassurance at high-stakes moments.
- **Specificity verdict goes first:** an unanchored judgment of coherence, structural sameness and category-interchangeable choices, then a short summary of mechanical findings.
- **Persona walk-throughs:** pick two or three by interface type and walk the primary action as each, listing red flags tied to named elements, never generic descriptions.

| Persona | Profile | Red flags to look for |
|---|---|---|
| Impatient power user | expert, hates hand-holding, will find shortcuts or leave | forced or unskippable onboarding; no keyboard path for primary actions; unskippable slow animation; one-at-a-time where batch is natural; redundant confirmation for low-risk actions |
| Confused first-timer | never used this kind of product, abandons rather than figures it out | icon-only nav; jargon; no visible help; ambiguous next step after an action; no confirmation that it worked |
| Accessibility-dependent user | screen reader, keyboard only, low vision, motor or cognitive differences | click-only interaction; missing focus indicator; meaning by colour alone; unlabeled fields or buttons; time limits with no extension; custom components that break screen-reader flow |
| Deliberate stress tester | pushes beyond the happy path | features that silently fail or give wrong results; errors exposing internals or leaving broken UI; empty states with no guidance; data lost on refresh; inconsistent similar interactions |
| Distracted mobile user | one-handed, interrupted, maybe slow connection | primary actions at the top (out of thumb reach); progress lost on tab switch; large typing where selection would do; heavy assets with no lazy loading; tiny or crowded targets |

Selection by interface: landing or marketing (first-timer, stress tester, mobile); dashboard or admin (power user, accessibility); checkout (mobile, stress tester, first-timer); onboarding (first-timer, mobile); data-heavy (power user, accessibility); form-heavy wizard (first-timer, accessibility, mobile). If the product record describes real users, derive one or two project-specific personas (profile, behaviours, red flags) from it; never invent audience details.
- **Cognitive load detail:** three kinds (intrinsic: the task, structure it; extraneous: bad design, eliminate it; germane: the effort that builds understanding). **Working-memory rule:** at most about four items to weigh at a decision point (5-7 pushes the boundary; 8 or more overloads). Practical caps: one primary action and one or two secondary, the rest in a menu; at most about five top-level nav items; documentation sidebars at most about four sibling choices per level before grouping; one reading path in long-form; one decision per screen on portfolio indexes. Eight named violations: wall of options, memory bridge (step 1 info needed at step 3), hidden navigation (no sense of place), jargon barrier, visual noise floor (equal weight everywhere), inconsistent pattern, multi-task demand (read, decide and navigate at once), context switch (hopping screens to gather one decision's facts).
- **Re-run handling:** open an earlier critique only after the new report is delivered; it never changes the new scores or findings. Check each earlier finding against the current state and mark it fixed, still open or changed, and state the score delta with the same maximum.
- **Close with questions tied to findings,** written **after** the full report and as the last thing in the message: priority direction (which issue category first), design intent (if the tone mismatches, was it intentional?), scope (top three, all, critical only) and constraints (anything off-limits). Two to four questions, each with two or three concrete options; skip only when the report has fewer than three priority issues or nobody can answer, and then say "questions skipped" and why.
- **A delegated or read-only run** (no helper, no write access, no one to ask) says so in the first line, runs the judgment pass inline, runs the mechanical pass over the sources and at each target viewport, saves nothing, and skips the questions.

## 4. Maintenance: stale context and drift

Three kinds of "out of date": **tool version** (not this skill's job), **schema drift** (an artefact written to an older format: unread fields, files in retired places; mechanical, usually repairable) and **truth drift** (the code moved on and the document no longer describes it; no file comparison settles this, and the right move is to hand the document's owner a specific gap, not a vague suspicion). Report contradictions exactly as found (a file the design document names is gone; a colour it declares is in none of the token files it names); do not repair drift as a side effect of a design task; a field the project marked deprecated is treated as absent from then on and the owner is offered its deletion; compact a long design document only with consent and keep the original beside it. See [product-and-design-context-files.md](product-and-design-context-files.md).
