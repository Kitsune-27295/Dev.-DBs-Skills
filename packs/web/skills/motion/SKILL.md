---
name: motion
description: "Use when adding, fixing or reviewing animation: transitions, scroll effects, drag and gestures, exit or page transitions, animated SVG or characters, motion graphics rendered to video, jank, or reduced motion. Covers choosing CSS, Motion (Framer Motion), GSAP or frame-driven rendering, timing, compositor performance, accessibility, cleanup, SSR and licences. Not for static look and layout (`ui-design`) or general page speed (`web-quality`)."
---

# Motion

One idea: move something only to explain a change or direct attention, and make it cheap, interruptible, optional and cleaned up.

> **Kind:** procedure, model-invoked. **Role:** animator; it proves motion in a running page or rendered frames.

## 1. Decide whether it should move

Keep motion that shows cause, state or spatial continuity, or that is the content (a video, an illustration). Cut entrance fades on every section and hover lifts on every card. The more often an action repeats, the shorter or absent its animation. One orchestrated moment reads better than many scattered ones.

Done when: each animation has a stated job.

## 2. Choose the lightest tool that does it

Use what the project already ships. Otherwise, in order:

| Need | Tool |
|---|---|
| hover, press, simple enter | CSS transition or keyframes |
| between two DOM states or pages | View Transitions API (progressive enhancement; check support) |
| React exit, layout, shared element, gestures | Motion (`motion/react`, formerly `framer-motion`) |
| sequences, scrubbed scroll, SVG morph or draw, any framework | GSAP |
| video file output | a frame-driven renderer (for example Remotion) or seeked timeline capture |

Do not mix two libraries on the same element: they overwrite each other's `transform`.

Licences (check current terms): GSAP including its plugins is free under its own "no charge" licence, not an open-source one, and forbids use in no-code visual animation builders that compete with Webflow (terms effective 2025-04-30). Remotion is free for individuals and companies of up to 3 people; larger ones need a paid licence (checked 2026-12-28).

Done when: the tool is named, with why the lighter one is not enough.

## 3. Set timing and cost

- Starting points, to tune by eye: press 100 to 200ms, small UI change 150 to 300ms, large surface 300 to 500ms. Ease out on entry; exits shorter and quieter. Springs for things the pointer drives.
- Animate `transform` and `opacity`. `width`, `height`, `top`, `left`, `margin` re-run layout each frame. For size changes use a FLIP technique (Motion `layout`, GSAP Flip).
- Transitions and springs can retarget mid-flight; keyframes restart. Use keyframes for one-shot or looping sequences.
- Per-frame values (pointer, scroll) bypass framework state: motion values, `gsap.quickTo`, or a ref.

Read [references/motion-react.md](references/motion-react.md) when the code is React with Motion or Framer Motion, including drag, exit or page transitions and hydration.

Read [references/gsap.md](references/gsap.md) when the code uses GSAP, ScrollTrigger or a GSAP plugin.

Read [references/svg-and-video.md](references/svg-and-video.md) when animating SVG paths or a character rig, or producing video, overlays or motion graphics.

Done when: durations and properties are chosen and any layout property has a reason.

## 4. Make it optional and safe

- Honour `prefers-reduced-motion: reduce`: remove large movement, parallax, zoom and autoplay; a short fade or an instant change still shows what happened. Test it on.
- Content that starts moving by itself and lasts over 5 seconds next to other content needs pause, stop or hide (WCAG 2.2, 2.2.2, level A; check current standard). No more than three flashes per second (2.3.1).
- Anything done by dragging also works with a single click or tap (2.5.7, AA) and from the keyboard.
- Never make information or a working control wait for an animation to finish.

```css
@media (prefers-reduced-motion: reduce) {
  .drawer { transition: opacity 150ms; transform: none; }
}
```

Done when: the reduced-motion behaviour of each animation is written and tried.

## 5. Handle lifecycle

- Revert or kill tweens, scroll triggers, observers, timers and listeners when the component unmounts; in development React Strict Mode mounts twice and exposes the omission.
- The server-rendered first state must equal the client's first state, and content hidden in that state stays hidden if scripts fail: prefer visible by default for anything important.
- Pause loops that are off screen or in a hidden tab (`IntersectionObserver`, `visibilitychange`).

Done when: mount, unmount and remount leave no duplicate animation or stuck style.

## 6. Verify

Watch it running: interrupt it halfway, trigger it repeatedly, navigate away mid-animation, resize. Check a mid-range phone or CPU throttling and the performance trace for layout or paint each frame. For video, look at stills from start, peak, hold and end. "It compiles" is not evidence.

Done when: these were observed, or each unobserved one is named.

## Gotchas

- Two `from()` tweens or a double-run effect can capture the hidden state as the end value: the element stays invisible.
- A transformed ancestor breaks `position: fixed` inside it and changes scroll-pinning math.
- Exit animations need the element to stay mounted until they finish; a plain conditional render removes it at once.

## Quick Decision Checklist

- [ ] Each animation has a job
- [ ] Lightest tool; licence fits the product
- [ ] Transform and opacity, or a stated reason
- [ ] Reduced motion, pause and non-drag paths covered
- [ ] Cleanup on unmount; SSR first state checked
- [ ] Seen running or in frames

Sources and licences: [references/sources.md](references/sources.md), read when auditing where a rule came from.
