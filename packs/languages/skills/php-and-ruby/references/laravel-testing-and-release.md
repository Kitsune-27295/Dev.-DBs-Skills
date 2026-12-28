# Laravel tests and release checks

## Contents
- The database trap
- Test tools
- Checks before merge
- Before deploy

## The database trap

`phpunit.xml` environment values are ignored when `bootstrap/cache/config.php` exists, so `RefreshDatabase` can wipe the database that was cached. Run `php artisan config:clear` before tests, and confirm the test connection name before the first run.

SQLite in memory is fast but differs from MySQL and PostgreSQL in types, constraints and JSON; test engine-specific behavior on the real engine.

## Test tools

- Factories with states (`User::factory()->admin()`); `make()` does not persist.
- `actingAs`, `withToken`, `getJson`; `assertForbidden`, `assertSessionHasErrors`, `assertDatabaseHas`, `assertSoftDeleted`.
- Call `Event::fake()` after creating factory data: it also silences model events that factories may rely on.
- Queued mail is asserted with `Mail::assertQueued`, not `assertSent`.
- `Http::fake` plus `Http::preventStrayRequests()`; an error status does not throw unless the code calls `throw()`. A retry test is real only if the code retries.
- `Queue::fake`, `Notification::fake`, `Storage::fake('local')`, `UploadedFile::fake()->image()` (needs GD).
- Cover: guest, owner, other user, invalid input, second delivery of a job.

## Checks before merge

```bash
composer validate
composer audit
vendor/bin/pint --test
vendor/bin/phpstan analyse        # or the project's Psalm
php artisan config:clear
php artisan test --coverage --min=80   # needs Xdebug (XDEBUG_MODE=coverage) or PCOV
```

Use the project's own coverage target; 80 is only an example. Under Sail prefix commands with `./vendor/bin/sail`.

## Before deploy

- `php artisan migrate:status` and `migrate --pretend` read the configured database: confirm which one. Review drops, renames and locking changes; a `down()` method does not restore dropped data, so require a backup.
- Build caches (`config:cache`, `route:cache`, `view:cache`) to prove they compile, then `php artisan optimize:clear` in a development checkout.
- Check `schedule:list`, `queue:failed`, writable `storage/` and `bootstrap/cache/`, and `horizon:status` if Horizon is installed. Restart workers on deploy (`queue:restart`) or they keep old code.
- A queue probe job runs only on staging, on a dedicated queue with a non-`sync` driver.
- Deploying, migrating and restarting need the user's authorization.
