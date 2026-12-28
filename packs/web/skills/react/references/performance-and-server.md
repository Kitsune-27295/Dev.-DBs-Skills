# Performance and server boundaries

## Contents
- Waterfalls
- Bundle
- Next.js caching and requests
- Render cost
- DOM, hydration and loops

## Waterfalls

- Test cheap synchronous conditions before the first `await`; move an `await` into the branch that uses it.
- Independent work: `Promise.all`. Sibling async Server Components also load in parallel; awaits in one component body do not.
- "Start early, await late" has a trap: a started promise that rejects and is never awaited (early return, an earlier
  throw) is an unhandled rejection, which by default ends a Node process. Start it only when every path awaits it, or
  attach a `catch` at creation.

```ts
const posts = getPosts(id);
posts.catch(() => {});              // handled here; the later await still throws
const profile = await getProfile(id);
if (profile.private) return null;   // no unhandled rejection
return { profile, posts: await posts };
```

- Per-item fan-out over a large list needs a concurrency limit or one batched query, not `Promise.all` over thousands.
- Put `<Suspense>` around the slow part only, with a fallback that reserves its space (layout shift).

## Bundle

- A barrel `index.ts` can pull unused modules. Import the concrete path, or list the package in Next's
  `optimizePackageImports` (check current docs).
- `next/dynamic` or `React.lazy` for editors, charts, PDF viewers. In the App Router, `ssr: false` is rejected inside a
  Server Component; declare that dynamic import in a client file.
- Keep dynamic `import()` specifiers explicit per branch so the bundler can trace them.
- Load analytics and chat after hydration (`next/script`, `afterInteractive` or `lazyOnload`).

## Next.js caching and requests (16.x, check current docs)

- `revalidateTag(tag, profile)` takes a cache-life profile as second argument (`'max'` for stale-while-revalidate); the
  one-argument form is deprecated. In a Server Action that must show the user their own write, use `updateTag(tag)`.
- With `cacheComponents: true`, caching is opt-in through `"use cache"`. Never cache a function that reads one user's
  data under a key that omits the user.
- `params`, `searchParams`, `cookies()`, `headers()` are async and must be awaited.
- `proxy.ts` (exported function `proxy`, Node runtime) replaces `middleware.ts`, which is deprecated but still used
  for Edge. Do not report `proxy.ts` as a misnamed middleware.
- `after()` runs logging or analytics after the response; it is not a durable queue.

## Render cost

- Keep fast-changing state in the lowest component that needs it; pass expensive subtrees as `children` so they do not
  re-render with the parent.
- `useTransition` or `useDeferredValue` keeps typing responsive during a heavy update. Deferring only helps if the slow
  child is memoized (by you or the compiler).
- A new `[]` or `{}` default on each render defeats `memo`: hoist it (`const NONE: Item[] = []`).
- Read a store value inside the handler (`store.getState()`) when nothing on screen depends on it.
- Split context by change frequency and keep the provider value stable.
- High-frequency values that drive no markup (pointer position, timers) live in a ref.

## DOM, hydration and loops

- Long lists: virtualize, or `content-visibility: auto` with `contain-intrinsic-size`. Virtualizing hides rows from
  find-in-page and can break screen reader counts.
- Server and client first render must match: no `Date.now()`, random values or `localStorage` during render. Read them
  after mount, or with `use(browser())` (`browser` from `react-dom`, 19.3) under Suspense. `suppressHydrationWarning` covers one element's own
  text and attributes, not its descendants.
- Theme flash: a small inline script before hydration; under a Content Security Policy it needs a nonce or hash.
- Passive listeners for `scroll`, `touchstart`, `wheel` unless the handler must call `preventDefault()`.
- Loop work (`Map`/`Set` instead of `find` in a loop, hoisted `RegExp`) only after a profile points at it.
