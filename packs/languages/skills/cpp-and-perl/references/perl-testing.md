# Perl testing

`Test::More` ships with Perl; `Test2::V0` (from `Test2-Suite`) and `Test::MockModule` are separate installs. Keep the project's library.

## prove

```bash
prove -l t/unit/user.t        # -l adds lib/ to the include path
prove -lr -j8 t/              # recursive, parallel
prove -lr --state=save t/       # record results first
prove -l --state=failed,save t/ # rerun failures; runs nothing without saved state
```

A `.proverc` can hold `-l`, `-r` and similar. JUnit output needs `TAP::Formatter::JUnit`. Parallel runs need tests that do not share databases or files.

## Assertions

- End every file with `done_testing` (or a plan); a script that dies early must not look complete.
- `Test::More`: `is`, `is_deeply`, `like`, `isa_ok`; `SKIP:` for missing services, `local $TODO` for known failures.
- `Test2::V0`: `dies { ... }` returns the error, `lives { ... }` a boolean, `warns { ... }` a warning count.
- In `is($got, hash { field name => 'A'; etc(); })`, `etc()` allows extra fields and `end()` rejects them. With neither, `is` still passes extras but prints a notice that this will become a failure, so write one of the two. Same for `array` and `bag`; `like` is the relaxed form. Check this against the installed version.

```perl
is($user->to_hash, hash { field name => 'Alice'; etc(); }, 'has name');
```

## Mocks

- `my $mock = Test::MockModule->new('My::API'); $mock->redefine(fetch => sub { ... });` restores when `$mock` leaves scope. `redefine` fails for a misspelled sub; `mock` creates it silently.
- A function imported into another package must be mocked in that package.
- Never assign to a glob without `local`.
- Mock the boundary (network, clock, mail), not the code under test. An in-memory SQLite handle is fine for plain SQL, not for engine-specific behavior.

## Coverage

`cover -test` (from `Devel::Cover`) deletes the old database and runs `make test`, so generate the `Makefile` first (`perl Makefile.PL`); without one it reports nothing. A project that only uses `prove`: `cover -delete`, `HARNESS_PERL_SWITCHES=-MDevel::Cover prove -lr t/`, `cover`. `cover -report html` renders the result. A gate that greps the first percentage on the `Total` line checks statement coverage only; name the metric you gate on.
