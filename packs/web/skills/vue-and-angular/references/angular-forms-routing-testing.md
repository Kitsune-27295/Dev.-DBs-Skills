# Angular: forms, routing, rendering, tests

## Contents
- Which form API
- Signal forms
- Routing
- Rendering
- Tests

## Which form API

Existing forms keep their API. New form on a version with stable signal forms (22+): signal forms. Otherwise typed
reactive forms; template-driven (`ngModel`, which needs a `name` inside a form) only for trivial ones.
Reactive: `setValue` needs the whole shape, `patchValue` silently ignores unknown keys, `.value` omits disabled
controls (`getRawValue()` includes them).

## Signal forms (`@angular/forms/signals`, check current docs)

- The model signal is the source of truth; initialize every field (`''`, `0`, `[]`), not `null`/`undefined`.
- The tree is structural; call a node to get its state: `f.email().valid()`, `f().invalid()`. Array length is on the
  tree (`f.items.length`).
- Rules live in the schema (`required`, `email`, `min`, `validate`, `disabled`, `hidden`, `applyEach`, `applyWhen`).
  Schema paths are not signals: read with `valueOf(path)` / `stateOf(path)`.
- With `[formField]`, do not also set `value`, `disabled`, `readonly`, `min` or `max` in the template.
- Async rules use `validateHttp` or `validateAsync` with `params`, `factory`, `onSuccess`, `onError`.
- `submit(form, async () => ...)` marks fields touched, runs the action only when valid and resolves `false` on
  invalid input, returned errors or a submission already running. Server errors are returned from the action.

```ts
userForm = form(this.model, (p) => {
  required(p.email, { message: 'Email is required' });
  email(p.email);
});
save() { return submit(this.userForm, async () => { await this.api.save(this.model()); }); }
```

## Routing

- First match wins; `**` last. `loadComponent` / `loadChildren` for feature areas.
- Guards are functions returning `true`, `false`, a `UrlTree` or `RedirectCommand`. `canMatch` false falls through to
  the next route (it takes a mandatory third parameter in 22). A guard is user experience, not security.
- 22 inherits parent params and data by default (`paramsInheritanceStrategy: 'always'`), with no migration.
- A resolver blocks navigation until it finishes and a failure cancels it: keep it small, show progress from router
  events, and `catchError` into a redirect.
- `withComponentInputBinding()` feeds params and resolved data into `input()`.
- `withViewTransitions()` animations go in global CSS; unsupported browsers just switch.

## Rendering

Client only for signed-in tools, prerender for static content, SSR for dynamic public pages; choose per route. Server
code must not touch `window` or `document`. 22 enables incremental hydration by default. In 22 `HttpClient` uses
`fetch`, so upload progress needs `withXhr()`.

## Tests

- Use the configured runner (new projects use Vitest since 21; older ones Karma or Jest).
- Act, `await fixture.whenStable()`, assert. Avoid forcing `detectChanges` to hide a view that never updates.
- Component harnesses (`TestbedHarnessEnvironment.loader(fixture)`, `loader.getHarness(X.with({...}))`) survive DOM
  refactors; Angular Material ships them.
- Routing: `provideRouter(testRoutes)` and `await RouterTestingHarness.create()`, then
  `harness.navigateByUrl(url, Component)`; read `harness.routeNativeElement`. Do not mock the `Router`.
