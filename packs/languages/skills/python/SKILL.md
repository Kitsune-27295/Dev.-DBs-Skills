---
name: python
description: "Use when writing, reviewing, debugging or testing Python: typing errors, asyncio stalls, flaky pytest, Django or DRF queries, migrations and permissions, FastAPI auth and async endpoints, Celery tasks that run twice or vanish, pre-release checks. Covers language traps, transactions, web security, background jobs, fixtures and mocks, version facts. Not for Python used only as glue to another task."
---

# Python

One idea: the traps are at run time (types are not enforced, imports have side effects, sync calls stall async code, at-least-once delivery), so prove behaviour by running it.

> **Kind:** procedure, model-invoked. **Role:** implementer or reviewer; the project's conventions and tools win.

## 1. Read the project

Read `pyproject.toml` or `requirements*`/lock file for `requires-python` and the installed Django, FastAPI, Pydantic, SQLAlchemy, Celery and pytest versions, and CI for the commands. Use the project's runner (`uv run`, `poetry run`, the venv) and its formatter, linter and type checker; do not add a second one or reformat untouched files.

Done when: the versions that matter and the verify commands are written down.

## 2. Avoid the language traps

- Defaults are evaluated once: no `[]`, `{}` or `datetime.now()` as a default; dataclasses need `field(default_factory=..)`.
- Closures bind variables late: in a loop, pass the value (`lambda x=x:`).
- Type hints are not checked at run time: validate external data at the boundary (Pydantic, serializer, explicit parse).
- Catch specific exceptions; re-raise with `from`. `except Exception` does not catch `asyncio.CancelledError` (3.8+), and a bare `except:` does, so never use it.
- Times: aware only (`datetime.now(timezone.utc)`); `utcnow()` is deprecated since 3.12. Money: `Decimal` from strings or integer minor units, never float.
- Pass `encoding="utf-8"` to text I/O: before 3.15 the default follows the OS locale (often cp1252 on Windows).
- Never `pickle.load`, `yaml.load` without a safe loader, `eval`, or `subprocess(.., shell=True)` with untrusted input.
- asyncio: no `time.sleep`, `requests` or sync DB calls in `async def` (use `asyncio.to_thread`); keep a reference to every `create_task` result or use `TaskGroup` (3.11+); bound fan-out with a semaphore; `gather` leaves siblings running when one raises.
- `ProcessPoolExecutor` needs picklable top-level functions and an `if __name__ == "__main__":` guard; 3.14 changed the Linux default start method to `forkserver`. Check current docs.

Done when: none of these appears in the diff without a stated reason.

## 3. Web layer and data

- Django or DRF models, queries, transactions, migrations: read [references/django.md](references/django.md) when the project uses Django.
- Read [references/django-security.md](references/django-security.md) when the change touches Django auth, permissions, user input, uploads or settings.
- Read [references/fastapi.md](references/fastapi.md) when the project uses FastAPI, Pydantic or async SQLAlchemy.

Done when: authorisation is enforced on the server for every object and list path, and concurrent writes are held by a database constraint or lock.

## 4. Background work

Read [references/celery.md](references/celery.md) when a task is enqueued, scheduled, retried or debugged.

Done when: each task is safe to run twice, is enqueued after commit, and has a time limit and bounded retries.

## 5. Test

Read [references/testing.md](references/testing.md) when writing or fixing pytest tests.

Done when: the new test failed for the intended reason before the fix, and the whole suite's counts were read.

## 6. Verify before delivery

Run what the project runs. Typical order: lint and format check, type check, tests, then the framework's checks:

```bash
python manage.py makemigrations --check --dry-run
python manage.py check --deploy --settings=<production settings module>
pip-audit
```

Use check modes, not auto-fix, when only verifying. `migrate`, `flush`, `collectstatic --clear` and creating users act on whatever database or storage the settings point at: confirm the target first, and get the user's authorization for any shared or production one.

Done when: each command's result is reported, and skipped ones are named.

## Gotchas

- `assert` is removed under `python -O`: never use it for validation or authorisation.
- A module named like a library (`logging.py`, `test.py`) shadows it.
- Scanner and linter silence is not proof of security.

## Quick Decision Checklist

- [ ] Installed versions read before using version-specific APIs?
- [ ] No blocking call on the event loop, no unreferenced task?
- [ ] Permissions tested for another user's object, and for the list endpoint?
- [ ] Tests, type check and migration check ran, with results reported?

Provenance: [references/sources.md](references/sources.md), read when auditing where a rule came from.
