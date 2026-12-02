# Interaction states, forms and motion

Read when building stateful controls, forms, overlays, microinteractions, reveals or scroll effects, or when asked to "animate" something. The mechanical motion rules (floor items 2-5) live in [floor-and-gates.md](floor-and-gates.md); this file owns the recipes. Durations, distances and counts are **taste defaults** unless marked.

## 1. The eight states

An interactive element missing one of these is not finished.

| State | When | Treatment |
|---|---|---|
| Default | at rest | base styling |
| Hover | pointer over, inside a hover-capable media query | one signal: a colour step, a 1 px lift or a border step; never on non-interactive elements |
| Focus | keyboard or programmatic | the ring, instant, never animated |
| Active | during press | a 1 px drop or one step darker |
| Disabled | not interactive | three channels together: reduced opacity (about 0.55), `not-allowed` cursor, and the native `disabled` attribute (or `aria-disabled` where it must stay focusable); say why when it sits near the user's attention |
| Loading | processing | inline progress; label stays readable; width does not jump |
| Error | failed | error colour on the border, the message, `aria-invalid`; never colour alone |
| Success | completed | the result itself, from the real answer; at most an icon from the page's set; no toast; no success state where no request was made |

**Focus ring:** 2 px outline in a focus token, 2 px offset (inset on inputs so it does not collide with a neighbour), 3:1 against both the element and the page, shown by `:focus-visible`, never removed without a replacement. **Hit targets:** 44 x 44 CSS px for anything a finger can reach; enlarge a small control with an invisible pseudo-element, not by changing its look. **Controls:** one filled primary a page, secondaries outlined or typographic, two button sizes at most; marketing controls 44-52 px, app controls 32-40 px with the 44 px hit area (48 on coarse pointers).

## 2. Forms and the field

- A visible label above every field; a placeholder shows a format, never an instruction and never the label. Required fields carry `aria-required` and a visible word. Right `type`, `inputmode`, `autocomplete`, a `name`, an explicit `type` on every `<button>`; paste never blocked; 16 px on mobile.
- **Validate on blur once touched, then on every input**, never on the first keystroke. The error replaces the helper in the same reserved line (`min-height: 1lh`): what broke, why, what to do, tied by `aria-describedby`, with `aria-invalid`. A failed submit focuses the first invalid field. Disable submit only while a request is in flight, never at rest.
- **The border never changes width.** State moves to background, border colour, outline or shadow; reserve a transparent outline at rest so the ring appears without a shift. Never transition border-width, padding or height; never animate the ring.
- Input height matches the button beside it; reserve about 24 px at the right edge for a clear button, error glyph or spinner so nothing reflows; label 4-8 px above, helper about 4 px below, quieter.
- **Field states:** default (1 px muted border that reaches 3:1, paper ground), hover (a paper step), focus (the ring; the border may deepen at the same width), disabled (three channels, placeholder dims), error (error border, message in the helper line, glyph at the right edge), success only after a real check and cleared on edit, loading (a small spinner at the right edge, field stays editable).
- **Native controls first:** textarea vertical resize with a minimum height; native select with a custom chevron on the wrapper; checkbox and radio native with `accent-color`; a switch is a checkbox with the same contract; range thumb with a 44 px hit area; file input via a styled label; a combobox keeps native keyboard and screen-reader behaviour (arrows cycle, Enter selects, Escape closes, `aria-expanded` mirrors the list).
- **A form with no endpoint yet** validates, posts nowhere, says plainly "Nothing was sent: this form is not connected yet", and never prints success. An empty endpoint attribute marks it for the hand-off.
- **Choice among a few:** radios stay in the flow (zero-size, not `position: absolute; top: 0`, which scrolls the page on every click); the label carries state and ring, in the body face, sentence case.

## 3. Overlays and transient UI

- **Modal:** a native `<dialog>` opened with `showModal()`, the page behind `inert`; close on Escape, backdrop click and a visible control; first focus to the first interactive element, not the close button; pin it with `position: fixed; inset: 0; margin: auto; max-height` so custom positioning cannot snap it to a corner. Backdrop fades and panel scales about 0.96 to 1 over 420 ms; closing runs at about 65% of that.
- **Menu and popover:** the platform popover mechanism (light dismiss, Escape, stacking) with anchor positioning that flips within about 16 px of an edge; never inside an `overflow: hidden` ancestor that would clip it; items may stagger about 30 ms when eight or fewer.
- **Tooltip:** hover delay 800-1000 ms, focus delay 0; stays while the pointer moves onto it and leaves on Escape.
- **Toast:** only for failures and for effects the page cannot show; one corner; 4-6 s dwell; pauses on hover and focus; an error toast carries one retry and does not leave on its own. A celebratory toast for something the user already sees is the tell.
- **Undo over confirm:** reversible actions run at once and offer Undo for 5-10 s; irreversible ones keep the confirm and may ask the user to type the name of the thing destroyed. Confirmation buttons name the action, never Yes, OK or Submit.
- **Loading and empty:** a skeleton where the content's shape is known (lists, cards, tables), a spinner only inside a button (shown after 150-300 ms and for at least 300 ms), "loading..." text past 2 s. An empty state is one line naming what is empty, one on why it matters, one action; distinguish first use, no results, filtered, no permission and failure; never a bare "No results".

## 4. Microinteraction recipes

Principles: motion has a job or is cut (ask what is lost if it is instant); silent success; optimism with rollback; reduced motion is a state, not an afterthought; keyboard first (every hover affordance has a focus equivalent); **three motion primitives at most per page** (a reveal, a hover signal, one functional loop). Durations: micro 120 ms (press, tick, colour), short 220 ms (hover, tooltip, menu), long 420 ms (modal, drawer, accordion, reveal); exits at 60-75% of the enter. Easing: ease-out for arrivals, ease-in for exits, ease-in-out for toggles; never the browser default `ease`, no bounce or overshoot on UI state; linear only for progress and scrub.

| Recipe | Rule |
|---|---|
| Button press | hover is one colour change; press is a 1 px drop released on pointer up; the ring never animates |
| Input focus | outline appears at once, inset; label stays above and never floats (a floating label is a placeholder in disguise) |
| Tab change | the indicator moves by `transform` (never `width`); outgoing panel fades first; a panel that changes height animates `grid-template-rows` 0fr to 1fr, never `height` |
| Number tick | real figures only; count from the previous value over 400-800 ms, formatted by `Intl.NumberFormat`; announce only the final value politely; reduced motion shows the final value at once |
| Copy to clipboard | the label swaps to "Copied" for about 2.5 s; no toast |
| Drag to reorder | handle on hover and focus; grab then grabbing; a 50% ghost and a 1 px accent drop line; snap over 220 ms, no spring; arrow keys reorder and a live region announces |
| Optimistic update | change the row at once, send behind it; success says nothing; failure rolls back over 220 ms and raises an error toast with "Try again" that stays until acted on |
| Search as you type | debounce about 250 ms; quiet busy signal on the field; matches in `<mark>`; announce the count once settled |
| Command palette | opens at once on the shortcut or `/`; input keeps focus; arrows move a highlight by `transform` (rows never move); Enter selects, Escape closes; rows may fade in on first open, never on filtering |
| Page-load reveal | one orchestrated entrance, stagger by DOM order, 0.4-0.8 s in all, once, via an intersection observer, content visible without it |

**Motion character** (declare one per system): still (nothing moves except state), severe (0.7-0.75x durations, snaps, no spring), brisk (0.85-0.9x, an instrument panel), calm (1.0-1.3x, gentlest ease-out). Most pages have too much motion; the static answer is usually right. A spring is legal only under a declared playful posture, on the primary control and one character moment.

## 5. Animate: the job, then the material

- **Find the job.** Motion earns its place by acknowledging an action, making a state or spatial relationship legible, preserving continuity across navigation or layout change, directing attention at a meaningful moment, or embodying the chosen world. Do not animate a static area merely because it exists.
- **Write a thesis first:** the one focal moment that deserves authorship (if any), the continuity changes that need explaining, the controls that need feedback, and the budget for expensive effects. A generic fade-and-rise, hover lift, parallax layer or scroll reveal is not a thesis.
- **Choose material by meaning:** continuity (shared-element morph, FLIP-style transform, view transition), focus and depth (bounded blur or shadow), reveal (mask, clip, controlled occlusion), energy (colour, gradient position, texture, shader where runtime allows), feedback (the smallest change that makes cause and result clear). One strong material idea beats stacked techniques. Transform and opacity are the reliable base, not the whole palette; avoid casually animating layout properties.
- **Timing by distance and consequence:** 100-150 ms immediate feedback; 150-300 routine state change; 300-500 layout, overlay or view transition; 500-800 a deliberately authored focal entrance. Exit faster than entrance. A confident arrival uses a strong exponential ease-out (for example `cubic-bezier(0.16, 1, 0.3, 1)`).
- **Hover moves a child, not the target.** The hovered element stays still and an inner layer carries the lift, otherwise it slides out from under a pointer near its edge and flickers. Optional previews wait for the pointer to settle by delaying only the hover-in transition.
- **Operate and Read** keep motion to feedback, state and continuity (150-250 ms) and never orchestrate a page load; **Persuade and Experience** prefer one rehearsed focal sequence over repeated section reveals.
- **Reduced motion means fewer and gentler, not none:** remove spatial movement (slides, parallax, scale) and keep opacity, colour and state changes that carry meaning; a blanket near-zero-duration kill erases useful feedback. Content stays visible by default so a failed script does not hide the page. Nonessential loops stop when hidden or off-screen; no sound without consent. Apply the will-change hint only during a known animation.
- **Verify** by capturing the motion once normally and once with reduced motion on the same interaction and region, and reading the frames (timing, easing, smoothness, final state); mark "not verified" if no capture was possible.

## 6. Scroll choreography: one earned pattern

The norm is none: a reveal-once is the page default. A scroll-linked pattern is the exception, used **once per page, on structure, never on body text**, when the content has a sequence worth pinning or scrubbing. It counts as one of the three motion primitives, never shares an element with the load entrance, and the static end-state is the base CSS: the choreography lives entirely inside a feature query for scroll timelines, a no-preference reduced-motion query and a minimum width (about 40rem). Declare the timeline range after the `animation` shorthand (the shorthand resets it). Scrubbing is the one place linear easing is right.

1. **Pinned chapter:** a tall track owns a named view timeline; a sticky pane's steps consume it in slices (a stuck element cannot drive its own view timeline).
2. **Scrub-linked headline:** one mid-page display head (never the hero head) wipes in with a clip-path as it enters; one element a page.
3. **Progress spine:** a 2 px rule scaled by the root scroll timeline; hidden under 40rem.
4. **Sticky diptych:** a split with one pane pinned below the sticky nav; the scrolling figures fade in on their own view timelines; stacks in flow under 60rem.

Where scroll timelines are unsupported the only fallback is the reveal-once (an intersection observer adding a class, never a scroll listener or a polyfill), hidden-at-rest only under a `.js` class.

## 7. Reveals and loops that survive failure

- **One reveal that survives no script:** hide only under a `.js` class added by a one-line inline script; the transition (opacity plus a small 8 px rise, 420 ms) runs once on intersection; under reduced motion the element shows its end state at once.
- **A loop that can pause:** anything moving past 5 s (marquee, ambient loop, looping video) holds still until script runs, stops off-screen and under reduced motion, pauses on hover and focus, and carries a visible pause control. Never parallax, custom cursors, cursor followers, a pulsing dot, a caret blinking past five beats, a carousel that auto-rotates without pausing, or an infinite loop other than a loader.
- **Skip link:** a first-focusable "Skip to content" link, offscreen until focused.

## 8. Delight and overdrive: earned, proposed, protected

- **Delight** is product character revealed through a useful interaction, a humane response or a considered detail, not generic whimsy. Find a moment that earns it (effort worth acknowledging, waiting that can inform, a first-use state that can orient, an error that needs empathy, a capability people may enjoy discovering), state one delight thesis in a sentence, and build the smallest system that delivers it. Match intensity to frequency and consequence (a routine save should simply feel certain); jokes never trivialise loss, money, privacy or blocked work; the flourish must not delay the task, add claims, play sound unasked, or become exhausting on the hundredth use. Test: a neighbouring product could not use it unchanged.
- **Overdrive** (technical ambition past convention, such as virtualised million-row tables, view-transition morphs, scroll-driven sequences, shaders) **proposes two or three directions with their trade-offs (support, cost, complexity) and waits for a pick before any code.** Fit it to the surface (a particle system on a portfolio is impressive, on a settings page embarrassing; instant optimistic saves on a settings page may be the extraordinary thing). Progressive enhancement is non-negotiable (feature-detect, with a good CSS-only fallback); target 60 fps, drop below 50 and simplify; initialise heavy resources near the viewport and pause off-screen work; test on mid-range devices. Do not use technical ambition to mask weak fundamentals, and never stack competing extraordinary moments. Verify with a wow test, a removal test (does anyone notice it gone), a device test and a context test.

Related: refinement passes in [refinement-passes.md](refinement-passes.md); performance of animation in `application-performance`.
