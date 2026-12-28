# Sources

Rewritten by task; no text copied. No PHP or Ruby snippet was run (no interpreter available). The Laravel 11 layout, the cached-config database risk, `Event::fake` ordering, Turbo status codes and transaction-enqueue behavior rest on general knowledge; check current docs.

| Source | Contributed | Licence |
|---|---|---|
| `upstream/ecc/skills/laravel-patterns/SKILL.md` | layering, scoped bindings, eager loading, casts, form requests, queues | MIT |
| `upstream/ecc/skills/laravel-security/SKILL.md` | settings, auth, policies, mass assignment, SQL, output, uploads, API. Corrected: old `Kernel` registration, `trusted_proxies` config key, unknown `sanitize_html` rule, URL signed before authorizing, `X-XSS-Protection` | MIT |
| `upstream/ecc/skills/laravel-tdd/SKILL.md` | factories, fakes, HTTP and authorization tests | MIT |
| `upstream/ecc/skills/laravel-verification/SKILL.md` | check order, migration and queue gates. Added clearing the config cache | MIT |
| `upstream/ecc/skills/laravel-plugin-discovery/SKILL.md` | package evaluation criteria only; the third-party MCP setup is product-bound and was not reproduced | MIT |
| `upstream/ecc/skills/rails-patterns/SKILL.md` | services, forms, queries, jobs, Hotwire. Corrected: `pluck` exclusion, `updated_at` in the idempotency key | MIT |
