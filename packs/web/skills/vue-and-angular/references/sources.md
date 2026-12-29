# Sources

`E` is `upstream/ecc/skills`, MIT (`upstream/ecc/LICENSE`). Text is rewritten.

| Path | Contributed | Licence |
|---|---|---|
| `E/vue-patterns/SKILL.md` | composables, stores, router, 3.5 APIs, anti-patterns | MIT |
| `E/nuxt4-patterns/SKILL.md` | hydration, data fetching, route rules, lazy hydration | MIT |
| `E/ui-to-vue/SKILL.md` | screenshot grouping, asset precedence, privacy gate; its third-party converter CLI is not recommended (unvetted) | MIT |
| `E/angular-developer/SKILL.md` | version-first rule, CLI choice, build check, anti-patterns | MIT |

Rows below are under `E/angular-developer/references/`.

| Path | Contributed | Licence |
|---|---|---|
| `angular-animations.md` | `animate.enter`/`leave`, legacy deprecation | MIT |
| `angular-aria.md` | pattern list and styling by ARIA state | MIT |
| `cli.md` | `ng add`, `ng update`, build default | MIT |
| `component-harnesses.md` | harness loader | MIT |
| `component-styling.md` | encapsulation, `::ng-deep` | MIT |
| `components.md` | control flow rules | MIT |
| `creating-services.md`, `di-fundamentals.md` | root services, injection sites | MIT |
| `data-resolvers.md` | resolver blocking and errors | MIT |
| `define-routes.md`, `loading-strategies.md` | match order, lazy loading | MIT |
| `defining-providers.md`, `hierarchical-injectors.md`, `injection-context.md` | providers, lookup, context | MIT |
| `e2e-testing.md` | nothing beyond `javascript-tooling` | MIT |
| `effects.md`, `linked-signal.md`, `signals-overview.md`, `resource.md` | signal rules | MIT |
| `host-elements.md`, `inputs.md`, `outputs.md` | host bindings, signal inputs and outputs | MIT |
| `mcp.md` | CLI MCP server and read-only flag | MIT |
| `navigate-to-routes.md`, `show-routes-with-outlets.md`, `router-lifecycle.md` | nothing: ordinary API use a model already knows | MIT |
| `reactive-forms.md`, `template-driven-forms.md` | form choice, `setValue`/`patchValue`, `name` | MIT |
| `signal-forms.md` | signal form pitfalls | MIT |
| `rendering-strategies.md` | rendering choice | MIT |
| `route-animations.md`, `route-guards.md` | view transitions, guard returns | MIT |
| `router-testing.md` | router harness | MIT |
| `tailwind-css.md` | Tailwind 4 setup | MIT |
| `testing-fundamentals.md` | act, wait, assert | MIT |

## Where sources were wrong or dated

- Signal forms and `resource` called experimental: stable in Angular 22.
- `@use 'tailwindcss'` in SCSS: Tailwind 4 does not support Sass preprocessing.
- `RouterTestingHarness.getHarness` does not exist; use its route element accessors.
- `v-if` with `v-for` called ambiguous: Vue 3 defines `v-if` as higher priority.

## Checked on the web (December 2026)

- https://blog.ninja-squad.com/2026/06/03/what-is-new-angular-22.0 (secondary)
- https://angular.dev/guide/signals/resource, https://angular.dev/guide/forms/signals/form-submission
- Searches (secondary): Nuxt 4 shared keys and shallow data, Nuxt 3 end of life, Nuxt 5 alpha, Vue 3.6 status.

## Executed 2026-12-29

`node:24-bookworm-slim`. Angular 22.3: the signal-form and `linkedSignal` snippets (test and `ng build`), `ng add
tailwindcss`, `ng update`, `ng generate`, `ng mcp --help`. Nuxt 4.7.1: the data-fetching snippet (build and
server render). Not run: Pinia, router guards, test utilities.
