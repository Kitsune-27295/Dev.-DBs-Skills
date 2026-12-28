# NestJS specifics

Version-dependent: check the current NestJS docs for the major you run.

- `ValidationPipe({ whitelist: true, forbidNonWhitelisted: true, transform: true })` on public APIs. Without `whitelist`, unknown properties pass through (mass assignment).
- `enableImplicitConversion: true` converts by declared type: the string `"false"` becomes boolean `true`. Convert booleans explicitly or leave it off.
- Nested DTOs need `@ValidateNested()` with `@Type(() => Child)`; arrays add `{ each: true }`. Without them the nested object is not validated.
- A route without a DTO class (interface or inline type) gets no validation.
- Globals registered in `main.ts` with `app.useGlobal*` are absent in a test app that only compiles the module, and cannot inject providers. Register with `APP_PIPE`, `APP_GUARD`, `APP_FILTER` in a module, or apply the same setup function in tests.
- A catch-all exception filter must keep `HttpException` status, log unknown errors with a request ID and return a generic body.
- Guards answer coarse access; ownership of a specific object is checked in the service query.
- Validate environment at boot (`ConfigModule.forRoot({ validate })`) so bad config stops the start.
- Return response DTOs or a serializer with exclusions, not ORM entities.
- Test guards, pipes and filters with request-level tests, not only controller unit tests.
