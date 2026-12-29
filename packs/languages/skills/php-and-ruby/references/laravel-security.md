# Laravel security

Laravel 11 and later unless said; check current docs.

## Contents
- Production settings
- Authentication and sessions
- Authorization
- Data and output
- API, uploads, jobs

## Production settings

- `APP_DEBUG=false`, `APP_ENV=production`, `APP_KEY` set once and kept secret; `.env` never committed. Check at boot with `config()`, not `env()`.
- Behind a load balancer, set trusted proxies to its addresses (`$middleware->trustProxies(at: [...])` in `bootstrap/app.php`); `*` lets a client spoof `X-Forwarded-*` if it can reach the app directly. `URL::forceScheme('https')` fixes generated links but does not redirect HTTP.
- Session cookies secure, HTTP-only, `same_site` lax or strict.
- Security headers in middleware: CSP, `nosniff`, `frame-ancestors`, HSTS, referrer policy. Do not add the obsolete `X-XSS-Protection` filter.

## Authentication and sessions

- Use the framework starter or Sanctum (own SPA and tokens); Passport for OAuth2 clients.
- Regenerate the session on login; invalidate and regenerate the CSRF token on logout.
- Throttle login and password reset by account and IP (`RateLimiter::for` in a provider). `Password::min(12)->uncompromised()` calls an external breach service.
- Sanctum tokens do not expire unless `expiration` is set. Give tokens abilities and check them server-side; an ability does not replace the ownership policy.

## Authorization

- Policies are discovered by naming convention. Call `Gate::authorize('update', $post)`, use `can:` middleware, or `authorize()` in the form request. The base controller of new apps has no `$this->authorize` unless the trait is added.
- `Route::scopeBindings()` ties a child to its parent only; still check the parent belongs to the user.
- `Gate::before` returning `true` overrides every policy; return `null` otherwise.

## Data and output

- `$fillable` lists safe columns; never add role or ownership flags. `$guarded = []` plus `$request->all()` is the classic takeover. `Model::preventSilentlyDiscardingAttributes()` in development.
- `whereRaw('email = ?', [$v])`; `orderBy($userInput)` is injectable through the identifier.
- `$hidden` secrets and use API resources. Casts `hashed` and `encrypted` protect stored values.
- In script blocks use `Js::from($data)` or `@js`. To allow user HTML, sanitize with a maintained purifier and an allowlist; `strip_tags` is not a sanitizer, and `sanitize_html` is not a built-in rule.
- Exclude only signed webhook routes from CSRF, never all of `api/*` when cookie auth applies, and verify the webhook signature.
- CORS: explicit origins; never `*` with credentials.

## API, uploads, jobs

- Uploads: `file`, `mimes`, `extensions`, `max`, image `dimensions`; store on a private disk under generated names. Authorize first, then issue a short temporary URL, for a path looked up from a record the user owns, never a path taken from the request.
- Jobs carrying sensitive data implement `ShouldBeEncrypted`.
- Log authentication failures and role changes to their own channel without passwords, tokens or card data.
- `composer audit` in CI; commit `composer.lock`; deploy with `composer install`, never `update`.
