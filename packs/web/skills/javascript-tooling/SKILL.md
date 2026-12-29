---
name: javascript-tooling
description: "Use when configuring or debugging a JavaScript or TypeScript toolchain: Vite or Turbopack builds, env variables, a slow dev server, a bundle that works in dev and breaks in build, moving to Bun, flaky Playwright runs, or `as` casts in test data. Covers bundler config, publishing a library, Bun runtime and package manager, Playwright suites and shoehorn. Not for React code and component tests (`react`) or Vue and Angular (`vue-and-angular`)."
---

# JavaScript tooling

One idea: know which tool runs each step (run, type-check, bundle, test), because a fast tool that strips types or serves unbundled code proves less than it seems.

> **Kind:** reference and procedure, model-invoked. **Role:** build and test engineer; every fix is shown by the command that failed now passing.

## 1. Identify the tools in use

Read `package.json` scripts and `engines`, the lockfile (which package manager), the bundler config and CI. Use what is there; switching runtime, package manager or bundler is its own change and needs the user's agreement. Installing packages or browsers does too when not already part of the task.

Done when: you can name the command and tool behind run, type-check, build and test.

## 2. Keep the gates a fast tool skips

Vite, Turbopack's transforms, Bun and esbuild-style tools remove types without checking them. CI runs `tsc --noEmit` (or `vue-tsc`, or a framework build that type-checks) as its own step. A dev server that works is not evidence for the production build: build and run the built output.

Done when: type check and production build ran and their output was read.

## 3. Treat client configuration as public

Anything inlined into a browser bundle (`VITE_*`, `NEXT_PUBLIC_*`, `define`) is readable by every visitor. Secrets stay on a server. If one has shipped, removing it is not enough: tell the user to rotate it.

Done when: the built output holds no secret (search the output folder for a known fragment).

## 4. Work from the matching reference

- Read [references/vite-and-turbopack.md](references/vite-and-turbopack.md) when configuring or debugging Vite or the Next.js bundler.
- Read [references/playwright.md](references/playwright.md) when writing end-to-end tests or fixing flaky ones.
- Read [references/bun-and-test-data.md](references/bun-and-test-data.md) when using or adopting Bun, or replacing `as` casts in tests with shoehorn.

Done when: the failing or new behavior is reproduced before the change and passes after it.

## Gotchas

- `bun test` runs Bun's runner; `bun run test` runs the `test` script. In a Vitest or Jest project they differ.
- Vite 8 bundles with Rolldown: the object form of `manualChunks` is gone.
- Next.js 16 uses Turbopack for `dev` and `build`; `--webpack` opts out.
- Env values are strings: `"false"` is truthy.
- Bun skips dependency lifecycle scripts unless the package is trusted; a native module that "installed" can fail at run time.
- A test made to pass by a retry, a sleep or a longer timeout is still flaky; find what it raced.

## Quick Decision Checklist

- [ ] Existing toolchain kept, or the switch agreed
- [ ] Type check runs separately from transpilation
- [ ] Production build exercised, not only dev
- [ ] No secret in client-visible variables or output
- [ ] Lockfile committed; CI installs with it frozen

Sources: [references/sources.md](references/sources.md), read when auditing where a rule came from.
