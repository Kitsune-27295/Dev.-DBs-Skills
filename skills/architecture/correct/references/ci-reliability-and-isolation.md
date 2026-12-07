# CI Test Reliability & Isolation (Consolidated from `a13b0d2`)

Fix the cause of CI flakiness, never the symptom (never add blind retries, sleeps, or serial flags over shared state):

- **Model real CI topology:** Account for concurrent tests, worker pools (`forks`/`threads`/`pytest-xdist`), and matrix shards.
- **Allocate atomically:** Bind port `0` (read assigned port after `listening`), use private `mkdtemp`/`tmp_path` dirs, and isolate per-test DB schemas/namespaces.
- **Contain globals & waits:** Restore env/globals/clocks after each test; wait on explicit readiness state, never `sleep()`; tear down to quiescence.
- **Suite shape & ledgers:** Align Pyramid/Trophy/Honeycomb to architecture; map requirements/bugs to runnable test IDs and track downstream module regression commands.
