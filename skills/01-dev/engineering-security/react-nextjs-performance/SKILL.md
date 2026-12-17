---
name: react-nextjs-performance
description: "Optimize React and Next.js applications in priority order: eliminate async request waterfalls, trim client bundle size (direct imports, code splitting, deferred third-party loads), harden and deduplicate Server Components/Actions (per-action auth, minimal serialization, React.cache), prevent wasted re-renders (derived state, useTransition, useEffectEvent, Activity), and speed up DOM rendering and hot JS loops. Not for TypeScript types or dependency boundaries (use typescript-best-practices) or visual aesthetics (use frontend-design). Use when writing, auditing, or refactoring React components, Next.js App Router pages, Server Actions, data fetching, or client bundle performance."
---

# React & Next.js Performance Engineering

One invariant: **fix bottlenecks from highest impact down—async request waterfalls and client bundle bloat first, then RSC serialization/security and re-render hygiene, never micro-optimizing JS loops before clearing network and bundle waste.**

## 1. Triage in priority order

When reviewing or writing React / Next.js code, inspect top to bottom:

| Priority | Axis | Primary lever |
|---|---|---|
| 1 | **Async waterfalls (Critical)** | Parallelize independent promises, start work early, stream with `<Suspense>` |
| 2 | **Client bundle size (Critical)** | Avoid barrel imports, dynamically load heavy widgets, defer analytics/telemetry |
| 3 | **Server & RSC/Actions (High)** | Authenticate every Server Action directly, minimize RSC→Client props, dedupe via `React.cache` |
| 4 | **Client fetching & events (Med-High)** | Dedupe requests (`SWR`/query cache), share global listeners, mark scroll `passive: true` |
| 5 | **Re-renders & Effects (Medium)** | Derive values during render, use `useTransition`/`useDeferredValue`, split reactive vs event logic |
| 6 | **DOM & Hydration (Medium)** | Skip offscreen layout (`content-visibility` / `<Activity>`), hoist static JSX, prevent flicker |
| 7 | **JS hot paths (Low-Med)** | Replace repeated `.find` scans with `Map`/`Set` lookups; hoist `RegExp` out of loops |
| 8 | **Hook stability (Low)** | Separate non-reactive callbacks (`useEffectEvent`) and module-level one-time app init |

## 2. Apply critical network, bundle, and server invariants

1. **Break sequential `await` chains:** execute cheap synchronous guards first, kick off independent fetches early, join with `Promise.all` (or partial-dependency fan-out), and wrap slow subtrees in `<Suspense>` so the outer shell streams immediately.
2. **Shrink client JavaScript:** import specific subpaths instead of wide barrel files (`index.ts`), wrap heavy editors/charts in `next/dynamic` (or `React.lazy`), load conditional/third-party scripts after hydration, and keep filesystem/import paths statically analyzable.
3. **Lock down and slim down the server boundary:**
   - Re-verify session auth and schema-validate inputs (`zod` etc.) **inside every exported `'use server'` Server Action** (`Verify` inside a shared `'server-only'` Data Access Layer cached per render with `React.cache`). Page or layout auth does not protect direct action POST endpoints.
   - Pass only the fields a `'use client'` component renders (never serialize whole DB records).
   - Never hold mutable per-request state in module globals across SSR/RSC; tag per-user caches with user/tenant IDs and use `updateTag` / `revalidateTag` on mutations.
   - Schedule post-response side effects (audit logs, telemetry) with `after()`.

Full rule tables for Axes 1–4: read [references/waterfalls-bundles-and-rsc.md](references/waterfalls-bundles-and-rsc.md).

## 3. Eliminate unnecessary renders, Effects, and layout thrash

- Compute derived values directly during render instead of storing synchronized state in `useEffect`.
- Keep interaction work in event handlers rather than Effects; extract non-reactive state reads inside Effects into `useEffectEvent` (omitting it from dependency arrays).
- Mark expensive non-urgent state transitions with `startTransition` / `useDeferredValue`, use `<Activity mode="hidden">` when toggling heavy views that need preserved state, and apply `content-visibility: auto` on long lists.
- Never define component functions inside another component's render body, and hoist non-primitive default props (`const EMPTY = []`) to module scope when passing into `React.memo` children.

Detailed rules for Axes 5–8: read [references/rerenders-dom-and-hooks.md](references/rerenders-dom-and-hooks.md).

## 4. Verify performance and correctness cleanly

Measure before and after (`benchmark-checklist` discipline: real bundle analyzer output, React Profiler timings, or Web Vitals / network waterfall trace—never guess a speedup). For static type safety and package boundaries on `.ts`/`.tsx` files, apply `typescript-best-practices`.

## Gotchas

- `Promise.all([actionA(), actionB()])` on the client still executes Next.js Server Actions sequentially per client session; batch independent server work inside one combined Server Action or route handler when parallel execution is needed.
- `{count && <Badge count={count} />}` renders `0` directly in JSX; use ternary `{count > 0 ? <Badge count={count} /> : null}`.
- Animating SVG paths directly triggers software repaint in some browsers; animate a wrapper `<div>` for transform/opacity where smooth compositing matters.

## Quick Decision Checklist

- [ ] No sequential `await` between independent I/O calls; slow server data streams behind `<Suspense>`.
- [ ] Heavy client-only components split via dynamic import; no wide barrel imports inflating client bundles.
- [ ] Every Server Action authenticates the caller, validates untrusted input, and scopes cache keys per user/tenant.
- [ ] RSC props pass only serialized fields the client component actually reads; zero mutable SSR module singletons.
- [ ] Derived values computed in render (no sync `useEffect`); non-urgent updates wrapped in `startTransition`.
- [ ] Hot repeated lookups indexed with `Map`/`Set` outside loops; before/after metric verified on build/trace.

## Deep references

- [references/waterfalls-bundles-and-rsc.md](references/waterfalls-bundles-and-rsc.md) — read when optimizing async data fetching, client bundle splitting, Server Components, Server Actions, or client caching.
- [references/rerenders-dom-and-hooks.md](references/rerenders-dom-and-hooks.md) — read when tuning React re-renders, concurrent transitions, `<Activity>`, DOM/SVG paint performance, or JS hot paths.
- [references/trigger-evals.md](references/trigger-evals.md) — read when testing or tuning this skill's description.
- [references/sources.md](references/sources.md) — read when checking verified primary React/Next.js documentation URLs and clean-room provenance.
