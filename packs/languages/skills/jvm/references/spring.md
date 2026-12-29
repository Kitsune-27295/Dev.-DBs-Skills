# Spring Boot and Spring Security

## Boot 3 or Boot 4 (Spring Boot 4.0 migration guide, checked 2026-12-28; check current docs)

| Area | Boot 3 | Boot 4 |
|---|---|---|
| Servlet starter | `spring-boot-starter-web` | `spring-boot-starter-webmvc` (old one deprecated) |
| JSON | `com.fasterxml.jackson.*` (Jackson 2) | `tools.jackson.*` (Jackson 3); annotations stay in `com.fasterxml.jackson.annotation` |
| Mock beans | `@MockBean` (deprecated in 3.4) | removed: `@MockitoBean`, `@MockitoSpyBean` |
| `@SpringBootTest` with `MockMvc` | `@AutoConfigureMockMvc` | required: no MockMvc support without it |
| Test dependencies | `spring-boot-starter-test` | a test starter per technology |

- Test annotation imports moved with the modularisation; take the package from the compiler or the docs, not from memory.
- Testcontainers 2 renamed artifacts (`testcontainers-postgresql`, `testcontainers-junit-jupiter`) and `org.testcontainers.postgresql.PostgreSQLContainer` is no longer generic. Prefer `@ServiceConnection` (with `spring-boot-testcontainers`) to hand-written `@DynamicPropertySource`.

## Wiring

- `@EnableJpaAuditing`, `@EnableCaching`, `@EnableAsync`, `@EnableScheduling` go on their own `@Configuration` classes. On the application class, slice tests load them and fail for want of an `EntityManager` or `CacheManager`.
- `@Async` without a bounded executor hides overload; a `void` async method loses exceptions. Security context, MDC and the transaction do not follow to the new thread by default.
- Bind settings with validated `@ConfigurationProperties` records so a bad value fails at startup.
- New HTTP client code uses `RestClient` or `@HttpExchange` interfaces, with timeouts set.

## Web errors

- One `@RestControllerAdvice` extending `ResponseEntityExceptionHandler`, returning `ProblemDetail` (RFC 9457), keeps Spring's own 4xx statuses. A bare `Exception` handler without it swallows them and also `AccessDeniedException`.
- Log the unexpected exception with its stack; return a fixed message.

## Security

- Prefer the built-in resource server (`oauth2ResourceServer`) over a hand-written JWT filter. A hand-written one must validate signature, expiry, issuer and audience, turn failures into 401 and clear the context; declared as a `@Component` it is also registered as a plain servlet filter.
- Deny by default: end the rules with `anyRequest().authenticated()` or `denyAll()`.
- `@PreAuthorize` needs `@EnableMethodSecurity` and an intercepted call. SpEL `#id` needs compilation with `-parameters`.
- A role check is not ownership: check the object (`@authz.canEdit(#id, authentication)`) or filter the query by the caller.
- CSRF: keep it on whenever the browser attaches the credential by itself (session or cookie, including a JWT in a cookie). Disable it only for APIs no browser cookie can authenticate. Spring Security 7 adds `csrf.spa()` (Java DSL) for single-page apps; check the pinned version.
- CORS is configured in the security chain; `*` with credentials is rejected, so list origins.
- Passwords: the `PasswordEncoder` bean (BCrypt or Argon2), cost chosen by measuring on the target hardware. BCrypt reads at most 72 bytes.
- `X-XSS-Protection: 1; mode=block` is obsolete; Spring Security sends `0` by default. Leave it.
- Proxies: set `server.forward-headers-strategy` only behind a proxy that overwrites the forwarded headers.

## Caching and limits

- `@Cacheable` returns the same instance to every caller with a local cache: cache immutable DTOs, not entities. Set a TTL and evict on every write path.
- Retry backoff, rate limits (for example Bucket4j, whose `Bandwidth.classic`/`Refill` builders are deprecated in recent 8.x) and idempotency keys: state the limit's key, scope and storage.
