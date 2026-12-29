# Motion for React

Current package `motion`, import from `motion/react`; older projects use `framer-motion`. Do not switch or mix as a side effect. API as of 2026-12; check current docs against the installed version.

## Rendering environments

- `motion` components and hooks run on the client: add `"use client"`, or in React Server Components import `* as motion from "motion/react-client"`.
- SSR writes the `initial` state into the HTML. `initial={false}` renders the animate target directly.
- `initial` is read at mount. Flipping a `mounted` flag to change it afterwards does nothing; to animate later, change `animate` or `key`.

## Reduced motion

```tsx
import { MotionConfig } from "motion/react";
export const Providers = ({ children }: { children: React.ReactNode }) =>
  <MotionConfig reducedMotion="user">{children}</MotionConfig>;
```

This disables transform and layout animation and keeps opacity and colour. CSS animations, autoplay video, canvas and hand-written parallax need `useReducedMotion()` or a media query.

## Exit animations

- `<AnimatePresence>` must stay mounted and wrap the condition, not sit inside it.
- Each immediate child has a stable, unique `key`; array index keys break exits.
- `mode="wait"` finishes the exit before entering (one child at a time); `mode="popLayout"` pulls the leaving item out of flow so siblings move at once.
- In a framework router the old page may unmount before it can exit; verify on the real route change.

## Layout animation

- `layout` animates size and position with transforms. Children may stretch: give them `layout` too (`layout="position"` for text).
- Put `borderRadius` and `boxShadow` in `style` or an animation prop so distortion is corrected.
- Scrollable ancestor needs `layoutScroll`; a fixed ancestor needs `layoutRoot`.
- `layoutId` links two elements into one transition; ids must be unique on screen.

## Values and drag

- `useMotionValue`, `useTransform`, `useSpring` update the DOM without re-rendering. Create them with hooks, not `new` in render.
- Decide swipes on distance and velocity together (`info.offset`, `info.velocity`); pick thresholds on a real touch device.
- With `useDragControls`, set `touch-action: none` on the handle or the browser scrolls instead.
- `Reorder` suits one simple list; multiple columns or keyboard sorting call for a drag-and-drop library.
- Provide buttons for dismiss and reorder: a gesture alone excludes keyboard users.

## Imperative

`useAnimate()` returns a scope ref that must be on a mounted element; selectors resolve inside it. Call from effects or handlers, and stop returned controls in cleanup.

## Modals

Animation does not give dialog behaviour. Use native `<dialog>` or an accessible dialog primitive for focus trap, Escape, background inertness and focus return.
