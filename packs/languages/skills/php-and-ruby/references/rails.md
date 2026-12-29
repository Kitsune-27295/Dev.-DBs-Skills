# Rails (7.1 and 8), with Laravel notes

Check current guides for the installed version.

## Contents
- Structure
- Queries
- Jobs
- Views and Hotwire
- Laravel equivalents

## Structure

- Add `services/`, `forms/` or `queries/` only when the code needs them and the project allows.
- Service for work spanning several records: `Invoices::Create.call(...)`, one purpose, a result object, one transaction. Plain single-record saves stay in the controller and model.
- Form object (`ActiveModel::Model` and `Attributes`) instead of deep nested attributes.
- Callbacks only for data normalization; emails and exports are called explicitly. A concern used by one model belongs in that model.
- `params.require(...).permit(...)` (Rails 8 adds `params.expect`).

## Queries

- `includes` for associations the view reads; `preload` or `eager_load` to force the strategy; `strict_loading` to raise on lazy loads.
- Query objects take a relation (`call(scope: current_user.invoices)`) and return one.
- Exclude with a subquery, not `pluck`, which loads every id into memory:

```ruby
paid = Payment.where(created_at: ..as_of).where.not(invoice_id: nil)
scope.where.not(id: paid.select(:invoice_id))
```

Keep the `nil` filter: SQL `NOT IN` over a list holding one `NULL` returns no rows.

- A counter cache added to a table with rows needs a backfill (`reset_counters`).

## Jobs

- Pass IDs; declare `retry_on` and `discard_on` (`wait: :polynomially_longer` from 7.1).
- Enqueueing inside a transaction can run the job before commit, or for a rolled-back row. Enqueue after commit; the setting for this changed between versions. Solid Queue in its own database is never atomic with app data.
- Idempotency: unique index plus `create_or_find_by!` (a `validates uniqueness` on the same column makes it raise instead). A "completed?" check does not stop two concurrent runs; send the same idempotency key to the external API.
- Derive the key from the business operation, not from `updated_at`, or any touch of the row creates a second export.
- Rails 8 defaults (Solid Queue, Cache, Cable) use the database; choose Sidekiq or Redis for high throughput.

## Views and Hotwire

- A failed form must render with status 422 (`:unprocessable_content`; `:unprocessable_entity` before Rack 3.1, deprecated since), or Turbo ignores the response; redirect after `DELETE` or `PATCH` with `:see_other`.
- Turbo Frames for partial replacement, Streams for server updates, Stimulus for small behaviors. ViewComponent, if used, for view logic that needs tests.

## Laravel equivalents

- Actions or services with `DB::transaction`; `with()` for eager loading; `Model::preventLazyLoading()` outside production.
- Jobs inside transactions: `dispatch(...)->afterCommit()` or the connection's `after_commit`.
- Use `ShouldBeUnique` or a unique key for duplicates; set tries and backoff.
- Choose a global scope or a named scope for one filter, not both; invalidate caches where data changes (cache tags need a driver that supports them).
