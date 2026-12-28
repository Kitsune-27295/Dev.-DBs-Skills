# GSAP (3.x)

All plugins, including the former members-only ones (SplitText, MorphSVG and others), are in the public `gsap` npm package: no private registry, token or club `.npmrc` (checked 2026-12; check current docs).

## Setup and cleanup

- `gsap.registerPlugin(...)` once, at module level, for every plugin and for `useGSAP`.
- React: `useGSAP(fn, { scope: ref })` from `@gsap/react` reverts on unmount and scopes selector text. Tweens created later, in event handlers, escape it unless wrapped in `contextSafe`.
- Elsewhere: create inside `gsap.context()` or `gsap.matchMedia()` and call `revert()`.

```js
const mm = gsap.matchMedia();
mm.add({ reduce: "(prefers-reduced-motion: reduce)", ok: "(prefers-reduced-motion: no-preference)" },
  (ctx) => { gsap.from(".card", { autoAlpha: 0, y: ctx.conditions.reduce ? 0 : 24 }); });
// later: mm.revert()
```

List both queries: the handler runs only while at least one matches. `matchMedia` creates its own context.

## Traps

- `from()` and `fromTo()` render their start at once. A second one on the same property needs `immediateRender: false`.
- Use `x`, `y`, `scale`, `rotation`, `xPercent` rather than a raw `transform` string. `autoAlpha` also sets `visibility: hidden` at 0.
- Clearing any transform with `clearProps` clears the whole transform.
- `svgOrigin` is in SVG coordinates for a shared pivot; do not combine it with `transformOrigin`.
- `overwrite: "auto"` resolves competing tweens; `quickTo` reuses one tween for pointer followers.

## Timelines

- Sequence with the position parameter, not stacked delays: `"<"` with the previous start, `"<0.2"`, `"-=0.3"` overlap, a label.
- Shared values go in `defaults`. A timeline's length comes from its children.
- ScrollTrigger belongs on a top-level tween or timeline, never on a child tween inside one.

## ScrollTrigger

- Call `ScrollTrigger.refresh()` after content changes height (images, fonts, fetched data); create triggers in page order or set `refreshPriority`.
- Do not animate the pinned element itself; animate its children.
- Remove `markers: true` before shipping.

## Plugins

| Need | Notes |
|---|---|
| Flip | `getState`, change the DOM, `Flip.from(state)`; match re-rendered nodes with `data-flip-id` |
| Draggable | `inertia: true` requires InertiaPlugin |
| SplitText | split after fonts load, or `autoSplit: true` and create the animation in `onSplit` and return it; keep its default `aria` handling |
| DrawSVG | needs a visible stroke; value is the visible segment `"start end"` |
| MorphSVG | convert primitives with `convertToPath` (replaces DOM nodes); `shapeIndex` fixes twisting |
| MotionPath | `align` and `alignOrigin` to sit the element on the path |
| ScrollSmoother | needs ScrollTrigger and a wrapper and content structure; fixed elements go outside |
| GSDevTools | development only |
