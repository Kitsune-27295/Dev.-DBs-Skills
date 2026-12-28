---
name: react
description: "Use when writing, reviewing, testing or speeding up React or Next.js code, or when a component re-renders too much, an effect loops, a page loads slowly, a form or dialog is unusable by keyboard, or a component test is flaky. Covers state and effects, Server Components and Server Actions, Suspense, waterfalls, bundle weight, accessibility and Testing Library. Not for Vue or Angular (`vue-and-angular`), build tools or Playwright suites (`javascript-tooling`)."
---

# React

One idea: state has one owner and everything else is computed; fix network and bundle cost before render cost; every server function is a public endpoint.

> **Kind:** reference and procedure, model-invoked. **Role:** implementer or reviewer; findings cite the file and the observed behavior.

## 1. Read the project's versions

Check `package.json` for `react`, `next`, the React Compiler, the data library and the test runner. As of December 2026: React 19.3, Next.js 16.x. `useEffectEvent` and `<Activity>` need 19.2; `<ViewTransition>` is stable from 19.3. Check current docs for anything version-bound, and follow the project's existing libraries.

Done when: the versions that decide which APIs are allowed are known.

## 2. Place state and effects

- Compute derived values during render. An effect that only copies props or state into state is a bug waiting to desync.
- Reset a subtree on identity change with `key={id}`, not with an effect.
- What a user did goes in the event handler; an effect only synchronizes with something outside React, and returns its cleanup.
- Server data belongs to the framework loader or a query library, not `useEffect` plus `fetch` (races, no cache, no dedupe).
- Local, then lifted, then context (rarely changing values), then an external store (frequent, wide updates). Select narrowly from stores.
- `useEffectEvent` is for event-like logic fired by an effect: keep it out of dependency arrays, never pass it to another component, never use it to silence the linter.
- With the React Compiler on, do not add `useMemo`/`useCallback`/`memo` by habit. Without it, memoize only for a measured cost or an identity a dependency needs.

Done when: each piece of state has one owner and no effect only mirrors other state.

## 3. Guard the server boundary

- Every exported `'use server'` function is callable by anyone with an HTTP client: authenticate, authorize the specific record, and validate the arguments inside it. Layout, page or `proxy` checks do not cover it.
- Client components receive only the fields they render; never a whole database row. Mark data modules `import 'server-only'`.
- No per-request data in module variables: the server process is shared between users. Cache keys for user data include the user or tenant.
- A `'use client'` file cannot declare a server action inline; put it in a `'use server'` module and import it.

Done when: each action names its authorization check and each cross-boundary prop is used.

## 4. Speed it up in this order

1. Request waterfalls. 2. Client bundle. 3. Server work and serialization. 4. Re-renders. 5. DOM and loops.

Read [references/performance-and-server.md](references/performance-and-server.md) when a page or interaction is slow, or when touching Next.js caching, Suspense or Server Actions.

Done when: a number measured before and after (network waterfall, bundle report, Profiler or Web Vitals) shows the change; without one, report the speedup as unverified.

## 5. Check accessibility and test behavior

Native elements first: `<button>`, `<a href>`, `<label htmlFor>`, `<dialog>` with `showModal()`. Query tests by role and label, mock the network rather than React, and put layout, scrolling, async Server Components and multi-page flows in a real browser.

Read [references/testing-and-accessibility.md](references/testing-and-accessibility.md) when building forms or widgets, or writing or fixing component tests. Test first per `test-driven-development`.

Done when: the flow works by keyboard alone and the new test failed before the fix.

## Gotchas

- `{count && <Badge />}` renders `0`. Use `count > 0 && ...`.
- Error boundaries miss errors from event handlers, timers and plain promises. Errors thrown inside a `startTransition` action do reach them.
- State set after `await` inside `startTransition` is no longer part of the transition; wrap it in another `startTransition` (React 19, check current docs).
- A component declared inside another component remounts on every render and loses its state.
- `key={index}` moves state to the wrong row after insert, delete or sort.
- `<Activity mode="hidden">` keeps state and DOM but runs effect cleanups. A `<video>` or `<audio>` keeps playing unless a layout-effect cleanup pauses it.
- `React.cache` lasts one server request and compares arguments by identity, so a fresh object literal never hits.
- Next.js dispatches Server Actions from one client one after another: `Promise.all` over actions does not parallelize (check current docs).

## Quick Decision Checklist

- [ ] No effect that only derives state; every subscription cleaned up
- [ ] Each server action authorizes and validates inside itself
- [ ] No independent awaits in series; slow parts behind `<Suspense>`
- [ ] Labels, roles and focus verified by keyboard
- [ ] Tests assert what a user sees; unmocked requests fail

Sources: [references/sources.md](references/sources.md), read when auditing where a rule came from.
