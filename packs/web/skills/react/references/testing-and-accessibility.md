# Accessibility and component tests

## Contents
- Forms and announcements
- Widgets and focus
- Component tests
- What needs a browser

## Forms and announcements

- Every control has a `<label htmlFor>` (ids from `useId`). A placeholder is not a label. `required` alone is enough;
  adding `aria-required` repeats it.
- Link an error with `aria-describedby` and set `aria-invalid`; on submit, move focus to the first invalid field.
- A polite live region (`role="status"`) must already be in the DOM before its text changes; mounting it together with
  the message may announce nothing. `role="alert"` is for urgent errors.
- A React 19 `<form action={fn}>` resets uncontrolled fields after the action succeeds: return submitted values as
  state and use them as `defaultValue` when the user must keep them.
- Disable the submit control while pending (`useFormStatus`, `useActionState`); the server still has to tolerate a
  double submit.

## Widgets and focus

- Modal: native `<dialog>` with `showModal()` gives an inert background and Escape. A `div role="dialog"` with
  `aria-modal` traps nothing by itself. Name it with `aria-labelledby` and return focus to the opener.
- Custom combobox or listbox: focus stays on the input, and `aria-activedescendant` must point at the highlighted
  option's id, or a screen reader hears nothing while arrows move. Prefer a maintained headless library.
- `div onClick` needs role, `tabIndex={0}` and key handling; a `<button type="button">` needs none of that.
- Do not put `aria-hidden` on anything focusable. No positive `tabIndex`.
- Icon-only control: `aria-label` on the button, `aria-hidden` on the icon. Decorative image: `alt=""`.
- After a client route change, move focus to the new heading unless the router already announces it.
- Honor `prefers-reduced-motion` in CSS; no hook is needed for transitions.

## Component tests (React Testing Library)

- Query priority: role with name, label, text, then test id. `queryBy*` to assert absence, `findBy*` to wait.
- `const user = userEvent.setup()` and `await` every call. With fake timers pass `advanceTimers`, or the test hangs.
- `waitFor` holds one assertion and no side effects; it retries its callback.
- Mock at the network layer with MSW: `server.listen({ onUnhandledRequest: 'error' })`, `resetHandlers()` after each.
- One new `QueryClient` per test with `retry: false`, created outside the wrapper component.
- Automatic unmounting needs a global `afterEach`. With Vitest `globals: false`, call `cleanup` yourself or tests
  see each other's DOM.
- An `act(...)` warning means an update happened after the test stopped looking: await the visible result.
- `axe` (`jest-axe`, `vitest-axe`) finds a subset of barriers; color contrast is not checked under jsdom. Keyboard and
  name checks stay (`verifying-work`).

```ts
// toHaveAccessibleDescription comes from @testing-library/jest-dom (`/vitest` entry under Vitest)
const user = userEvent.setup();
render(<SignupForm />);
await user.click(screen.getByRole('button', { name: /save/i }));
expect(screen.getByLabelText('Email')).toHaveAccessibleDescription(/required/i);
```

## What needs a browser

Layout, scrolling, real focus order, drag and drop, clipboard, downloads, iframes, contrast, and async Server
Components (Vitest and Jest did not render them as of Next.js 16; check current docs). Use Playwright for these; its
suite rules are in `javascript-tooling`.
