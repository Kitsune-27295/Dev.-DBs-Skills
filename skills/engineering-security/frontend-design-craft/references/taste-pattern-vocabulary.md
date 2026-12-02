# Interface effect vocabulary and a block spec template

Read when a brief names a showy pattern ("dock magnification", "Tinder swipe stack", "text scramble", "curtain reveal") and you need to know what it is, which dial band it belongs to and what it costs, or when you are writing a reusable block (hero, feature, pricing) and want a fixed spec shape. This is a **vocabulary, not a menu**: design the page the brief asks for first, then name what you built. Reaching into this list first collapses pages into the same showy effects. The page shapes and compositions are in [layout-anatomy-and-macrostructures.md](layout-anatomy-and-macrostructures.md); code recipes for the scroll patterns are in [taste-motion-patterns.md](taste-motion-patterns.md). Descriptions below are restated; the effect names come from common front-end usage.

## 1. Vocabulary by group

Cost: **L** low (CSS or a few lines), **M** medium (a motion library or careful state), **H** high (timeline library, canvas, or heavy tuning). Dial: the lowest `MOTION_INTENSITY` where it normally belongs ([taste-dials-and-presets.md](taste-dials-and-presets.md)). Every item needs a reduced-motion branch and a keyboard or touch equivalent where it uses hover.

| Group | Pattern | What it is | Cost | Dial |
|---|---|---|---|---|
| Hero | Asymmetric split | text on one side, one strong asset on the other, generous space | L | any |
| | Editorial manifesto | huge type, no asset, poster-like; centred is allowed here | L | any |
| | Media-masked type | headline as a window onto video or imagery | M | 6 |
| | Kinetic type | animated typography is the visual | M | 7 |
| | Curtain reveal | the hero parts as the page scrolls | M | 7 |
| | Scroll-pinned hero | hero stays while content passes over it | M | 6 |
| Navigation | Dock magnification | edge icons scale smoothly near the pointer | M | 6 |
| | Magnetic button | element drifts toward the pointer | M | 6 |
| | Gooey menu | sub-items detach like liquid (SVG filter) | H | 8 |
| | Dynamic island | morphing pill for status or alerts | M | 6 |
| | Radial menu | circular menu opened at the click point | M | 6 |
| | Speed dial | floating button fanning into secondary actions | M | 5 |
| | Mega menu reveal | full-screen dropdown with staggered content | M | 5 |
| Layout | Bento | irregular modular tiles ([rules](taste-layout-and-cta-rules.md)) | L | any |
| | Masonry | staggered columns, no fixed row height | L | any |
| | Chroma grid | tile borders with a slowly shifting gradient | M | 7 |
| | Split-screen scroll | two halves moving in opposite directions | M | 7 |
| | Sticky-stack sections | sections pin and stack on scroll (recipe A) | M | 7 |
| Cards | Parallax tilt | 3D tilt following the pointer | M | 6 |
| | Spotlight border | border lights up near the cursor | M | 6 |
| | Glass panel | frosted pane ([honest build](taste-liquid-glass-and-honest-aesthetics.md)) | M | 5 |
| | Holographic foil | iridescent shift on hover | M | 7 |
| | Swipe stack | physical stack of cards, swipe away | H | 7 |
| | Morphing modal | a button expands into its dialog (shared-element transition) | M | 6 |
| Scroll | Horizontal hijack | vertical scroll pans a track (recipe B) | M | 8 |
| | Sequence scroll | video or 3D frames tied to scroll position | H | 9 |
| | Zoom parallax | central background image zooms with scroll | M | 8 |
| | Progress path | SVG line draws along scroll | M | 7 |
| | Liquid swipe | page transition like viscous liquid | H | 9 |
| Media | Dome or coverflow gallery | 3D panorama or angled carousel | H | 9 |
| | Drag-to-pan grid | boundless draggable canvas | H | 8 |
| | Accordion image strips | narrow strips widen on hover | L | 6 |
| | Hover image trail | pointer leaves a trail of images | M | 8 |
| | Glitch image | RGB-channel shift on hover | L | 7 |
| Type | Kinetic marquee | endless text bands (one per page) | L | 6 |
| | Text mask reveal | big type as a window to video | M | 7 |
| | Scramble | matrix-style decode on load or hover | M | 7 |
| | Circular text path | text on a spinning circle | M | 7 |
| | Gradient stroke | outlined text with a running gradient | M | 7 |
| | Kinetic grid | letters that dodge the cursor | H | 9 |
| Micro | Particle-burst button | CTA bursts into particles on success | H | 8 |
| | Liquid pull-to-refresh | droplet-style reload indicator | H | 8 |
| | Skeleton shimmer | light sweeping across placeholders | L | any |
| | Direction-aware hover fill | fill enters from the pointer's side | M | 5 |
| | Ripple | wave from the click point | L | 5 |
| | SVG line drawing | vectors draw themselves | M | 6 |
| | Mesh gradient | lava-lamp blobs (pack floor item 21 restricts blurred blobs behind text) | M | 6 |
| | Lens blur depth | blur the background UI to focus the foreground action | M | 6 |

Costs and dial bands are this pack's estimates, not data from the source. Check each pattern against the pack's reflex and floor lists before using it ([floor-and-gates.md](floor-and-gates.md): bounce easing, glass as decoration, custom cursors, cursor followers, infinite loops).

## 2. Library choice

Motion for UI and state-change motion; GSAP with ScrollTrigger for pinned scroll stories; Three.js for canvas and 3D; never two of these in one component tree. Table and reasons: [taste-motion-patterns.md](taste-motion-patterns.md) section 2.

## 3. A block spec template (for a reusable section component)

The source defined a "block library" contract but shipped no blocks; the folder it names does not exist here. If you write blocks, keep one block per file and this shape:

```yaml
name: asymmetric-split-hero
category: hero            # hero | feature | social-proof | pricing | cta | footer | navigation | portfolio | transition
dial_compatibility: { variance: [6, 10], motion: [3, 10], density: [2, 5] }
when_to_use: one strong asset and one strong message
not_for: manifesto pages where the message is the design
stack: [react, next, tailwind, motion]
```

Body, in order: visual sketch (ASCII or two lines); props interface; minimal working code (server component by default, a client leaf only for motion); explicit collapse below the tablet width; one motion variant per band (1-3, 4-7, 8-10) with the reduced-motion fallback; dark-mode notes; common ways the block goes wrong; links to real production examples. Rules: every block works standalone and passes the floor; a block that depends on a design system is named for it (`bento-grid--material`); no multi-block files. Gate it with the admission questions in `skill-creation-workflow` first: a block nobody consumes is speculative.
