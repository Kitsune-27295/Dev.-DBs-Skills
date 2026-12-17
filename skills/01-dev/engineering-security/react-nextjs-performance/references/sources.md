# Sources

Read when verifying official React and Next.js API documentation or clean-room provenance of rules in `SKILL.md` and `references/`.

| Topic | Source | Retrieved Status |
|---|---|---|
| Next.js Server Actions auth, `React.cache` DAL, `updateTag` / `revalidateTag`, sequential action dispatch | https://nextjs.org/docs/app/guides/authentication and https://nextjs.org/docs/app/building-your-application/data-fetching/server-actions-and-mutations (`search_web` on `nextjs.org`, 2026-12-17) | Verified via `search_web` summary on 2026-12-17 |
| React `useTransition`, `useEffectEvent`, `<Activity mode="hidden">`, CSS `content-visibility` | https://react.dev/reference/react/useTransition , `useEffectEvent`, `Activity` (`search_web` on `react.dev`, 2026-12-17) | Verified via `search_web` summary on 2026-12-17 |
| Rule taxonomy & prioritization structure (8 performance categories) | User-supplied `vercel-react-best-practices` taxonomy outline (`vercel-labs/agent-skills`, GitHub API confirmed `license: null` on 2026-12-17) | Ideas and prioritization taxonomy only; rebuilt clean-room in own words with zero copied upstream text or code |

## Claims Not Adopted Without Environment Verification
- Exact bundle savings and profiling gains vary by bundler version (Turbopack vs Webpack), Next.js minor release (`use cache` flag maturity), and React Compiler adoption in the target repository; always measure with real project builds.
