# Stack defaults for React or Next landing pages

Read when generating code for a new React or Next.js marketing page or portfolio and no stack is fixed yet, or when reviewing generated front-end code for stack-level slop (library choice, state, icons, units, layering, bundle). Everything is a **taste default for a greenfield React and Tailwind build**. An existing project's stack, a pinned brief or another framework wins: inherit what is there ([modes-and-direction.md](modes-and-direction.md) authority order). Framework facts (versions, config names) were taken from a user-level skill and not re-verified online on 2026-12-02; check the current docs of anything you install.

## 1. Defaults, with the reason

| Area | Default | Why and the exception |
|---|---|---|
| Framework | React or Next.js; server components by default | static layout renders on the server; client code only where interaction needs it |
| Styling | Tailwind v4; v3 only when the project already uses it | in v4 the PostCSS plugin is `@tailwindcss/postcss` (or the Vite plugin), not the old `tailwindcss` plugin entry. Token layout: [product-and-design-context-files.md](product-and-design-context-files.md) |
| Animation | the Motion library, imported from `motion/react` | the older `framer-motion` import still works but is the legacy name; use the new one in new code |
| Fonts | `next/font`, or self-hosted `@font-face` with `font-display: swap` | never link a font CSS file from a third-party host in production; loading detail in [genres-and-themes.md](genres-and-themes.md) section 4 |
| Icons | one library (priority: Phosphor, Hugeicons, Radix icons, Tabler); Lucide only if requested or already present | one family and one global stroke width per project; never hand-draw SVG paths for icons: install a second set or compose primitives. Pack floor item 12 and [imagery-and-material.md](imagery-and-material.md) section 7 |
| Emoji | off by default in markup and visible text | allowed only for a playful, chat or social-native brief, sparingly |
| Breakpoints | `sm 640`, `md 768`, `lg 1024`, `xl 1280`, `2xl 1536` (Tailwind's) | the pack's two-breakpoint model is the alternative for hand-written CSS: [responsive-dark-and-dataviz.md](responsive-dark-and-dataviz.md) section 1 |
| Page width | contain with `max-w-7xl mx-auto` or about 1400 px | pack floor item 8 |
| Full-height hero | `min-h-[100dvh]`, never `h-screen` | `h-screen` jumps under mobile browser chrome (floor item 9) |
| Multi-column | CSS Grid (`grid-cols-1 md:grid-cols-3 gap-6`), never flex percentage arithmetic such as `w-[calc(33%-1rem)]` | arithmetic breaks on gap changes; grid tracks use `minmax(0, 1fr)` (floor item 7) |

## 2. Server and client boundaries (Next.js)

- Global state (context providers) works only in client components: wrap providers in one file marked `"use client"`.
- **Isolate interactivity as leaves.** Any component with Motion, a scroll hook, pointer physics or a GSAP timeline is its own client leaf with the directive at the top; server components render static layout and pass children down.
- With Motion's `staggerChildren`, the parent variants and the children must live in the same client tree, or the cascade silently does not run.
- Effects that create timelines or listeners return a cleanup (revert the GSAP context, disconnect observers, remove listeners).

## 3. State rule for continuous input

Never keep a value that changes every frame (pointer position, scroll progress, a magnetic hover offset, drag physics) in `useState`: each change re-renders the tree and mobile collapses. Use motion values (`useMotionValue`, `useTransform`, `useScroll`) that update styles outside React's render cycle. Use `useState` or `useReducer` for isolated UI state, and global state (Zustand, Jotai or context) only when prop drilling would otherwise be deep. Details of the motion side: [taste-motion-patterns.md](taste-motion-patterns.md).

## 4. Dependency verification (mandatory)

Before importing anything third-party: read `package.json` (and the lockfile if unsure). If the package is absent, print the install command **before** the code that uses it. Do not assume a library exists because it is popular. Do not add a package whose job a few lines of the platform already do (a scroll-linked effect that CSS scroll-driven animations or an intersection observer handles). The supply-chain side of adding packages: `dependency-supply-chain`.

## 5. Performance and layering guardrails

| Topic | Rule | Note |
|---|---|---|
| Animated properties | only `transform` and `opacity`; never `top`, `left`, `width`, `height` | floor item 3 |
| `will-change` | only on elements that are about to animate, ideally set just before and removed after | permanent hints waste memory |
| Core Web Vitals | LCP under 2.5 s (the hero image prioritised or preloaded), INP under 200 ms, CLS under 0.1 (reserve space for images, fonts, embeds); run a Lighthouse pass before calling it done | standard thresholds; measurement and fixes belong to `application-performance` |
| Noise or grain overlays | apply only to a fixed, `pointer-events: none` pseudo-element (for example a full-viewport layer at a documented z-index) | grain on a scrolling container repaints continuously and wrecks mobile frame rate. Texture budget: [imagery-and-material.md](imagery-and-material.md) section 8 |
| Bundle weight | motion libraries and 3D libraries are not small; lazy-load anything below the fold, load 3D only when the product is 3D | |
| z-index | no scattered `z-10`/`z-50`; use z-index only for real layer contexts (sticky nav, modal, overlay, grain) and keep the scale in one constants file or token block | |
| Reduced motion | motion above the static band needs a reduced-motion branch (the pack requires it for every animation) | in Motion use `useReducedMotion()`; in CSS use the media query |

## 6. Dark mode token strategy (stack side)

Pick one: Tailwind's `dark:` variant with paired utilities (`bg-white dark:bg-zinc-950`) for utility-first projects, or semantic CSS variables swapped under a mode attribute or the OS media query for projects on shadcn or Radix Themes. One strategy per project. Do not ship a dual-mode page nobody asked for: **the pack says dual mode is emitted only when the owner asks or the project already has a mode system** ([responsive-dark-and-dataviz.md](responsive-dark-and-dataviz.md) section 2), which differs from the user-level skill's "dual mode by default" stance; the pack rule wins. When both modes ship: parity of contrast and hierarchy, brand colour stays recognisable, no pure black or white, test both before handing back.

## 7. Quick review list for generated React code

- [ ] `package.json` checked for every import; install commands printed for missing ones.
- [ ] Client directive only on leaf components; providers wrapped once.
- [ ] No `useState` for pointer, scroll or drag values.
- [ ] One icon family, one stroke width; no emoji icons; no hand-drawn icon paths.
- [ ] `min-h-[100dvh]` for full-height heroes; grid, not flex arithmetic.
- [ ] Effects clean up after themselves.
- [ ] z-index scale documented; grain only on a fixed non-interactive layer.
