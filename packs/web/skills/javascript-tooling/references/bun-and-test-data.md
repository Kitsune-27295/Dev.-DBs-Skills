# Bun, and partial test data with shoehorn

## Contents
- Bun
- Moving a Node project
- shoehorn

## Bun (1.3, check current docs)

- Runs `.ts` directly without type-checking. Loads `.env` files by itself, which Node does not: a script that works
  under Bun can find the variable missing under Node.
- Lockfile is `bun.lock` (text); `bun.lockb` is the older binary one. CI: `bun install --frozen-lockfile`.
- Lifecycle scripts run only for trusted packages. Setting `trustedDependencies` replaces the built-in list, so keep
  the ones still needed. Adding a package there lets it execute code at install: review it first.
- `bun x` fetches and runs a package like `npx`: same care, pin the version.
- Tests import from `bun:test`; the Jest-like API is not complete parity.

## Moving a Node project

Agree the scope first (package manager only is the smallest step). Then: install with Bun, keep one lockfile, run the
existing scripts, type check, tests and build, and check native modules, `node:` APIs the code uses and the deploy
target's Bun support. Keep the Node path until the built app has run on Bun.

## shoehorn (`@total-typescript/shoehorn`, test code only)

For a test that needs three fields of a forty-field type:

| Instead of | Use | Meaning |
|---|---|---|
| `x as Request` | `fromPartial(x)` | any subset, fields given are still type-checked |
| `x as unknown as Request` | `fromAny(x)` | deliberately wrong data |
| complete literal | `fromExact(x)` | requires the full type |

- Never in production code: it hides missing fields from the compiler.
- Find candidates with `grep -rnE '\bas (unknown|any|[A-Z])' --include='*.test.ts' --include='*.spec.ts' .`
  and review each hit: it also matches `import * as React` and renamed imports. `as const` stays.
- If the code under test reads a field you left out, the test fails at run time, not at compile time.
- Installing the dev dependency is a change to agree; run the type check and tests after replacing.
