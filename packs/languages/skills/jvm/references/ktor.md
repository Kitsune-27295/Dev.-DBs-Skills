# Ktor server

Check the major version: client and server APIs, plugin names and duration types changed between 2.x and 3.x.

## Request and error handling

- `call.receive` reports a bad body as `BadRequestException`. A `StatusPages` handler for `Throwable` with no handler for it answers 500. Register `BadRequestException` (400) and `NotFoundException`, and rethrow `CancellationException`.
- Do not echo `cause.message` to the client: deserialization messages expose types and input. `require(...)` messages are only safe if you wrote every `IllegalArgumentException` that can arrive, which library code breaks.
- A `status(HttpStatusCode.NotFound)` handler also rewrites the 404s your routes send on purpose.
- Read path values with a parse that can fail: `call.parameters["id"]?.toIntOrNull()` then 400.
- `ignoreUnknownKeys = true` accepts typos silently; choose it per contract.
- Never bind a client-supplied `role` or owner id from a create request; set it on the server.

## Authentication

- `jwt { verifier(...) }` checks signature, issuer, audience and expiry only as configured; a token without `exp` does not expire. In `validate`, require the claims you use and return `null` otherwise.
- `authenticate("name") { }` protects only what is inside it; test that each write route answers 401 without a token and 403 for another user's object.
- With HMAC the secret is long, random and injected from the environment; prefer asymmetric keys when several services verify.
- CORS: `allowCredentials = true` only with an explicit host list; `localhost` entries do not ship to production.

## Configuration and DI

- `application.yaml` reads `$NAME` / `${NAME}` from the environment; `$?NAME` makes it optional. Do not give secrets a default.
- Koin resolves at runtime: add a module verification test so a missing binding fails in CI, not on first request.

## WebSockets

- Set `maxFrameSize`, ping period and timeout; the default frame size is effectively unlimited.
- Authenticate the handshake and check `Origin` for browser clients; CORS does not protect WebSockets.
- Shared connection sets must be thread safe; iterate over a snapshot, and do not let one slow or dead peer stop the broadcast (send per connection, handle its failure).
- `catch (e: Exception)` around `incoming` swallows cancellation; rethrow it, and remove the connection in `finally`.
- Leave frame masking at its default; the protocol handles direction.

## Testing

`testApplication { application { module() } client.get("/x") }` runs in memory. Call your modules in `application {}` or set the config in `environment { }`; override settings with `MapApplicationConfig`, and check which config file your version loads rather than assuming. Install `ContentNegotiation` on the test client (`createClient`) before reading typed bodies.
