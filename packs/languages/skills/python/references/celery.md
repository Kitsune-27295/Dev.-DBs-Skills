# Celery (5.7 current at 2026-12; check current docs)

## Enqueue
- Pass IDs and primitives, never ORM objects. Re-read state inside the task.
- Enqueue after commit: `task.delay_on_commit(id)` (5.4+, Django task base class; returns no task id) or `transaction.on_commit(partial(task.delay, id))`.
- Commit-then-crash still loses the message; if it must not be lost, write an outbox row in the same transaction.
- Deploys: queued messages outlive code. Add arguments with defaults; rename tasks only after the queue drains.

## Delivery is at least once, or less
- Default: acknowledged before execution, so a crashed worker loses the task.
- `task_acks_late=True` alone still acknowledges when the worker child process is killed; `task_reject_on_worker_lost=True` requeues, and can loop on a poison message.
- With late acks, failed or timed-out tasks are still acknowledged by default.
- Redis redelivers anything unacknowledged after `visibility_timeout` (default 1 hour), including long tasks and `eta`/`countdown` beyond it. Keep far-future work in the database and schedule it with beat.
- Redis as broker needs a `maxmemory-policy` that does not evict queue keys (`noeviction`).

## Idempotency
A status check followed by an action is a race. Claim atomically, then act, and send the provider an idempotency key.

```python
claimed = Order.objects.filter(pk=pk, status="pending").update(status="charging")
if not claimed:
    return
```

Plan for the process dying between claim and finish: a sweeper or a lease expiry, not a stuck row.

## Retries and limits
- `autoretry_for` only transient errors, with `retry_backoff=True`, `retry_jitter=True`, `max_retries` set. Do not autoretry bare `Exception`.
- `self.retry()` raises; code after it does not run, and a broad `except` can swallow it.
- Record exhausted tasks somewhere a person looks; do not return success.
- Set `soft_time_limit` below `time_limit`, and timeouts on every HTTP and DB call.
- Do not block on `result.get()` inside a task (pool deadlock). Chords need a result backend.
- Long tasks: `worker_prefetch_multiplier=1` and their own queue.
- Exactly one beat process; a second one duplicates every scheduled run.

## Testing
`task_always_eager` skips serialisation, routing, acks and retries behaviour: call the task function directly for logic, assert the enqueue with a mock, and use a real worker for delivery behaviour. Under pytest-django use `django_capture_on_commit_callbacks(execute=True)`, or on-commit tasks never fire.

Purging or revoking queues destroys work: ask the user first.
