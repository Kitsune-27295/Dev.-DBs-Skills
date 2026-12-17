# Waterfalls, Bundles, Server Boundaries & Client Data

Read when eliminating request waterfalls, trimming Next.js/React client bundles, auditing `'use server'` / `'use client'` boundaries, or managing client data fetching.

## Contents
- 1. Async request waterfalls
- 2. Bundle & split discipline
- 3. Server Components & Server Actions
- 4. Client fetching & event hygiene

## 1. Async request waterfalls

- **Guard cheaply first:** evaluate synchronous flags, permissions, or early returns before awaiting remote queries.
- **Defer branch-local awaits:** move `await` inside the `if`/`else` branch that actually consumes the result.
- **Start early, await late:** initiate independent promises at the top of an API route or Server Component (`const userP = ...; const orgP = ...`), then `await Promise.all([...])` together (or use dependency-aware fan-out for partial graphs).
- **Stream below the shell:** push blocking data fetches down into child Server Components wrapped in `<Suspense fallback={...}>` so headers and navigation flush immediately.

## 2. Bundle & split discipline

- **Direct module imports over barrels:** avoid re-export barrel `index.ts` files for icon packs or component libraries when bundler tree-shaking pulls unused modules.
- **Dynamic imports for heavy branches:** wrap rich editors, charting engines, PDF viewers, and modals in `next/dynamic` (or `React.lazy`) so initial route JS stays lean.
- **Post-hydration deferral:** load analytics, chat widgets, and session replay after interactive mount; conditionally import feature modules only when enabled.
- **Preload on intent:** prefetch routes or trigger dynamic imports on hover/focus (`onMouseEnter` / `onFocus`) for instant perceived transitions.
- **Static analyzability:** keep dynamic filesystem or import template strings tightly scoped so Next.js file tracing does not pull entire asset directories into serverless bundles.

## 3. Server Components & Server Actions

- **Every Server Action is an open HTTP POST endpoint:** never rely solely on middleware, layouts, or client hiding; call a `'server-only'` session/permission verifier (memoized per render with `React.cache()`) inside every action and validate input schemas before mutating.
- **Minimize RSC→Client serialization:** pick explicit scalar/DTO fields rather than passing raw ORM rows or full context objects across `'use client'` boundaries; deduplicate identical serialized structures shared across sibling props.
- **Hoist static server I/O & isolate module state:** read fonts/logos once at module initialization; never store per-request auth or mutable user data in module-level variables during SSR.
- **Read-your-own-writes & per-tenant caches:** partition cross-request (`LRU`/Next.js) cache keys by tenant/user ID, prefer `updateTag` when an action needs immediate post-mutation consistency, or `revalidateTag` for targeted invalidation.
- **Parallel nested fetches:** in tree renders, kick off child data loads inside parent `Promise.all` maps instead of waiting sequentially per child, and move non-critical logging/webhooks into `after()`.

## 4. Client fetching & event hygiene

- **Deduplicate requests cleanly:** prefer `SWR` or TanStack Query over ad-hoc `useEffect` `fetch()` calls (cancels races, shares cache across sibling components).
- **Coalesce global listeners & keep scroll smooth:** share a single `window` resize/keydown listener rather than registering one per mounted list row, and pass `{ passive: true }` on `wheel`/`touchstart`/`scroll` listeners.
- **Versioned `localStorage`:** store compact schemas with an explicit version prefix and handle quota/parse failures cleanly (`try/catch`).
