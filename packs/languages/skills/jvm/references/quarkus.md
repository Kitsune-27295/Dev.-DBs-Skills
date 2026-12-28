# Quarkus 3.x and Camel

Extension names and properties moved during 3.x; check the project's platform version and the current guides (checked 2026-12-28).

| Older | Current |
|---|---|
| `quarkus-resteasy-reactive` | `quarkus-rest` (renamed around 3.9) |
| `quarkus-junit5`, `quarkus-junit5-mockito` | `quarkus-junit`, `quarkus-junit-mockito` |
| `quarkus.hibernate-orm.database.generation` | `quarkus.hibernate-orm.schema-management.strategy` |
| `quarkus.http.cors=true` | `quarkus.http.cors.enabled=true` |

## Container and configuration

- Build-time fixed properties are baked into the build: an environment variable at runtime does not change them.
- Unused beans are removed at build time; a bean looked up only through `CDI.current()` can disappear.
- `@Singleton` beans have no client proxy and cannot be replaced with `@InjectMock`; use `@ApplicationScoped`.
- Choose Panache active record or repository, not both, in one bounded area.
- YAML profiles use `"%dev":` keys and need `quarkus-config-yaml`. `drop-and-create` belongs to dev and test only.

## Execution model

- In Quarkus REST a method returning `Uni`/`Multi` runs on the event loop and a plain return type on a worker; `@Blocking`, `@NonBlocking`, `@RunOnVirtualThread` override. No blocking call inside a reactive pipeline.
- Hibernate Reactive uses `@WithTransaction`; JDBC `@Transactional` does not cover it.
- Each subscription to a `Uni` runs it again; `memoize()` to share.

## Security

- `@RolesAllowed` on a class is replaced, not added to, by a method annotation. Unannotated endpoints are public unless `quarkus.security.jaxrs.deny-unannotated-endpoints=true`.
- OIDC or SmallRye JWT, not a hand-written bearer filter; a stub `validateToken` returning `true` authenticates everyone. Verify issuer and audience.
- A `ContainerRequestFilter` needs `@Provider` to run. Under Quarkus REST take the client address from Vert.x `HttpServerRequest`; behind a proxy enable `quarkus.http.proxy.proxy-address-forwarding` and restrict trusted proxies.
- Password hashing: `BcryptUtil`, or the security-jpa extension.
- CORS origins are a list; the guide warns against `*` in production and forbids credentials with it.

## Errors and transactions

- `ExceptionMapper<Exception>` also catches `NotFoundException` and other `WebApplicationException`s: pass their response through.
- Publishing to RabbitMQ or Camel from inside `@Transactional` can announce data that then rolls back. Observe `AFTER_SUCCESS` or use an outbox.
- An error event persisted just before throwing is rolled back: write it with `REQUIRES_NEW`.

## Camel

- `log(...)` of `${body}` prints personal data.
- A `file:` consumer can read a file still being written; set a `readLock` and `moveFailed`, and make processing idempotent.
- `onException(...).handled(true)` belongs before the routes it covers, and the handler bean needs the body it expects.
- A broker consumer needs acknowledgement, bounded redelivery and a dead-letter destination.
- Route tests: `AdviceWith` to swap the external endpoint for `mock:`, stop the route before advising and start it after.

## Native, health, images

- Reflection used by name needs `@RegisterForReflection`; classpath resources need `quarkus.native.resources.includes`. Test the built binary with `@QuarkusIntegrationTest`.
- `./mvnw package -Dnative` (add `-Dquarkus.native.container-build=true` without a local GraalVM).
- Liveness answers "should I be restarted", so it must not check the database; readiness does. Endpoints: `/q/health/live`, `/q/health/ready`.
- Container image push (`quarkus.container-image.push`) and dynamic security scans against a running system need authorization.
