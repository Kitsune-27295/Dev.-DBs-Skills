# Re-Renders, DOM Painting, JS Hot Paths & Hook Stability

Read when reducing redundant component re-renders, improving main-thread input responsiveness, optimizing large lists or SVG rendering, or tuning tight JavaScript loops and React 19+ hook dependencies.

## Contents
- 5. Re-render & state transition hygiene
- 6. DOM, SVG & hydration performance
- 7. JavaScript data-path micro-optimizations
- 8. Stable hook & initialization patterns

## 5. Re-render & state transition hygiene

- **Derive during render, never in Effects:** compute filtered lists, full names, or validation flags directly from props/state during render instead of maintaining extra `useState` + `useEffect`.
- **Subscribe narrowly:** extract derived booleans (`const isWide = width > 768`) rather than passing rapidly changing raw pixels down context; do not subscribe a component to state it only reads inside an event callback (read via ref or store `.getState()`).
- **Memoization boundaries that matter:** hoist default non-primitive props (`const NO_ITEMS = []`) outside components; avoid `React.useMemo` overhead on trivial boolean/arithmetic primitives; extract heavy subtrees behind `React.memo` cleanly.
- **Never nest component declarations:** always declare helper components at module top level so React preserves element identity instead of unmounting/remounting on every parent render.
- **Separate urgent from non-urgent updates:** use functional state setters (`setCount(c => c + 1)`), lazy initializers (`useState(() => parseHeavy())`), `startTransition` / `useTransition` for heavy tab switches or filter updates, `useDeferredValue` for expensive downstream displays, and plain refs (`useRef`) for high-frequency transient values (cursor coordinates, animation frame timers).
- **Event logic stays in handlers:** run one-shot form submits, toasts, and analytics inside click/submit handlers; split combined hooks whose dependencies change on different schedules.

## 6. DOM, SVG & hydration performance

- **Offscreen skip & state preservation:** apply CSS `content-visibility: auto` (with `contain-intrinsic-size`) to long scroll lists, and prefer `<Activity mode="hidden">` over conditional unmounting when hidden UI holds state that benefits from background de-prioritization without losing scroll/form inputs.
- **Hoist static JSX & reduce SVG bloat:** lift constant SVG icons or decorative elements outside render; strip excessive coordinate decimal precision from generated SVGs, and animate a wrapper `<div>` rather than animating SVG path attributes when GPU compositing suffices.
- **Zero-flicker hydration:** apply tiny synchronous inline scripts before hydration for user theme/locale storage keys to prevent flashes, use `suppressHydrationWarning` only for intentionally client-differing timestamps/locales, and expose resource hints (`preconnect`/`preload`) + `async`/`defer` on external scripts.

## 7. JavaScript data-path micro-optimizations

Apply only after network and render paths are clean:
- Batch style changes via CSS classes or `cssText` rather than alternating style writes and layout reads (`getBoundingClientRect` inside loops).
- Build `Map` / `Set` indexes once (`O(1)` lookup) instead of calling `.find()` / `.includes()` inside nested loops.
- Combine chained `.filter().map()` iterations over large arrays into a single pass, use `.flatMap()`, and check `.length === 0` or compare array lengths before expensive deep comparisons.
- Hoist constant `RegExp` construction and repeated `obj.nested.field` property lookups out of hot loops, use `toSorted()` for non-mutating sorts, compute `min`/`max` via one linear scan instead of full `.sort()`, cache pure deterministic transforms in module-level `Map`s + storage reads in memory, and defer background telemetry with `requestIdleCallback`.

## 8. Stable hook & initialization patterns

- **`useEffectEvent`:** move callbacks that read fresh theme/callback props out of `useEffect` into `useEffectEvent` and omit the returned event function from the dependency array so connections/subscriptions only reset on true identity keys.
- **Stable callback refs & once-only boot:** store latest callback refs cleanly when integrating non-React imperative APIs, and guard app-wide boot logic (`let initialized = false`) at module scope rather than re-running in strict-mode mounts.
