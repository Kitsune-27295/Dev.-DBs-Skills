# Playwright

## Contents
- Waiting
- Isolation and config
- Flaky tests
- Sensitive flows

## Waiting

- Locators by role, label or test id, and web-first assertions, which retry:
  `await expect(rows).toHaveCount(3)`. `count()`, `isVisible()` and `textContent()` answer once, immediately.
- Register a response wait before the action that causes it, or a fast response is missed:

```ts
const saved = page.waitForResponse((r) => r.url().endsWith('/api/items') && r.ok());
await page.getByRole('button', { name: 'Save' }).click();
await saved;
await expect(page.getByRole('status')).toHaveText('Saved');
```

- `networkidle` is discouraged by Playwright and `waitForTimeout` is a race with a delay. Assert the state you need.
- Clicks already wait for the element to be visible, stable and enabled; a click that does nothing usually hit a page
  not yet hydrated: assert the ready state first.

## Isolation and config

- Each test creates its own data and passes alone and in any order; parallel workers share the backend, so make names
  unique per worker.
- Sign in once in a setup project and reuse `storageState`; that file holds session cookies, so ignore it in git.
- In CI: `forbidOnly`, `trace: 'on-first-retry'`, `webServer` with `reuseExistingServer: !process.env.CI`, upload the
  report `if: always()`. Traces and videos can contain tokens and personal data: limit who reads the artifacts.
- Page objects hold locators and actions; assertions that define the behavior stay in the test.
- Open traces with `npx playwright show-trace`. `browser.startTracing` is a Chromium performance trace, not this.
- Videos and screenshots go to `outputDir`; there is no `videosPath` option in `use`.

## Flaky tests

1. Reproduce: `npx playwright test <file> --repeat-each=20` (add `--workers=1` to compare with parallel).
2. Read the trace of a failing run; name the race or shared data.
3. Fix it. `retries` hides it, and `--fail-on-flaky-tests` keeps retries from turning CI green.
4. If it cannot be fixed now, `test.fixme` with an issue link, and report it; a silently skipped test is lost cover.

## Sensitive flows

- Payments, trading, e-mail or deletion run only against a test environment with test credentials. Guard on the
  target (`baseURL`), not on `NODE_ENV`, which does not describe the server under test. Running against production
  needs the user's explicit authorization.
- Wallets and third parties: stub them (`addInitScript`, `page.route`) with no real keys.
