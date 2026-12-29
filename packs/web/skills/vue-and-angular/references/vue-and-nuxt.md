# Vue 3 and Nuxt 4

## Contents
- Reactivity
- Components and composables
- Pinia and router
- Nuxt data fetching
- Nuxt rendering
- Tests

## Reactivity

- `ref` for values that get replaced; reassigning a `reactive` variable disconnects its readers.
- Templates unwrap top-level refs only; refs inside arrays or `Map`s are not unwrapped in script or template.
- `watch` needs a source function for a prop or property: `watch(() => props.id, load)`. It is shallow unless `deep`.
  A destructured prop (3.5+) is watched the same way: `watch(() => id, load)`.
- `shallowRef` for large data replaced as a whole; mutating it does not update the view (`triggerRef` if you must).
- `onWatcherCleanup` must be called before the first `await` in the callback.

## Components and composables

- Do not mutate props, including nested fields of an object prop; emit, or use `defineModel`. A `defineModel` default
  that the parent does not know about leaves parent and child out of sync.
- A composable accepts `MaybeRefOrGetter` and reads it with `toValue` inside the watcher or computed.
- Cleanup with `onScopeDispose` (also works outside components); lifecycle hooks registered after an `await` in a
  plain async function are lost.
- `KeepAlive` components do not unmount: use `onActivated` / `onDeactivated` for polling.
- `v-html` only with sanitized or trusted input.

## Pinia and router

- Setup stores return every piece of state (needed for SSR and devtools) and have no built-in `$reset`.
- Route param changes reuse the component: watch `route.params.id`, do not load only in setup.
- Guards return `false` or a location. A `?redirect=` value is attacker-controlled: accept only same-app paths
  (starts with `/`, not `//`).

## Nuxt data fetching (4.x, check current docs)

- Page data: `useFetch` / `useAsyncData`, which pass the server result to the client. A bare `$fetch` in setup runs
  twice. User-triggered writes: `$fetch` in the handler, not `useFetch`.
- `data` is a shallow ref: replace the object instead of mutating nested fields, or set `deep: true`.
- Calls with the same key share `data`, `error` and `status`; their handler and options (`deep`, `transform`, `pick`,
  `default`) must agree. Put route params in the key.
- During SSR a relative `$fetch` does not carry the visitor's cookies; use `useRequestFetch()` for authenticated data.
- Non-blocking data: `lazy: true`, and render the `status === 'pending'` state.

```ts
const route = useRoute();   // Nuxt's, not vue-router's
const { data, status, error } = await useAsyncData(
  () => `article:${route.params.slug}`,
  () => $fetch(`/api/articles/${route.params.slug}`),
);
```

## Nuxt rendering

- Hydration mismatch sources: time, randomness, `window`, storage, locale formatting, `route.fullPath` (the fragment
  never reaches the server). Use `onMounted`, `<ClientOnly>` or a `.client.vue` file; `ssr: false` is the last resort.
- `routeRules` per route group: `prerender`, `swr`, `isr` (platform support needed), `ssr: false`, `cache`. A shared
  cache on a page or API that varies by user serves one user's data to another.
- `runtimeConfig.public` ships to the browser; everything else stays server-side. Override at run time with `NUXT_`
  environment variables.
- Validate server route input (`getValidatedRouterParams`, `readValidatedBody`).
- `Lazy` prefix plus `v-if` delays a chunk; `hydrate-on-visible` and similar delay hydration, and a changed prop
  hydrates at once.

## Tests

Vitest with Vue Test Utils; `setActivePinia(createPinia())` per test, or `createTestingPinia` (its actions are stubbed
by default). `await` `trigger` and `setValue`; use `flushPromises` for pending requests.
