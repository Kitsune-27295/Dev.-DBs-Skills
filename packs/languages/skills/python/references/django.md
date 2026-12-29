# Django and DRF: data (6.1 and 5.2 LTS current at 2026-12; check current docs)

## Versions that change code
- `CheckConstraint(check=..)` became `condition=` in 5.1; `check=` is removed in 6.0.
- 6.0 needs Python 3.12+, defaults `DEFAULT_AUTO_FIELD` to `BigAutoField`, and adds `django.tasks` (no worker included; built-in backends are for development and tests).
- 6.1 deprecates `EMAIL_*` in favour of `MAILERS`, and no-argument `select_related()`.
- Set `AUTH_USER_MODEL` before the first migration; changing it later is a major data migration.

## Queries
- `select_related` for foreign key and one-to-one, `prefetch_related` for many. Calling `.filter()` on a prefetched relation queries again: use `Prefetch(queryset=..)`.
- Lock in a test with `django_assert_num_queries` / `assertNumQueries`, with more than one row.
- `update()`, `bulk_create()` and `bulk_update()` skip `save()` and save signals, and `update()` leaves `auto_now` fields unchanged.
- Read-modify-write races: use `F()` expressions, a conditional `filter(..).update(..)` whose row count you check, or `select_for_update()` inside `transaction.atomic()` (it raises outside one; SQLite ignores the lock).
- `get_or_create` is only race-safe with a unique constraint.

## Transactions
- Side effects (email, task, webhook) go in `transaction.on_commit`; inside `atomic` they can fire for rolled-back data.
- Catch `IntegrityError` outside the `atomic` block that raised it, or wrap the statement in a nested `atomic`.
- Never call a payment or remote API while holding row locks. Record intent, commit, call with an idempotency key, then record the result.

## Migrations
- Commit them with the model change. `makemigrations --check --dry-run` catches drift; `migrate --plan` and `sqlmigrate` show what will run.
- On large live tables: add columns nullable or with a database default, backfill in batches, then constrain; PostgreSQL indexes use `AddIndexConcurrently` with `atomic = False`.
- Renames and drops break old instances during a rolling deploy: expand, migrate, contract.
- `RunPython` uses `apps.get_model` and states a reverse (or is deliberately irreversible). Dropping data needs the user's authorization and a backup.

## DRF and caching
- List `fields` explicitly; `"__all__"` exposes new columns. Server-owned fields (owner, price, status) are `read_only` and set in `perform_create`.
- Validation lives in serializers or the database; `Model.save()` does not run `full_clean()`.
- Paginate lists with a deterministic order.
- `cache_page` on per-user content leaks it unless the key varies on the user; prefer low-level keys that include tenant and user, and invalidate after commit.
