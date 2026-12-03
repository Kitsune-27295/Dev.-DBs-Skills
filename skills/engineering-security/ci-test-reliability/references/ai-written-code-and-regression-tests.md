# AI-written code and regression tests

Read when code written or reviewed by an AI model needs tests, or a bug in AI-written code has just been fixed. Where a test belongs in the suite stays in `SKILL.md`; requirement-to-test registries are `ci-test-reliability` and per-module regression ledgers are `ci-test-reliability`.

## 1. The shared blind spot

A model that writes a change and then reviews it tends to miss what it missed while writing. Tests are therefore mandatory **before** the AI review, so that the review reads a change already checked by something that does not share the author's assumptions. A green review with no tests is not evidence.

## 2. Sandbox mode and parity

- Offer a **sandbox mode** that lets the API be exercised end to end without a real database (an in-memory or fixture-backed store behind the same interface), so tests of the whole request path stay fast and need no secrets.
- Add a **sandbox/production parity test**: the same scenarios must give the same response shape and the same errors in both modes. Without it the sandbox quietly drifts and the tests prove nothing about production.

## 3. Failure patterns to test for

| Pattern | What goes wrong | Test that catches it |
|---|---|---|
| Field omitted from a select | The query returns a row without a field the caller needs, so a later step sees null or a default | Assert the full response shape, field by field, not just status |
| Error-state leak | A failure path returns internals (stack, query, other user's data) or a half-built success body | Force each error path and assert the body and status are the declared ones |
| Optimistic update without rollback | The UI or cache shows success; the write fails; state stays wrong | Make the write fail and assert the visible state returns to the prior value |

## 4. Every fixed bug leaves a test

Write the failing test first, see it fail for the reason reported, fix, see it pass. Put it at the lowest level that reproduces the bug (`SKILL.md` section 4). A bug fixed without a test is expected to return.
