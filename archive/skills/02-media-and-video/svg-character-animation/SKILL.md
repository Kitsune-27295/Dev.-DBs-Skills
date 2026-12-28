---
name: svg-character-animation
description: "Animate layered SVG character rigs cleanly in browsers, GSAP timelines, CSS transforms, or frame-driven video engines (Remotion): preserve joint attachment via explicit svgOrigin pivots, animate GPU-composited transforms (x, y, scale, rotation) instead of layout attributes, decouple blinks/gaze/mouth shapes, and bind paused timelines to exact frame progress instead of wall-clock requestAnimationFrame. Not for general GSAP scroll websites (`gsap-plugins`) or non-character motion graphics (`motion-graphics`). Use when rigging or animating SVG characters, mascots, avatars, or jointed vector illustrations."
---

# SVG Character Animation

One idea: **keep every joint anchored on an explicit `svgOrigin` pivot, animate only transforms (`x`, `y`, `scale`, `rotation`), and drive timelines from frame progress rather than wall-clock RAF when rendering video.**

## 1. Rig Structure & Pivot Anchors

- Group moving limbs into hierarchical `<g id="...">` layers inside the SVG (`torso` -> `head` -> `eyes` / `mouth`, `torso` -> `arm_right` -> `hand_right`) so parent motion carries child joints cleanly.
- Set explicit pivots **in SVG coordinate space** with `svgOrigin: "X Y"` (or scoped CSS `transform-origin`) before animating rotations so limbs never drift away from sockets.
- Separate expressive micro-layers (`blink`, `pupil`, `mouth`) from head/body transforms so lip-sync or idle blinks compose cleanly without overriding pose keyframes.

## 2. Deterministic Runtime Patterns

For complex GSAP sequencing syntax, call the `gsap-timeline` skill; keep character rig motion focused on transforms:

- **Browser interactive / web rigs (GSAP):**
  ```js
  gsap.set("#arm_right", { svgOrigin: "390 310" });
  const tl = gsap.timeline({ defaults: { ease: "power2.inOut" } });
  tl.to("#head", { rotation: -8, duration: 0.2 })
    .to("#arm_right", { rotation: 35, duration: 0.4 }, "<");
  ```
- **Deterministic frame-by-frame video (Remotion / headless frame capture):** NEVER let GSAP run on `requestAnimationFrame` against wall-clock time during render — create the timeline `{ paused: true }` and seek deterministically per frame:
  ```tsx
  const frame = useCurrentFrame();
  timeline.progress(frame / Math.max(1, durationInFrames));
  ```

## 3. Verification & Quality Gate

Sample key frames (`0%`, `25%`, `50%`, `75%`, `100%`) in a browser or rendered still:
- Check that shoulder/elbow/neck joints stay visibly connected across extreme rotations.
- Confirm pose holds allow time to read the silhouette and expression before moving on.
- Verify sampled frames show visible motion deltas (no frozen `paused: true` frame at `progress(0)`).

## Quick Decision Checklist

- [ ] Moving limbs grouped hierarchically with explicit `svgOrigin` pivots verified at extremes?
- [ ] Only transform properties (`x`, `y`, `scale`, `rotation`) animated (no layout attributes)?
- [ ] Video/headless renders drive a `{ paused: true }` timeline from frame progress rather than wall-clock RAF?

## Deep references

- [references/sources.md](references/sources.md): origin attribution (`openmontage` `svg-character-animation` concepts). Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
