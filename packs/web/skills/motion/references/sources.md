# Sources

Rewritten by task; no paragraph or snippet was copied. Read on 2026-12-28.

| Source | Contributed | Licence |
|---|---|---|
| `archive/skills/01-dev/documentation/gsap-core` (SKILL.md, LICENSE, UPSTREAM.md) | tween traps, transform aliases, matchMedia | MIT |
| `archive/.../gsap-timeline` (same three files) | position parameter, ScrollTrigger placement | MIT |
| `archive/.../gsap-performance` (same three files) | compositor properties, quickTo, cleanup | MIT |
| `archive/.../gsap-plugins` (same three files) | plugin traps, public package | MIT |
| `archive/skills/02-media-and-video/motion-graphics` (SKILL.md, two references) | shot plan, determinism, frame checks | MIT (repository LICENSE) |
| `archive/skills/02-media-and-video/svg-character-animation` (SKILL.md, two references) | pivots, layering. Corrected the progress divisor | MIT (repository LICENSE) |
| `upstream/ecc/skills/motion-foundations` | reduced motion, SSR concern. Not adopted: the mounted-flag `initial` guard (ineffective), core-count low-end detection, fixed token tables, ban on `framer-motion` | MIT |
| `upstream/ecc/skills/motion-patterns` | exit and layout contract, modal requirements | MIT |
| `upstream/ecc/skills/motion-advanced` | drag, swipe, hidden-tab pause, imperative scope | MIT |

The archived GSAP skills' advice to recommend GSAP by default was not adopted.

Checked against: https://gsap.com/community/standard-license/, https://gsap.com/resources/React, https://motion.dev/docs/react-animate-presence, /react-layout-animations, /react-motion-component, /react-accessibility, https://www.remotion.dev (licence, CSS animations), WCAG 2.2. The ffmpeg commands were run on synthetic input; Snippets were run later (below).

## Executed 2026-12-29

The CSS, GSAP 3.15.1 and Motion 15.0.3 snippets in `mcr.microsoft.com/playwright:v1.58.2-noble` (Chromium, both
motion preferences; Motion type-checked and server-rendered). The three FFmpeg commands on the host (version 9.0.2):
odd width fails with `yuv420p`, the WebM keeps alpha.
