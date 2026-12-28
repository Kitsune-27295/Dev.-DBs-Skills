---
name: vue-and-angular
description: "Use when building, reviewing or debugging a Vue, Nuxt or Angular app, or when a view stops updating, server and client markup differ, a form or route guard misbehaves, or screenshots must become Vue components. Covers reactivity and signals, Pinia, Nuxt data fetching and route rules, Angular dependency injection, forms, routing, SSR and tests. Not for React or Next.js (`react`), build tools or Playwright suites (`javascript-tooling`)."
---

# Vue, Nuxt and Angular

One idea: derive instead of synchronizing, keep the reactive link unbroken, and match the API generation the project is on.

> **Kind:** reference and procedure, model-invoked. **Role:** implementer or reviewer; a claim of "works" needs a build or test run.

## 1. Fix the version before writing code

Read `package.json`. These APIs differ by major or minor version, and mixing generations is the usual failure:

- Angular: standalone is the default from 19; new apps are zoneless from 21; in 22 components default to `OnPush`, and signal forms, `resource` and `@angular/aria` are stable (experimental before).
- Vue: 3.4 `defineModel`; 3.5 destructured props stay reactive, `useTemplateRef`, `onWatcherCleanup`. 3.6 (Vapor) was a release candidate in late 2026.
- Nuxt: 4 is current; 3 reached end of life in July 2026; 5 was in alpha in December 2026.

Check current docs for anything version-bound. Keep the project's existing forms, state and test stack; migrate only when asked.

Done when: the versions are stated and every API used exists in them.

## 2. Keep state derived and connected

- Derived value: `computed` (both frameworks). Writable default that resets with its source: Angular `linkedSignal`, Vue a writable `computed` or a `watch`.
- `effect` / `watch` is for the world outside (storage, DOM libraries, logging), not for copying one reactive value into another.
- Read every dependency before the first `await`; reads after it are not tracked.
- Cancel stale async work (`abortSignal` in Angular loaders, `onWatcherCleanup` with `AbortController` in Vue).

Done when: no watcher or effect exists only to keep two values equal.

## 3. Apply the framework rules

Read [references/vue-and-nuxt.md](references/vue-and-nuxt.md) when the project is Vue or Nuxt.
Read [references/angular.md](references/angular.md) when the project is Angular.
Read [references/angular-forms-routing-testing.md](references/angular-forms-routing-testing.md) when touching Angular forms, routes, SSR or tests.

Done when: the matching file was read and its relevant rules applied.

## 4. Screenshots to components

Group screenshots that are states of one screen (list, empty, loading, detail) into one component. Map controls to the project's UI library, prefer the page's own exported assets over module and global ones, and extract a component only for a region that repeats. A screenshot gives no behavior, data or accessibility: list those as open.

Sending designs to an external model or converter publishes them: get the user's permission first, keep API keys out of the repository, and vet and pin any converter package before running it.

Done when: generated code passes the project's type check and build, and the invented parts are listed.

## 5. Verify

Run the project's type check (`vue-tsc --noEmit`, `ng build`), tests and, for SSR, load the built page and read the console for hydration warnings. UI gates (login, roles) are repeated on the server.

Done when: the commands ran and their output was read.

## Gotchas

- Vue: destructuring a `reactive` object or a Pinia store copies values; use `toRefs` / `storeToRefs`.
- Vue 3: `v-if` is evaluated before `v-for` on the same element, so it cannot see the loop variable.
- Nuxt: a `ref` at module scope is shared by all server requests; use `useState`.
- Angular: a signal is read by calling it, so `@if (flag)` without `()` is always truthy.
- Angular: `inject()` only works in an injection context (field initializer, constructor, factory, functional guard), not in a click handler.
- Angular: `resource.value()` throws in the error state; guard with `hasValue()`.
- Angular: `OnPush` or zoneless views ignore plain field mutation from a timer or subscription; write to a signal.

## Quick Decision Checklist

- [ ] APIs match the installed versions
- [ ] Derived state is computed, not synchronized
- [ ] Server rendering has no per-user module state and no browser-only value in first render
- [ ] Type check, build and tests ran
- [ ] No design or data sent outside without permission

Sources: [references/sources.md](references/sources.md), read when auditing where a rule came from.
