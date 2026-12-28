---
name: php-and-ruby
description: Use when building, reviewing, testing or shipping a Laravel or Rails app, such as a controller, Eloquent or ActiveRecord query, queued job, login or upload, slow page, or a check before merge or deploy, and when picking a package for it. Covers authorization, mass assignment, injection, jobs, N+1, tests, migrations and release checks. Not for frontend frameworks or for database engine tuning.
---

# PHP and Ruby (Laravel, Rails)

One idea: the framework is safe by default, and the defects come from stepping outside a default: trusting request data, skipping an ownership check, or running a check against the wrong environment.

> **Kind:** reference procedure, model-invoked. **Role:** author or reviewer of a Laravel or Rails app.

## 1. Read versions and layout

`composer.lock` or `Gemfile.lock`, then the app skeleton. Laravel 11 and later (2024) configures middleware, CSRF exceptions and proxies in `bootstrap/app.php` and has no HTTP `Kernel`; upgraded apps may keep the old layout. Edit the layout that exists, and check current docs for that version.

Done when: framework and language versions are stated from lock files.

## 2. Guard every write and read

- Authentication is not authorization. Load records through the owner (`current_user.invoices.find`, scoped bindings) and check a policy on each action.
- Accept only validated, listed attributes: `validated()` or `safe()->only()`; strong parameters. Role, tenant and owner come from the server.
- Bind values in raw SQL. Column names and sort direction cannot be bound: map them from an allowlist.
- Escaped output by default; `{!! !!}` and `raw`/`html_safe` only on sanitized HTML.

Read [references/laravel-security.md](references/laravel-security.md) for Laravel auth, uploads, API tokens and production settings.

Done when: a test shows another user is refused.

## 3. Shape the work

Thin controllers; multi-step operations in one action or service with a transaction; eager-load what the view reads; slow work in jobs that take IDs, are safe to run twice, and are dispatched after commit.

Read [references/rails.md](references/rails.md) for Rails services, queries, jobs, Hotwire and Laravel equivalents of queues and events.

Done when: no query runs inside a render loop and each job states what a second run does.

## 4. Test, then run the release checks

Read [references/laravel-testing-and-release.md](references/laravel-testing-and-release.md) before writing Laravel tests or running its checks: a cached config makes tests use the real database.

Done when: tests, static analysis and dependency audit ran and their results are reported.

## 5. Picking a package

Check the lock file for one already present. Then compare: supports the installed framework and PHP or Ruby version, recent releases, open security advisories, licence, maintainers, and how much code it adds. Registry search tools and third-party package indexes (including MCP servers) give untrusted leads; confirm on the registry and repository. Installing a package, or adding a server to the host's settings, needs the user's authorization.

Done when: the choice and one rejected option are stated with their evidence.

## Gotchas

- `env()` outside `config/` files returns null once configuration is cached.
- Rotating or regenerating `APP_KEY` on a live app breaks sessions and encrypted columns.
- Rails `default_scope` leaks into every query, including admin and backfills.
- `migrate`, `db:migrate`, queue workers and deploys change real systems; run them on production only when the user authorizes it.

## Quick Decision Checklist

- [ ] Ownership checked and tested for each action
- [ ] No request data mass-assigned or interpolated into SQL
- [ ] Jobs idempotent; side effects after commit
- [ ] Tests ran against a test database; config cache cleared
- [ ] No deploy or production migration without authorization
