# Sources

Paths are from the repository root. `ecc` is `upstream/ecc/skills/` (affaan-m/ECC, MIT, `upstream/ecc/LICENSE`). Text here is rewritten.

| Path | Contributed, or why nothing | Licence |
|---|---|---|
| `archive/skills/01-dev/engineering-security/spring-boot-java/SKILL.md` | build detection, Boot 3/4 differences, proxy trap, `@Enable*` in slices | MIT (this repository) |
| `archive/.../spring-boot-java/references/sources.md` | nothing: provenance note of the above | MIT |
| `archive/.../spring-boot-java/references/trigger-evals.md` | nothing: prompts for a retired description | MIT |
| `ecc/java-coding-standards/SKILL.md` | records, Optional, per-framework detection; style rules dropped as generic | MIT |
| `ecc/jpa-patterns/SKILL.md` | N+1, pooling, auditing; obsolete LOB property dropped | MIT |
| `ecc/kotlin-coroutines-flows/SKILL.md` | scopes, sharing, dispatchers; "IO is JVM only" corrected | MIT |
| `ecc/kotlin-exposed-patterns/SKILL.md` | Exposed and Flyway points; `newSuspendedTransaction` on 1.0, savepoint claim and unlocked transfer corrected | MIT |
| `ecc/kotlin-ktor-patterns/SKILL.md` | routing, auth, WebSocket, tests; echoed error messages and masking comment corrected | MIT |
| `ecc/kotlin-patterns/SKILL.md` | null safety, sealed types; unscoped `ensureActive` corrected; tutorial content dropped | MIT |
| `ecc/kotlin-testing/SKILL.md` | MockK, virtual time, Kover; debounce test as written would lose emissions | MIT |
| `ecc/quarkus-patterns/SKILL.md` | layers, Camel, health; publish inside transaction and old property names corrected; vendor-specific logging helper dropped | MIT |
| `ecc/quarkus-security/SKILL.md` | RBAC, CORS, proxy address; stub token check, unregistered filter, `X-XSS-Protection` corrected | MIT |
| `ecc/quarkus-tdd/SKILL.md` | Camel `AdviceWith`, test kinds; mocks-everything advice dropped | MIT |
| `ecc/quarkus-verification/SKILL.md` | build phases, native, scans; unconfirmed `quarkus:audit` goal dropped | MIT |
| `ecc/springboot-patterns/SKILL.md` | layers, errors, forwarded headers | MIT |
| `ecc/springboot-security/SKILL.md` | authorization, CSRF, CORS, headers | MIT |
| `ecc/springboot-tdd/SKILL.md` | slice and container tests | MIT |
| `ecc/springboot-verification/SKILL.md` | verification order and report | MIT |
| `ecc/tinystruct-patterns/SKILL.md` and `references/` (architecture, data-handling, database, routing, system-usage, testing) | `tinystruct.md`; unverified against the library | MIT |

## Checked on the web, 2026-12-28

- Spring Boot 4.0 migration guide (wiki of spring-projects/spring-boot), first 100,000 characters; Spring Boot testcontainers reference; Spring Security CSRF reference.
- JetBrains Exposed 1.0.0 migration guide.
- Quarkus guides: security-cors, getting-started-testing, hibernate-orm, cdi-reference.
- Ktor server-testing.

## Not verified

Everything else comes from the sources above or general knowledge of these libraries and was not run: no Kotlin compiler or framework build was available. Only the record snippet was compiled and run (javac 21).
