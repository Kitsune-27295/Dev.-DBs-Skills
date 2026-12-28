---
name: spring-boot-java
description: "Write and review Spring Boot 3/4 Java code safely: inspect pom.xml/build.gradle first (Boot 3 spring-boot-starter-web + Jackson 2 com.fasterxml.jackson vs Boot 4 spring-boot-starter-webmvc + Jackson 3 tools.jackson), keep controllers thin with @Valid request records and @RestControllerAdvice ProblemDetail errors, guard against @Transactional/@Cacheable/@Async self-invocation and private-method proxy bypasses, isolate @EnableJpaAuditing/@EnableCaching on separate @Configuration classes so @DataJpaTest slices start cleanly, and verify with ./mvnw verify or ./gradlew build. Not for .NET (`dotnet-csharp-patterns`) or Python/Node backends (`backend-and-api-engineering`). Use when editing or reviewing Java Spring Boot 3 or 4 applications."
---

# Spring Boot 3 / 4 Java Development

One idea: **detect the exact Spring Boot major version from the build manifest first, keep `@Transactional`/`@Cacheable` behind injected proxy boundaries, and keep slice-breaking `@Enable*` annotations off `@SpringBootApplication`.**

## 1. Detect Build Context Before Editing

1. Read `pom.xml` or `build.gradle(.kts)` before generating code:
   - Identify **Boot 3** (`spring-boot-starter-web`, Jackson 2 `com.fasterxml.jackson.databind.ObjectMapper`) vs **Boot 4** (`spring-boot-starter-webmvc`, Jackson 3 `tools.jackson.databind.JsonMapper`; annotations remain under `com.fasterxml.jackson.annotation`).
   - Identify persistence (`spring-boot-starter-data-jpa` vs `data-jdbc`), migration tool (Flyway vs Liquibase), Java version, and existing package-by-feature layout.
2. **Never silently upgrade Boot/Java majors** or pin unrequested `latest` BOM-managed versions; ask before introducing new infrastructure (brokers, caches, databases).

## 2. Layering, Validation, and Proxy Traps

- **Feature-first packages & thin controllers:** use constructor injection cleanly; validate request records with Jakarta `@Valid`; map exceptions centrally in one `@RestControllerAdvice` emitting RFC 9457 `ProblemDetail`. Controllers return DTOs/records — never expose JPA entities directly.
- **Transactional/Cache/Async proxy trap:** Spring AOP proxies wrap `@Transactional`, `@Cacheable`, and `@Async` around injected bean boundaries — calling a `@Transactional` or `@Cacheable` method on `this` (self-invocation) or marking it `private`/`final` **silently skips the proxy**. Keep those boundaries on public methods of collaborator beans and test through the injected bean.
- **Test-slice `@Enable*` trap:** never place `@EnableJpaAuditing`, `@EnableCaching`, `@EnableAsync`, or `@EnableScheduling` directly on the `@SpringBootApplication` main class — `@WebMvcTest` and `@DataJpaTest` load that main class and will fail to boot when missing `EntityManager`/`CacheManager`. Put `@Enable*` on dedicated `@Configuration` classes and `@Import` explicitly only in tests that need them.
- **Persistence & N+1 discipline:** guard lazy JPA relations on list queries (`JOIN FETCH` / `@EntityGraph` / DTO projections), prefer `RestClient` / `@HttpExchange` over legacy `RestTemplate`, and use typed `@ConfigurationProperties` records validated at startup (`@Validated`) without secrets in logs.

## 3. Verify With the Build Wrapper

Run `./mvnw verify` or `./gradlew build` (never claim passing integration tests if Testcontainers requires Docker and Docker is unavailable — report the exact check and gap).

## Quick Decision Checklist

- [ ] `pom.xml`/`build.gradle` checked for Boot 3 vs 4 (starters + Jackson 2 vs 3)?
- [ ] Request records `@Valid`ated; `ProblemDetail` handled centrally; zero entity leaks?
- [ ] Zero self-invocation or `private`/`final` `@Transactional`/`@Cacheable`/`@Async` traps; `@Enable*` isolated from `@SpringBootApplication`?
- [ ] `./mvnw verify` or `./gradlew build` run and reported honestly?

## Deep references

- [references/sources.md](references/sources.md): synthesis notes from `java-springboot` (`github-copilot`). Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
