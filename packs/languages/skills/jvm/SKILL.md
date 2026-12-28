---
name: jvm
description: "Use when writing, reviewing or debugging Java or Kotlin backend code: Spring Boot, Quarkus, Ktor, coroutines, Flow, JPA, Hibernate, Exposed, or a JVM test that behaves oddly. Covers Boot 4 and Exposed 1.0 breaks, proxy and transaction traps, cancellation, framework security defaults and build verification. Not for schema design (`engineering-principles`) or TDD method (`test-driven-development`)."
---

# Java and Kotlin on the JVM

One idea: **read the build file first, because framework, major version and execution model decide which of these rules is true.**

> **Kind:** reference with a short procedure, model-invoked. **Role:** reviewer and builder; a claim about behavior needs a test or a run.

Version facts here were checked or compiled from sources up to 2026-12-28. Check the current docs for the version the project pins.

## 1. Read the build

Open `pom.xml` or `build.gradle(.kts)` and note: framework and major, Java and Kotlin versions, persistence library, migration tool, web stack (blocking or reactive), test libraries. Use the BOM's versions; do not pin "latest", upgrade a major, or add a broker, cache or database unasked. Keep the project's layout and style.

| The build shows | Read |
|---|---|
| any `.java` work | [references/java-and-build.md](references/java-and-build.md) when writing or reviewing Java, or choosing verification commands |
| `spring-boot` | [references/spring.md](references/spring.md) when touching beans, controllers, security or configuration |
| `quarkus` | [references/quarkus.md](references/quarkus.md) when touching a Quarkus service or Camel route |
| `ktor` | [references/ktor.md](references/ktor.md) when touching routes, plugins, auth or WebSockets |
| coroutines or Flow | [references/kotlin-coroutines.md](references/kotlin-coroutines.md) when writing or debugging suspend code |
| JPA, Hibernate or Exposed | [references/persistence.md](references/persistence.md) when touching entities, queries or transactions |
| `tinystruct` | [references/tinystruct.md](references/tinystruct.md) when the project depends on it |

Done when: framework, major version and execution model are stated from the file, not assumed.

## 2. Settle where the boundary is

For every write path name: where input is parsed and validated, where the transaction starts and ends, what leaves the process inside it (message, HTTP call, event), and who authorizes the caller for this particular object, not only for the role.

- A call to a broker or remote API inside a database transaction is a dual write: publish after commit, or use an outbox.
- An audit or error record written in the same transaction as the failure is rolled back with it; give it its own transaction.
- Return DTOs or records, never entities.

Done when: each boundary has a place in the code.

## 3. Check the traps before writing

Apply the Gotchas below and the reference for the framework.

Done when: every annotation-driven behavior you rely on (transaction, cache, async, security) is reachable by the way it is called.

## 4. Test at the layer that can fail

Unit-test logic without the container; use slice or framework tests for wiring; use the production database engine (Testcontainers or Dev Services) for queries, constraints and migrations. H2 passing proves little about PostgreSQL. Read [references/testing.md](references/testing.md) when writing or debugging tests.

Done when: the new test failed for the intended reason before the fix.

## 5. Verify and report

Run the wrapper (`./mvnw verify` or `./gradlew build`) plus whatever the build configures. Skipped integration tests, a missing Docker daemon or an unrun native build are reported as gaps, not as passes. Deploying, pushing images, publishing artifacts and load-testing a shared environment need the user's authorization.

Done when: the report names each command run, its result and what was not run.

## Gotchas

- **Spring proxies:** `this.method()` skips `@Transactional`, `@Cacheable`, `@Async` and method security; `private` and `final` methods are not intercepted. Quarkus ArC does intercept self-invocation (a non-standard feature) and fails the build on intercepted private methods.
- **Rollback:** by default checked exceptions commit, in Spring and in Jakarta Transactions. Set `rollbackFor` / `rollbackOn`.
- **Catch-all handlers** (`exception<Throwable>`, `ExceptionMapper<Exception>`, `@ExceptionHandler(Exception.class)`) can turn 400, 403 and 404 into 500. Handle the framework's own exceptions explicitly.
- **Cancellation:** `runCatching` and `catch (e: Exception)` swallow `CancellationException`. Rethrow it.
- **Read-modify-write** (`balance -= amount`) loses updates under READ COMMITTED. Use an atomic `UPDATE ... SET x = x - ? WHERE x >= ?`, a version column or a row lock.
- **Client IP:** never read `X-Forwarded-For` yourself; configure trusted-proxy handling. An in-memory per-IP limiter map grows without bound and is per instance.
- **Secrets** come from the environment or a secret manager, with no default value in the repository. Never log tokens, passwords or personal data; SQL bind logging does.
- **Security controls are not optional to disable:** do not turn off CSRF, TLS checks or authorization to make a test or request pass; fix the request or ask.

## Quick Decision Checklist

- [ ] Build file read; advice matches the major version
- [ ] Annotations reachable through the proxy or interceptor
- [ ] Transaction covers the database only; checked exceptions considered
- [ ] Object-level authorization on every id taken from the request
- [ ] Cancellation propagates; no blocking call on an event loop
- [ ] Queries tested on the real engine
- [ ] Commands run and gaps reported

Provenance, licences and what was not verified: read [references/sources.md](references/sources.md) when auditing this skill.
