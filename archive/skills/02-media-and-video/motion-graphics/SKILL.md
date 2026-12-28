---
name: motion-graphics
description: "Plan and build short, design-led, non-narrated motion graphics where motion carries the message (kinetic typography, hero stat count-ups, animated data charts, logo reveals, lower-thirds, social quote cards, and UI/news/article callout clips, typically 5-30s exported to MP4 or transparent WebM/MOV overlay): follow an asset-first shot plan before designing beats, enforce deterministic paused timelines for headless frame rendering, and verify rendered frames visually. Not for repo catch-up slide videos (`ketchup-video`), rigged SVG characters (`svg-character-animation`), or FFmpeg encoding alone (`ffmpeg`). Use when creating a short motion-first video graphic, kinetic title card, animated stat/chart clip, or transparent video overlay."
---

# Motion Graphics Direction

One idea: **resolve real assets first, map every beat into a concrete shot plan before writing animation code, render deterministically from frame numbers, and inspect output frames visually.**

> **Scope boundaries:** encoding/muxing/format conversion: `ffmpeg`. Character rigs: `svg-character-animation`. General GSAP API/timelines: `gsap-core`, `gsap-timeline`. Looking up current Remotion/library API docs: `official-docs-research`.

## 1. Pick Form vs Asset-Driven Composition

Decide first whether all content is user-supplied or requires external visual assets:

| Mode | Examples | Rule |
|---|---|---|
| **Typography & Data** | Kinetic title, hero stat count-up, animated bar/line chart, lower-third, logo reveal | Zero external photography needed; lock aspect ratio (`16:9`, `9:16`, `1:1`), exact color tokens, and readable hold duration first |
| **UI / Entity Highlight** | Animated product UI card, webpage highlight, news headline, tweet card, object reveal | Freeze/fetch verified local assets (screenshots, SVG brand mark, exact copy) *before* choreographing motion beats |

## 2. Draft Shot Plan Before Code (`shot-plan`)

1. **Choose frame budget & target spec:** width x height, fps (`30` or `60`), duration (`5-30s`), background (opaque vs transparent WebM/MOV overlay).
2. **Define beats with holds:** open with an immediate focal hook (never > 0.3s empty fade-in), stagger secondary elements cleanly (`80-150ms`), and give every readable headline/number enough hold time (`>= 1s` per 3-4 words) before exiting.
3. **Reuse existing UI/SVG blocks cleanly** rather than reinventing charts or icons; for GSAP timelines, call `gsap-timeline`.

## 3. Enforce Deterministic Frame-Driven Rendering

Whether building in Remotion (`useCurrentFrame()` + `useVideoConfig()`), HTML/GSAP headless capture, or CSS keyframes:
- Keep animation state strictly a deterministic function of `(frame, fps)` — never drive video renders with `setTimeout`, unseeded `Math.random()`, or live network calls at render time.
- Export paused GSAP timelines sought via `tl.seek(t)` / `tl.progress(p)` cleanly so frame capture reproduces identically across runs.
- Convert/resize/alpha-mux final outputs with `ffmpeg` (`-pix_fmt yuv420p` for MP4, VP9 `yuva420p` for transparent WebM).

## 4. Visual & Frame-Delta Verification

Render representative stills (opening beat, peak action, text hold, exit frame) plus final video, and visually inspect for:
- Clipped or overflowing text at target resolution (especially `9:16` vertical safe zones).
- Readable contrast against background motion.
- Real frame changes (confirm timeline is not frozen at frame `0`).

## Quick Decision Checklist

- [ ] Shot plan locked (form, resolution, fps, duration, beat timings, local frozen assets)?
- [ ] All motion strictly deterministic from `(frame, fps)` with zero render-time randomness or unpinned RAF?
- [ ] Output frames visually inspected at target aspect ratio for contrast, clipping, and readable holds?

## Deep references

- [references/sources.md](references/sources.md): synthesis notes (`openmontage` `motion-graphics` + `remotion-docs` retrieval pattern routed to `official-docs-research`). Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
