# Vite and Turbopack

## Contents
- Env variables
- Vite 8 changes
- Dev against build
- Library mode and deploy
- Next.js with Turbopack

## Env variables (Vite, check current docs)

- Precedence, later wins: `.env`, `.env.local`, `.env.[mode]`, `.env.[mode].local`; variables already in the process
  environment beat files. `*.local` belongs in `.gitignore` (verify it is).
- `loadEnv(mode, root)` returns `VITE_` values only. A third argument of `''` returns everything; never feed that
  into `define`. `envPrefix: ''` is refused for the same reason.
- Values are fixed at build time. One image for several environments needs a runtime config endpoint or file.

## Vite 8 changes

- Rolldown bundles; Oxc transforms and minifies; Lightning CSS minifies CSS.
- `build.rollupOptions` is now `build.rolldownOptions` (old name deprecated). Object `output.manualChunks` is removed,
  the function form deprecated in favor of Rolldown's `codeSplitting`.
- CommonJS default imports are interpreted consistently; a package that changes shape after upgrading can be
  confirmed with the temporary `legacy.inconsistentCjsInterop: true`.
- `esbuild` options are converted to `oxc`; not every option maps.
- Read the migration guide for the target major before upgrading; on 7 or older use that version's option names.

## Dev against build

| Symptom | Check |
|---|---|
| Types broken but build passes | add `tsc --noEmit` or `vite-plugin-checker` |
| Stale or phantom dependency errors | delete `node_modules/.vite` or start with `--force` |
| Linked or CommonJS dependency fails in dev | `optimizeDeps.include` |
| Workspace file outside root refused | add only that directory to `server.fs.allow` |
| Unreachable from a container | `server.host: true` (also exposes it on the LAN) |
| Slow cold load | barrel files, then `server.warmup`, then `vite --profile` |
| Fails only in SSR | `ssr.noExternal` for packages Node cannot load |

`server.proxy` exists in dev only: production needs the same routing in the host or reverse proxy. `vite preview` is a
local smoke test, not a production server.

## Library mode and deploy

- `build.lib` emits no `.d.ts`: run `tsc --emitDeclarationOnly` or a declaration plugin.
- Externalize every peer dependency, including subpaths such as `react/jsx-runtime`, or consumers get two copies.
- Publishing to a registry needs the user's authorization; inspect `npm pack --dry-run` first.
- After a deploy, open sessions request old chunk names: keep previous assets for a while and handle
  `vite:preloadError` with a reload.
- Production source maps expose source: leave off, or upload them to the error tracker and do not serve them.

## Next.js with Turbopack (16.x, check current docs)

- Default for `next dev` and `next build`. `--webpack` opts out per command.
- With a custom `webpack` config (a plugin may add one), `next build` fails on purpose. Move it to the top-level
  `turbopack` key (formerly `experimental.turbopack`) or keep `--webpack` and say why. `next build --turbopack`
  builds anyway and ignores the `webpack` config, so check what it did before using that.
- `next lint` was removed; run ESLint or Biome directly, `next build` does not lint.
- Node 20.9 or newer. Dev and build use separate output directories.
- `proxy.ts` replaces `middleware.ts` whatever the bundler; see `react`.
