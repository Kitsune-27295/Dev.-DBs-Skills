# Motion patterns in React: pins, pans, reveals, bans

Read when building scroll choreography or pointer physics in a React page with GSAP or the Motion library, when a pinned stack or horizontal pan "fires halfway" or shows half a slide, or when reviewing generated animation code. This file adds code recipes and library rules; the rules that apply to every motion (properties, reduced motion, visible without script, three primitives per page, scroll choreography as an earned exception, timing) live in [interaction-states-and-motion.md](interaction-states-and-motion.md) and [floor-and-gates.md](floor-and-gates.md), which win on conflict. The code below was written for this pack from documented GSAP and Motion APIs and has **not been run**; test it in the target project before shipping. Numbers are taste defaults.

## 1. Motion must be motivated

Before any animation, answer in one sentence what it communicates: hierarchy (draw the eye to the right thing), story (reveal in a sequence that matches a narrative), feedback (acknowledge an action) or state change (show that something changed). "It looks cool" is not an answer; neither is "GSAP is installed". Each scroll trigger, marquee and pinned section needs its sentence; if you cannot write it, remove the effect.

Companion rules:
- **Motion claimed, motion shown.** At `MOTION_INTENSITY` above 4 the page must move for real (hero entrance, scroll reveals, hover physics on CTAs at minimum). If working motion cannot ship in scope, lower the dial to 3 and deliver a clean static page. Half-built motion (cut-off triggers, jumpy entrances, missing cleanup) is worse than none. Dials: [taste-dials-and-presets.md](taste-dials-and-presets.md).
- **At most one marquee per page.** Two horizontal text or logo strips read as filler. Pick the section that earns it; give the rest a different layout. A moving strip also needs the pause control from the pack ([interaction-states-and-motion.md](interaction-states-and-motion.md) section 7).
- **Perpetual loops** (pulse, typewriter, float, shimmer, auto carousel) only where the section benefits (live status, AI-feel) and `MOTION_INTENSITY` is above 5. An informational section stays still. Springs, not linear easing, for physical feel (a starting point: stiffness 100, damping 20); the pack allows springs only under a declared playful posture, so check that first.

## 2. Library choice and mixing

| Need | Use |
|---|---|
| UI state changes, entrances, hover, shared-element or layout transitions | Motion (`motion/react`) |
| Pinning, scrubbed sequences, horizontal hijack, long scroll stories | GSAP with ScrollTrigger, inside a dedicated client leaf with cleanup |
| Canvas or 3D | Three.js or WebGL in its own isolated component, only if the product is 3D |
| A reveal or a scroll-linked effect with no pinning | CSS (scroll-driven animation) or an intersection observer first: lighter than either library |

**Never mix GSAP or Three.js with Motion inside one component tree**: they compete for the same frames. Separate leaves, separate subtrees. Use Motion's `layout` and `layoutId` only for visible state changes (reordering, expanding a modal, shared elements across routes); wrapping static content in `layout` "for safety" costs measurement every render.

## 3. Forbidden or restricted patterns

- **Scroll listeners:** `window.addEventListener("scroll", ...)` is out: it runs every frame, cannot batch and jank follows. Use `useScroll()` from Motion, ScrollTrigger, an intersection observer, or CSS `animation-timeline`.
- **Scroll position in React state** (`window.scrollY` copied into `useState`), and **animation-frame loops that set state**: both re-render per frame. Use motion values.
- **Pointer physics in state:** magnetic hover, tilt, cursor followers take their offsets from `useMotionValue` and `useTransform`, never `useState`. (The pack separately bans custom cursors and cursor followers outright; floor and interaction rules win.)
- Layout animation on every wrapper; `transition: all`; animating `top`, `left`, `width`, `height` (floor items 2 and 3).
- A reveal with no reduced-motion branch, or hidden at rest without a script-free fallback (floor item 4).

## 4. Recipe A: sticky card stack

Goal: cards pin at the top of the viewport one after another; each earlier card shrinks and dims as the next arrives. Common failures: the pin starts mid-scroll (a start of "top center" or "top 80%" instead of the viewport top), a sequential reveal list passed off as a stack, the last card pinned too.

```tsx
"use client";
import { useEffect, useRef } from "react";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useReducedMotion } from "motion/react";

gsap.registerPlugin(ScrollTrigger);

export function CardStack({ cards }: { cards: React.ReactNode[] }) {
  const root = useRef<HTMLDivElement>(null);
  const reduced = useReducedMotion();

  useEffect(() => {
    if (reduced || !root.current) return;           // static stack: plain sticky layout below still works
    const ctx = gsap.context(() => {
      const items = gsap.utils.toArray<HTMLElement>("[data-stack-item]");
      items.slice(0, -1).forEach((item, i) => {
        gsap.to(item, {
          scale: 0.94, opacity: 0.6, ease: "none",
          scrollTrigger: {
            trigger: items[i + 1],                  // the NEXT card drives this card's shrink
            start: "top bottom",
            end: "top top",                         // finishes when the next card reaches the top
            scrub: true,
          },
        });
      });
    }, root);
    return () => ctx.revert();                      // cleanup is mandatory
  }, [reduced]);

  return (
    <div ref={root}>
      {cards.map((card, i) => (
        <div key={i} data-stack-item className="sticky top-0 grid min-h-[100dvh] place-items-center">
          {card}
        </div>
      ))}
    </div>
  );
}
```

Checks: pinning is done by CSS `position: sticky; top: 0` here (robust, works with reduced motion because the layout does not depend on script); if you pin with ScrollTrigger instead, use `start: "top top"`, `pin: true` and `pinSpacing: false` on every card except the last. Below the tablet breakpoint consider dropping the scale and keeping plain stacked sections.

## 5. Recipe B: horizontal pan on vertical scroll

Goal: the section pins; vertical scroll moves an inner track sideways. The failure to avoid: the animation begins before the section is pinned, so the visitor sees half a slide.

```tsx
"use client";
import { useEffect, useRef } from "react";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useReducedMotion } from "motion/react";

gsap.registerPlugin(ScrollTrigger);

export function HorizontalPan({ children }: { children: React.ReactNode }) {
  const frame = useRef<HTMLElement>(null);
  const track = useRef<HTMLDivElement>(null);
  const reduced = useReducedMotion();

  useEffect(() => {
    if (reduced || !frame.current || !track.current) return;
    const ctx = gsap.context(() => {
      const travel = () => track.current!.scrollWidth - frame.current!.clientWidth;
      gsap.to(track.current, {
        x: () => -travel(),                         // recomputed on refresh
        ease: "none",
        scrollTrigger: {
          trigger: frame.current,
          start: "top top",                         // pin begins exactly when the frame hits the top
          end: () => `+=${travel()}`,               // scroll length equals horizontal travel
          pin: true,
          scrub: 1,
          invalidateOnRefresh: true,
        },
      });
    }, frame);
    return () => ctx.revert();
  }, [reduced]);

  return (
    <section ref={frame} className="relative overflow-hidden">
      <div ref={track} className="flex h-[100dvh] w-max items-center gap-8 px-8">{children}</div>
    </section>
  );
}
```

Checks: reduced motion or narrow screens fall back to a native horizontally scrollable strip with scroll snap, which also covers touch and keyboard users; pair a pan with a visible progress cue; one pan per page (it counts as the page's single scroll-linked pattern, [interaction-states-and-motion.md](interaction-states-and-motion.md) section 6).

## 6. Recipe C: reveal on enter, no pinning

For "items appear as they enter the viewport", use Motion's in-view support rather than GSAP.

```tsx
"use client";
import { motion, useReducedMotion } from "motion/react";

export function Reveal({ items }: { items: string[] }) {
  const reduced = useReducedMotion();
  return (
    <ul className="grid gap-6">
      {items.map((text, i) => (
        <motion.li
          key={text}
          initial={reduced ? false : { opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.3 }}
          transition={{ duration: 0.5, delay: i * 0.06, ease: [0.16, 1, 0.3, 1] }}
        >
          {text}
        </motion.li>
      ))}
    </ul>
  );
}
```

Use it for feature lists, testimonial grids and the like. Reserve GSAP for real pin or scrub work. The no-script survival rule (content visible without JavaScript) still applies: server-render the items visible and add the hidden start state only under a script-added class if the page must work with scripting off.

## 7. Motion review list

- [ ] Every animation has a one-sentence job; no GSAP-for-show.
- [ ] No scroll listener, no scroll value in state, no per-frame state updates.
- [ ] Pinned patterns start at the viewport top; the last stack card is not pinned; travel is measured, not guessed.
- [ ] One marquee at most; one scroll-linked pattern at most.
- [ ] GSAP and Motion in separate subtrees; every effect cleans up; reduced motion handled.
- [ ] If the dial says 5 or more, the page really moves; if not, the dial was lowered.
