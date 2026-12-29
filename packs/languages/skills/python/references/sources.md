# Sources

Synthesised by task in own words; no text or snippet copied. All under `upstream/ecc` (MIT, `upstream/ecc/LICENSE`). Version facts checked 2026-12-28 against the Django, Celery, FastAPI, SQLAlchemy, pytest and pytest-asyncio documentation.

| Path | Contributed | Licence |
|---|---|---|
| `upstream/ecc/skills/django-celery/SKILL.md` | task design, retries, beat, testing topics. Corrected: late acks alone do not requeue a killed task; check-then-charge is a race and `select_for_update` needs a transaction | MIT |
| `upstream/ecc/skills/django-patterns/SKILL.md` | ORM, serializer, viewset, service and caching topics. `check=` constraint and uncontrolled payment call not adopted; layout and tutorial code dropped | MIT |
| `upstream/ecc/skills/django-security/SKILL.md` | authorisation, XSS, SQL, CSRF, upload and settings topics. Removed XSS filter setting and the HttpOnly CSRF cookie read by JavaScript corrected | MIT |
| `upstream/ecc/skills/django-tdd/SKILL.md` | pytest-django, factories and coverage topics. `--nomigrations` caveat added; fixed coverage targets not adopted | MIT |
| `upstream/ecc/skills/django-verification/SKILL.md` | verification order and commands. Auto-fixing and state-changing steps turned into check modes with a target gate | MIT |
| `upstream/ecc/skills/fastapi-patterns/SKILL.md` | schema, dependency, service, pagination and test topics. `python-jose`, `passlib` and startup `create_all` not adopted | MIT |
| `upstream/ecc/skills/python-patterns/SKILL.md` | language traps, typing, concurrency topics. Idiom tutorials dropped | MIT |
| `upstream/ecc/skills/python-testing/SKILL.md` | fixtures, mocking, parametrisation and async topics. Basics dropped | MIT |

## Executed 2026-12-29

Image `python:3.12` (Django 6.1.4, Celery, pytest, pip-audit).

- Ran: the gate commands on a new project, the conditional-update claim called twice (second call did nothing), the parametrised test. No correction needed.
- Not run: a Celery worker or broker, PostgreSQL, FastAPI points.
