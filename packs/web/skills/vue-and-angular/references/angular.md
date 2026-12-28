# Angular: CLI, signals, components, DI, styling

## Contents
- CLI
- Signals and resources
- Components
- Dependency injection
- Styling, animation, accessibility

## CLI

- Version asked for: `npx @angular/cli@<major> new <name>`. Otherwise use an installed `ng` (`ng version`), else
  `npx @angular/cli@latest`. Installing or upgrading needs the user's go-ahead.
- `ng add <lib>` runs the setup schematic; `npm install` alone does not.
- `ng update @angular/core @angular/cli` one major at a time, and read the migrations it applied. The 22 migration
  adds `changeDetection: ChangeDetectionStrategy.Eager` to components without one.
- `ng build` defaults to production and type-checks templates; run it after generating code.
- From 20 the generator omits `.component` / `Component` suffixes; follow the workspace convention.
- `npx @angular/cli mcp` serves docs and examples to agents; `--read-only` withholds modifying tools.

## Signals and resources

- `computed` for derived, `linkedSignal` for resettable writable state; `previous` keeps a still-valid choice:

```ts
selected = linkedSignal<Option[], Option>({
  source: this.options,
  computation: (list, prev) => list.find((o) => o.id === prev?.value.id) ?? list[0],
});
```

- `effect` runs for side effects; DOM measurement or mutation uses `afterRenderEffect` with its read and write phases
  (never runs on the server).
- `resource({ params, loader })`: a `params` of `undefined` leaves it idle; pass `abortSignal` to `fetch`; `set` marks
  it `local`; `reload()` re-runs. With `HttpClient` use `httpResource`, which goes through interceptors. Resources
  are for reads, not mutations.
- Expose service state with `asReadonly()`. `untracked()` reads without subscribing.

## Components

- `input()`, `input.required()`, `model()`, `output()` for new code; keep decorators in code that uses them.
- `@for` requires `track`; track a stable id, `$index` only for static lists. There is no `$parent`: alias the outer
  index with `let i = $index`. `@switch` has no fallthrough.
- Host bindings go in `host: {}`; `@HostBinding` / `@HostListener` are legacy. Custom events do not bubble.
- Every component, directive or pipe used in a template must be listed in `imports`.

## Dependency injection

- `providedIn: 'root'` by default; component `providers` for one instance per component; route `providers` for a
  feature. Functions and config use `InjectionToken`; repeated registrations use `multi: true`.
- Lookup goes up element injectors, then environment injectors. `viewProviders` hides a service from projected
  content. Modifiers: `inject(X, { optional, self, skipSelf, host })`.
- Outside a context: `runInInjectionContext(injector, fn)`.

## Styling, animation, accessibility

- Default encapsulation is emulated: global styles still reach in. `::ng-deep` is discouraged; scope it under
  `:host` if unavoidable.
- Tailwind 4: `ng add tailwindcss` (or `tailwindcss`, `@tailwindcss/postcss` and a `.postcssrc.json`), then
  `@import 'tailwindcss';` in a plain `.css` file; Tailwind 4 is not meant to pass through Sass. Projects on
  Tailwind 3 stay on their config until migrated on request.
- Animations from 20.2: CSS with `animate.enter` / `animate.leave`; a `(animate.leave)` handler must call
  `animationComplete()`. `@angular/animations` is deprecated; do not mix both in one component.
- `@angular/aria` supplies headless accordion, listbox, combobox, menu, tabs, toolbar, tree and grid directives: you
  write the CSS against `aria-expanded` / `aria-selected`, and you still test by keyboard. Directive names moved
  during preview, so read the installed package's docs.
