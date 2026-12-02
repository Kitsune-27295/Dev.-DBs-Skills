# Refinement passes: one axis each

Read when the ask is one narrow change to an existing surface ("bolder", "quieter", "simpler", "better type", "fix the layout", "add colour", "more personality", "clearer copy", "onboarding", "make it mobile", "faster", "animate"). A pass changes **one axis** and preserves everything else. The short table of eight passes in [critique-and-polish.md](critique-and-polish.md) section 4 is the index; this file adds the method, numbers and stop rule of each pass, plus delight, overdrive, onboard, adapt and optimize. Polish and harden are in that file too. Numbers are **taste defaults** unless marked.

## 0. Rules for every pass

1. **State the axis and what stays untouched before editing.** If the target is not named, ask which part and what must stay.
2. **Scope is sovereign.** Touch only the named target; do not restyle neighbours, migrate the page to a new idea, or add colours, fonts, radii, shadows or primitives the surface does not already own. If the existing system genuinely cannot express the direction, ask, naming the exact addition and the job it would do.
3. **Preserve:** identity, behaviour, copy, claims, anything that drives an action. Ask before replacing factual copy or adding claims. If the concept itself is wrong, say so and recommend a redesign.
4. **Mode shapes the pass:** on Persuade and Experience, drama may be reduced but the point of view stays; on Operate and Read, a pass mostly removes noise, protects scanability and consistency, and lets the tool disappear into the task. Native apps follow [native-platforms.md](native-platforms.md).
5. **Where two independent looks are possible** (typography, layout), make the judgment pass first and the mechanical scan second, then synthesize; a clean scan is a floor, not proof of good type or layout. Answer every verification item with a file, selector, computed value or capture, never a bare "yes".
6. **Stop rule:** stop when the one decisive change reads clearly and the verification list is green; then hand to a polish pass. A pass that keeps finding things to touch has become a redesign: say so and stop.

| Pass | Moves | Preserve | Stop when |
|---|---|---|---|
| Bolder | one part up to the conviction the rest already implies | system, neighbours, claims | the target is a peak in the scroll and the page is still one brand |
| Quieter | lower intensity: saturation, weight, motion, density | point of view, hierarchy, affordances | calmer and still distinctive |
| Distill | remove what does not earn its place | function, needed information, accessibility | task is faster, hierarchy clearer, nothing needed lost |
| Colorize | strategic colour by role | brand and semantic colours | attention lands on the right action or state |
| Typeset | hierarchy, pairing, scale, measure, delivery | identity faces, copy | roles recognisable without reading |
| Layout | grouping, rhythm, reading order, density | visual world, content | squint test passes at every size |
| Delight | one earned moment of character | task speed, claims, accessibility | neighbour could not reuse it, charm survives repetition |
| Overdrive | technical ambition on one feature | what the product does | proposed, chosen, smooth on mid-range devices |
| Clarify | words: labels, errors, empty states | facts, terms, legal meaning | readable without product knowledge |
| Onboard | first-run path to first value | the product, optional skip | user reaches the "aha" faster |
| Adapt | rethink for another context | information architecture | feels native to each context |
| Optimize | fix the measured bottleneck | function, accessibility | metrics moved, no regression |
| Animate | one authored motion, supporting feedback | content visibility, reduced-motion path | removal would lose meaning |

## 1. Bolder

"Bolder" is amplification of something that exists, almost always scoped to one part. The reflex answer (more effects) is the opposite of bold: reject it first. (If a direction choice is open, the word belongs to that choice, not to this pass.)

- **Why it reads flat:** the section quietly opts out of the system's own strongest moves (display type at full strength, structural devices that carry meaning, the signature motif, density and pacing). Look at what the neighbours do that this does not.
- **Amplify what the system owns:** reuse its motif and type scale at full strength; the bolder version looks more like the same brand, not less. Keep content true; ask for real evidence if the direction needs it and it is absent.
- **Commit, then clarify:** one decisive move made completely, then quiet everything around it so it is legible; if every element got louder, the section got flatter. Give the target its own rhythm (a shift in density or pace), not just more of the same.
- **Skeleton test:** strip the copy and read the bare structure; if the idea only works once words return, the boldness is in text size, not design. A placeholder for an image names a job, an anchor and a piece of evidence, not a cue for a decorative photo.
- **Before finishing:** everything outside the target unchanged; no new colour, font or primitive; the section's actions still work the same.

## 2. Quieter

Restraint needs precision; generic quiet (grey text on white, one sans at uniform weight, a grid of identical cards) is not it.

- **Assess intensity sources:** saturation, contrast extremes, heavy weights competing, motion excess, decoration, scale (everything large and loud). Identify what works and the core message before cutting.
- **Colour:** saturation toward about 70-85% of current; fewer colours; neutrals dominate and colour is a roughly ten-percent accent; gentler contrast except where it matters; tinted greys, never neutral grey on a coloured surface (use a darker shade of that colour).
- **Weight:** 900 to 600 and 700 to 500; hierarchy from weight, size and space rather than colour and boldness; more air; thinner or fainter or removed borders.
- **Simplify:** drop gradients, shadows, patterns and textures that serve nothing; reduce radius extremes; flatten layering; remove blur, glow and stacked shadows.
- **Motion:** distances of 10-20 px instead of 40; gentler ease-out; remove decorative animation; replace dramatic effects with gentle feedback; never bounce or elastic.
- **Composition:** smaller scale jumps; rogue elements back to the grid; even spacing.
- **Avoid:** same size and weight everywhere (hierarchy still matters), removing all colour (quiet is not grayscale), removing personality, sacrificing affordances, making everything small and light (keep some anchors). **Verify:** still functional, still distinctive, better for long reading, restrained rather than absent.

## 3. Distill

Strip to essence; simplicity removes obstacles between users and goals, not features. Find the one primary user goal; ask what is necessary versus nice, what can be hidden or combined, what the 20% is that delivers 80%. Expect to say no to good ideas.

- **Information:** remove secondary actions and redundant information; progressive disclosure behind clear entry points; combine related actions; one primary action, few secondary, the rest tertiary or hidden; say it once.
- **Visual:** one or two decorative or brand colours plus neutrals (keep semantic colours, each with a non-colour cue); one family, three or four sizes, two or three weights; remove decoration that serves no hierarchy; flatten nesting and never nest cards; no card where spacing and alignment do the job; one spacing scale.
- **Layout:** linear flow over complex grids; secondary content inline instead of a sidebar; one alignment, left or centre; generous space.
- **Interaction:** fewer choices and a clear next action; smart defaults; inline actions instead of modal flows; can the flow lose a step?
- **Content:** cut filler not meaning; active voice ("Save changes", not "Changes will be saved"); plain language; scannable structure; no heading that restates its intro.
- **Code:** remove dead CSS and orphaned components; flatten trees; merge similar styles; cap variants (12 variations versus 3 that cover 90%).
- **Avoid:** removing necessary function or accessibility, mystery mistaken for minimalism, removing information needed to decide, flattening hierarchy, oversimplifying a genuinely complex domain. **Document what you removed** and consider alternative access points; agree a removal list before cutting product copy.

## 4. Colorize

See the colour-system method in [responsive-dark-and-dataviz.md](responsive-dark-and-dataviz.md) section 2. The pass: audit first (brand commitments, roles, where grey hides state, contrast failures, colour-only meaning), name the strategy, build roles (surfaces, text, action and focus, borders, semantic states, data), apply at system scale (the strongest colour owns a deliberate region; the primary action keeps its colour; decoration with no relation to hierarchy, state, content or world is not a strategy), and verify (every colour has a stable role, attention lands on the intended action, both themes composed rather than inverted, contrast and non-colour cues in every state). On Persuade and Experience colour may carry the voice and own large regions; on Operate and Read it encodes action, selection, status, wayfinding and reading hierarchy, and rarity gives an accent its force. Contrast floors (standards): body 4.5:1, large text, controls, icons and focus 3:1.

## 5. Typeset

Improve type inside the established identity; replacing the faces creates a new identity and is a redesign.

- **Assessment questions** (answer each with a file, selector or computed value): which faces, weights and roles are established, and is every family necessary? can heading, body, label, metadata and data roles be told apart at a glance, or are adjacent sizes too close? is there a deliberate role scale or arbitrary values, and do repeated roles stay identical across screens and states? measure 45-75 characters, leading and tracking tuned to this face, width, language and surface? stress cases (long headings, localisation expansion, zoom, narrow containers, missing weights, fallback)? delivery (only used assets loaded, fallback metrics, no invisible text or disruptive reflow)?
- **Set the system first:** the roles the interface needs, the contrast between them, measure and density, which faces and weights are authoritative, constraints. Fewest roles and families that make the hierarchy unmistakable; name roles by purpose, not value; combine size, weight, space and tone, never size alone.
- **Apply:** body 1rem/16 px floor on the web; prose 45-75ch with leading inversely tuned to measure; light-on-dark compensates on three axes (slightly more line height, a touch more tracking, one weight step); tabular, code and label features where content benefits; load only used weights with metric-compatible fallbacks; preserve browser zoom, user font settings, Dynamic Type and platform scaling; paragraph spacing or first-line indent, not both. Marketing display may respond to space; dense product and reading surfaces stay spatially predictable. Do not introduce a second family without a role only it can perform.
- **Line breaks:** balance headings and short centred blocks and "pretty"-wrap body copy (both progressive); in a column too narrow for either, edit the copy; hand-break a heading only between phrases and check it at every width (a hard break that lands mid-line on a phone is worse than the default); an uneven break may be deliberate (one word for weight, a poster line, a pull quote) if rare and stated.
- **Optical alignment:** trimming a label to cap height must be applied to the text element (wrap the label in its own block), not the flex container; set the fallback face's size adjustment from the cap-height ratio; judge the rendered label, because centred caps are not a centred word.
- **Verify** roles recognisable without reading the copy, comfortable long text across widths and languages, type belongs to the product, no reflow or invisible text, zoom and scaling usable, a final scan with no unexplained findings.

## 6. Layout

Layout turns product priority into reading order, grouping, rhythm and usable space; diagnose the structural problem before moving boxes, and keep the visual world.

- **Assess with evidence:** squint test (blurred, can you still name the primary, secondary and major groups in order?); grouping (proximity before containers; are boxes compensating for weak proximity?); rhythm (tight and generous intervals, or one spacing value repeated until everything weighs the same?); structure (does topology match content and task? are repeated cards genuinely equivalent or a framework default?); density against use frequency, decision complexity and mode; adaptation at narrow, intermediate, wide, zoomed and localised states (does DOM and focus order still match visual order?); extremes (long content, empty, overlays, sticky elements, safe areas, small targets).
- **Set a spatial thesis:** the primary path, what belongs together, what leads and supports, the density and rhythm, how structure changes across container, viewport, input and content extremes. Choose the simplest model that expresses it.
- **Apply:** group by meaning; rhythm from contrast between tight and generous; a documented spacing scale (a 4-unit base gives the middle steps an 8-only scale misses); hierarchy follows product priority, not framework defaults; responsive behaviour is structural (reorder, collapse, reflow, reveal); container-aware components when one component lives in several contexts; sibling rhythm via `gap`; usable touch targets even when marks are small; depth only to clarify state or hierarchy; optical corrections only after inspecting the render. Variation is not a goal: repetition supports recognition, so break it only when content or priority changes. Keyboard, touch and assistive order agree with visual order.

## 7. Delight, overdrive

See [interaction-states-and-motion.md](interaction-states-and-motion.md) section 8 (find the earned moment, one thesis, protect the experience; overdrive proposes two or three directions with trade-offs and waits for a pick). Stop rule for delight: it must be specific enough that a neighbour could not reuse it unchanged, and the interface must stay fast and obvious without it; for overdrive: the removal test (does anyone notice it gone) and the device test.

## 8. Clarify

Rewrite unclear interface text so users understand what happened, what matters and what to do next, preserving facts, terminology and voice. Read the whole interaction path, not isolated strings.

- **Audit:** ambiguous nouns and verbs, internal jargon, vague outcomes, missing consequences or recovery or timing, inconsistent terms and capitalisation, redundant headings and helpers, text that breaks at real widths or in translation, tone that ignores stress or risk. Ask before changing factual claims, legal meaning or a possibly domain-specific term.
- **Per state decide:** the one fact needed now; the next available action; supporting context that changes the decision; the right tone. Say each idea once.
- **By function:** actions name a specific verb and object and the outcome, not the gesture; destructive actions name the object and consequence, prefer undo, and when confirming name the action on both message and button (never Yes, No, OK, Submit). Forms use persistent labels, state format and eligibility before submission, explain why only when not obvious, and validation says what to fix without blame, near the field and announced. An actionable error answers what failed, why (when known and useful), and how to recover; never expose internal codes as the main message or promise a cause the system cannot know; no jokes about money, privacy, deletion or blocked work. Loading names the real operation and shows determinate progress when available; never invent progress. Empty states distinguish first use, no results, filters, permissions and failure and give the next action. Success confirms the outcome briefly. Helper text answers an implicit question; link text makes sense out of context; icon-only controls get accessible names.
- **Localisation and access:** complete translatable messages, not concatenated fragments; structured variables so translators can reorder; room for expansion; alt text conveys the image's information (empty alt when decorative); screen-reader names match visible labels; never rely on punctuation, colour or an icon alone. Keep a short glossary when inconsistency spans the product. Verify comprehension without hidden product knowledge, actionability at errors, consistent terms, scanability at 200% zoom, long names, plurals and dynamic values.

## 9. Onboard

Onboarding's job is first value, not teaching everything. Define the "aha" moment, the users' experience level, motivation and time commitment, and how success is known (completion, time to value).

- **Principles:** show, do not tell (working examples, real functionality, one thing at a time); optional where possible (skip, "I'll explore on my own", never blocking access); time to value (front-load the 20% that delivers 80%); context over ceremony (teach a feature when it is needed; empty states are onboarding); do not patronise.
- **Initial flow:** a welcome with the value proposition, what they will accomplish, an honest time estimate and a skip; minimal account setup with smart defaults and a reason for each ask; one to three core concepts with progress ("step 1 of 3"); a first success on something real, with pre-filled examples or templates and a modest celebration.
- **Discovery:** empty states carry five parts (what will appear, why it matters, how to start, visual interest, contextual help; a user-cleared state and a no-results state need fewer); contextual tooltips at the first moment of relevance, dismissible, optional "learn more"; announcements that show what is new and let users try it; progressive unlocking of complexity.
- **Guided tours** for complex or newly changed interfaces: three to seven short steps, free clicking, a skip, replayable from help, workflow-focused ("Create a project", not "This is the project button"), with sample data so actions work. **Interactive tutorials** for high-stakes or unfamiliar tasks: a sandbox with sample data, a clear objective, validation, a graduation moment. **In-product help:** contextual links, a shortcut reference, a searchable help centre, shortcut hints beside controls.

## 10. Adapt and optimize

- **Adapt:** target contexts and strategies are in [responsive-dark-and-dataviz.md](responsive-dark-and-dataviz.md) section 1 and [native-platforms.md](native-platforms.md). Stop rule: it feels native to each context, core function is not hidden, information architecture is the same across contexts, and custom gestures were exercised.
- **Optimize:** measure first (Core Web Vitals: LCP under 2.5 s, INP under 200 ms, CLS under 0.1; load time; bundle; runtime frame rate; request count), identify who is affected and why, fix the biggest bottleneck, and measure again. Levers: responsive modern-format images sized to display and lazy below the fold (never lazy above it); split and tree-shake the bundle and lazy-load non-critical code; remove unused CSS and inline critical CSS; subset fonts, a swap display and preload the critical face; defer non-critical scripts; batch layout reads then writes; contain independent regions and use content-visibility or virtual lists for long lists; prefer `transform` and `opacity` for movement but allow blur, masks and shadows when bounded and smooth; will-change only for known expensive operations; observers over scroll handlers; cache, compress and paginate; adaptive loading on slow connections. Never optimise without a measurement, sacrifice accessibility, lazy-load above-the-fold content or use will-change everywhere. Verify before and after on low-end devices and throttled networks, with no regression and with perceived speed. Deeper work: `application-performance`.

## 11. Animate

Method and numbers are in [interaction-states-and-motion.md](interaction-states-and-motion.md) section 5: find the job, write a thesis, choose material by meaning, time by consequence, hover moves a child, reduced motion means fewer and gentler. Stop rule: removing the animation would lose meaning or authored character, not merely decoration.
