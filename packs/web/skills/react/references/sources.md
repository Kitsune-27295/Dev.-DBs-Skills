# Sources

`A` is `archive/skills/01-dev/engineering-security/react-nextjs-performance`. Licence MIT for each row (repository
`LICENSE` for `A`, `upstream/ecc/LICENSE` for ECC). Text is rewritten; snippets are new.

| Path | Contributed | Licence |
|---|---|---|
| `A/SKILL.md` | priority order, server boundary gates, `0` rendering, sequential action dispatch | MIT |
| `A/references/waterfalls-bundles-and-rsc.md` | waterfalls, bundle, serialization, passive listeners | MIT |
| `A/references/rerenders-dom-and-hooks.md` | derived state, transitions, hydration, loop rules | MIT |
| `A/references/sources.md` | its note that the Vercel rule pack had no confirmed licence on 2026-12-17; only ideas taken | MIT |
| `A/references/trigger-evals.md` | nothing: eval prompts for the old description | MIT |
| `upstream/ecc/skills/react-patterns/SKILL.md` | state location, boundaries, Suspense and error boundaries, form actions | MIT |
| `upstream/ecc/skills/react-performance/SKILL.md` | category order and pitfalls (says it adapts Vercel's MIT rules) | MIT |
| `upstream/ecc/skills/react-testing/SKILL.md` | query priority, userEvent, MSW, browser boundary | MIT |
| `upstream/ecc/skills/frontend-a11y/SKILL.md` | label, error, focus and widget checks | MIT |
| `upstream/ecc/skills/frontend-patterns/SKILL.md` | composition, virtualization, error boundary; its hand-rolled fetch hook not adopted | MIT |

## Where sources were wrong or conflicted

- `<Activity>` hidden mode "keeps effects mounted" (ECC performance): React 19.2 unmounts effects. Chose React's post.
- Error boundaries never catch async errors (ECC patterns): transition actions are the exception.
- A server action declared inside a `'use client'` file (ECC patterns) does not compile.
- Coverage percentages and barrel-import millisecond savings: untraceable, dropped.

## Checked on the web (December 2026)

- https://react.dev/blog/2025/10/01/react-19-2 and https://react.dev/blog/2026/09/09/react-19-3
- https://nextjs.org/blog/next-16 (caching APIs, `proxy.ts`, async request APIs); a search showed 16.5 as latest.

Run locally: the unhandled-rejection behavior (Node 26).

## Executed 2026-12-29

In `mcr.microsoft.com/playwright:v1.58.2-noble` (Node 24.13): the promise snippet, and the Testing Library snippet
with React 19.3.1, Vitest 5.1.2, jsdom and jest-dom. Not run: Next.js APIs.
