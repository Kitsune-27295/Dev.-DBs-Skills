# Sources

`E` is `upstream/ecc/skills` (MIT, `upstream/ecc/LICENSE`); `M` is `upstream/mattpocock-skills` (MIT, its `LICENSE`).
Text is rewritten.

| Path | Contributed | Licence |
|---|---|---|
| `E/vite-patterns/SKILL.md` | env exposure, dev against build, library mode, container and monorepo settings | MIT |
| `E/nextjs-turbopack/SKILL.md` | Turbopack default, `proxy.ts` naming | MIT |
| `E/bun-runtime/SKILL.md` | lockfile names, commands, when to move | MIT |
| `E/e2e-testing/SKILL.md` | layout of config, flake and artifact handling, money-flow guard | MIT |
| `E/coding-standards/SKILL.md` | nothing: generic naming, immutability and style advice a model already follows | MIT |
| `M/skills/misc/migrate-to-shoehorn/SKILL.md` | the three functions, test-only rule, migration search | MIT |
| `M/skills/misc/migrate-to-shoehorn/agents/openai.yaml` | nothing: host display metadata | MIT |

## Where sources were wrong or dated

- `manualChunks` object form under `rolldownOptions`: removed in Vite 8.
- `--no-turbopack`: the flag is `--webpack`.
- `videosPath`, and `browser.startTracing` presented as test traces: not the test runner's options.
- `networkidle` waits and reading `count()` in assertions: replaced by web-first assertions.
- Guarding a trading test with `NODE_ENV`: it says nothing about the target server.
- The shoehorn search pattern ` as [A-Z]` misses `as unknown`/`as any` and hits namespace imports.

## Checked on the web (December 2026)

- https://vite.dev/guide/migration
- https://nextjs.org/blog/next-16
- https://nextjs.org/docs/app/guides/upgrading/version-16 (custom `webpack` config fails the build)
- https://bun.com/docs/pm/lifecycle
- https://playwright.dev/docs/api/class-page#page-wait-for-load-state

Run locally (Bun 1.3.14, Node 26): `bun test` against `bun run test`, no type check on `bun` run, `.env` autoload,
and the search pattern.

## Executed 2026-12-29

Containers `oven/bun:1.3` (Bun 1.3.14), `node:24-bookworm-slim` (Vite 8.4.6) and
`mcr.microsoft.com/playwright:v1.58.2-noble`: frozen lockfile, `bun test` against `bun run test`, `.env` loading,
shoehorn type check and search pattern, env precedence, `loadEnv`, refused empty `envPrefix`, `vite --profile`,
`vite preview`, `npm pack --dry-run`, the Playwright snippet (20 repeats), `show-trace --help`.
Not run: Next.js with Turbopack, Vite library mode.
