# pytest (9.x current at 2026-12; check current docs)

## Traps
- `pytest.raises(match=..)` is a regular expression search: `re.escape` literal messages. Keep only the raising call inside the block.
- Patch the name where it is looked up (`app.service.send`), not where it is defined.
- Give mocks `autospec=True` (or `create_autospec`) so wrong signatures fail; a plain `Mock` accepts any method and signature, and `mock.assert_called_once` without parentheses checks nothing.
- Async tests need a plugin (`pytest-asyncio` or `anyio`); since pytest 8.4 they fail without one. pytest-asyncio 1.0 removed the `event_loop` fixture.
- Await assertions: `assert_awaited_once_with`.
- Wider-scoped fixtures cannot use narrower ones, and mutable session or module fixtures make tests order dependent.
- Use `tmp_path`, `monkeypatch` (env, cwd, attributes) and `caplog`; do not write fixed files or set `os.environ` directly.
- Control time and randomness by injection; no `sleep` to wait for something.
- Exit code 5 means nothing was collected; a `-k` typo looks like that.

## Django (pytest-django)
- `@pytest.mark.django_db` for database access. The default wraps each test in a transaction, so `on_commit` callbacks do not run: use `django_capture_on_commit_callbacks`, or `transaction=True` for real commit and locking behaviour.
- `--nomigrations` hides broken and data migrations: run migrations in CI. `--reuse-db` needs `--create-db` after schema changes.
- A fast password hasher belongs only in test settings.
- `force_authenticate` skips authentication itself; keep some tests going through the real login or token.

## What to cover
Behaviour and refusals: invalid input, another user's object, duplicate and concurrent writes, retry of the same request. Use the project's coverage threshold; a percentage says what ran, not what was checked.

```python
@pytest.mark.parametrize("raw", ["", "-1", "1e3"], ids=["empty", "negative", "exponent"])
def test_rejects_bad_quantity(raw):
    with pytest.raises(ValueError):
        parse_quantity(raw)
```
