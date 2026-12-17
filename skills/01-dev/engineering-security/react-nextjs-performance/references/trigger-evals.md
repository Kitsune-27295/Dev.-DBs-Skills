# Trigger Evals: `react-nextjs-performance`

> **Scored run, 2026-12-17 (3 runs, 83-skill shuffled catalog, fresh-context `flash` router + deterministic `search_skills`):** should-trigger 2/2 (`rn-1` 3/3, `rn-2` 3/3), near-miss (`rn-nm` -> `typescript-best-practices`) 3/3 avoided false activation.
> **Paired output eval, 2026-12-17 (fresh-context `flash` baseline vs with-skill):** shared checks (IDOR auth inside Server Action, Zod validation, `Promise.all`, removing `useEffect` derived state, barrel import removal, fixing `{items.length && ...}`) passed in both arms and were dropped. Discriminating wins with skill: introduced `'server-only'` `React.cache` DAL, `<Suspense>` streaming boundary, RSC→Client DTO pruning across all props (`stats` & server-formatted `invoices` dates), per-user `revalidateTag` + `after()` audit logging, and `startTransition` non-urgent search filtering.

## Should Trigger
1. "Our Next.js App Router dashboard has slow sequential fetches in page.tsx and large client JS bundles."
2. "Review these Server Actions for auth bypass, unnecessary client props serialization, and cache revalidation."
3. "Why is our React filter input lagging on keystrokes? Clean up useEffect derived state and wasted re-renders."
4. "Refactor barrel imports and split heavy chart/editor libraries with next/dynamic."
5. "How do I use useEffectEvent and Activity without breaking React hook dependencies?"

## Should NOT Trigger (Near Misses)
1. "Enforce discriminated unions, branded IDs, and dependency-cruiser boundaries in our TS monorepo." -> `typescript-best-practices`
2. "Pick an editorial typography pairing and visual art direction for this landing page." -> `frontend-design`
3. "Sequence multi-step SVG morph animations with GSAP timelines." -> `gsap-timeline` or `gsap-plugins`
