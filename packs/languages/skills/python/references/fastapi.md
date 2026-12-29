# FastAPI, Pydantic v2, async SQLAlchemy (check current docs; 2026-12)

## Concurrency
- `def` endpoints and dependencies run in a bounded thread pool; `async def` ones run on the event loop. Blocking inside `async def` (sync driver, `requests`, password hashing) stalls every request: use `def` or `run_in_threadpool`.
- One `AsyncSession` per request and per concurrent task, never shared across `gather`.
- `expire_on_commit=False`, and load relationships explicitly (`selectinload`); an implicit lazy load raises under asyncio.
- `BackgroundTasks` runs in the same process after the response and is lost on restart: not a job queue.

## Dependencies and lifespan
- Code after `yield` runs after the response is sent by default, so a commit there cannot change the status code. Commit in the service (or use `Depends(.., scope="function")` where the version supports it).
- A `yield` dependency that catches an exception must re-raise it.
- A dependency is cached per request.
- Use `lifespan=` for startup and shutdown. Manage schema with migrations, not `create_all` at startup.

## Contracts
- Separate input and output models; declare the return type or `response_model` so internal fields are filtered out.
- Pydantic v2: `x: int | None` with no default is required. Reject unknown fields with `extra="forbid"`. PATCH uses `model_dump(exclude_unset=True)`; decide whether explicit `null` is allowed for non-nullable columns.
- Uniqueness: database constraint plus `IntegrityError` mapped to 409 (or the project's error), not a pre-check.
- Pagination: bounded `limit`, `order_by` a unique key.

## Auth
- Current FastAPI docs use `PyJWT` and `pwdlib[argon2]`. Older code with `python-jose` or `passlib` is not to be copied into new work; migrating stored hashes needs a plan.
- `jwt.decode` with a fixed `algorithms` list and required `exp`; check issuer and audience when the issuer is external.
- On an unknown user still verify a dummy hash, so timing does not reveal accounts.
- Authentication is not authorisation: check ownership in the query (`where owner_id == user.id`) and test a second user.
- CORS with credentials needs explicit origins; CORS is not access control.

## Testing
- `httpx.AsyncClient(transport=ASGITransport(app=app))` does not run lifespan: use `LifespanManager` (asgi-lifespan) or `with TestClient(app)`.
- Override with `app.dependency_overrides`, and clear it after each test.
- Test against the production database engine when constraints, locks or SQL dialect matter; SQLite hides differences.
