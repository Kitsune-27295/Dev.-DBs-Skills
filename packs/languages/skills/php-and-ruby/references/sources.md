# Sources

Rewritten by task; no text copied. Snippets were run later (below). The Laravel 11 layout, the cached-config database risk, `Event::fake` ordering, Turbo status codes and transaction-enqueue behavior rest on general knowledge; check current docs.

| Source | Contributed | Licence |
|---|---|---|
| `upstream/ecc/skills/laravel-patterns/SKILL.md` | layering, scoped bindings, eager loading, casts, form requests, queues | MIT |
| `upstream/ecc/skills/laravel-security/SKILL.md` | settings, auth, policies, mass assignment, SQL, output, uploads, API. Corrected: old `Kernel` registration, `trusted_proxies` config key, unknown `sanitize_html` rule, URL signed before authorizing, `X-XSS-Protection` | MIT |
| `upstream/ecc/skills/laravel-tdd/SKILL.md` | factories, fakes, HTTP and authorization tests | MIT |
| `upstream/ecc/skills/laravel-verification/SKILL.md` | check order, migration and queue gates. Added clearing the config cache | MIT |
| `upstream/ecc/skills/laravel-plugin-discovery/SKILL.md` | package evaluation criteria only; the third-party MCP setup is product-bound and was not reproduced | MIT |
| `upstream/ecc/skills/rails-patterns/SKILL.md` | services, forms, queries, jobs, Hotwire. Corrected: `pluck` exclusion, `updated_at` in the idempotency key | MIT |

## Executed 2026-12-29

Images `composer:2` (PHP 8.5.14, Laravel 13.49.0, PCOV, Larastan) and `ruby:latest` (Ruby 4.1.0, Active Record 8.1.4.1, Rack 3.2.9, SQLite).

- Ran: the Laravel check block on a new app, the deploy commands listed, the cached-config risk (tests used the cached database), the Rails query, `create_or_find_by!` with a uniqueness validation, `params.expect`.
- Corrected: the `NOT IN` query returned nothing once a `NULL` id existed; `:unprocessable_entity` is deprecated on Rack 3.1+.
- Not run: Sail, Horizon, Sidekiq, Hotwire in a browser, MySQL or PostgreSQL.
