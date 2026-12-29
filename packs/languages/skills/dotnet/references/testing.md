# Testing C# and F#

## Contents
- xUnit
- Integration tests
- Mocks
- F#
- Property tests

## xUnit

- A new instance of the test class runs per test; shared expensive state goes in `IClassFixture` or a collection fixture.
- Async setup uses `IAsyncLifetime`. In v2 its methods return `Task`, in v3 `ValueTask`; check which the project uses.
- Tests in different collections run in parallel, so shared databases, static state and current culture cause flakiness.
- `[Theory]` with `[InlineData]` or `TheoryData<...>` for input tables. No `Thread.Sleep`: await the signal, or inject `TimeProvider` (.NET 8+).

## Integration tests

`WebApplicationFactory<Program>` needs `Program` visible to the test project (`public partial class Program;` or `InternalsVisibleTo`).

Replacing the database registration: on EF Core 9 and later, removing only `DbContextOptions<AppDbContext>` leaves the original provider configuration and fails with "multiple providers". Remove `IDbContextOptionsConfiguration<AppDbContext>` too (check current docs).

```csharp
services.RemoveAll<DbContextOptions<AppDbContext>>();
services.RemoveAll<IDbContextOptionsConfiguration<AppDbContext>>(); // EF Core 9+
services.AddDbContext<AppDbContext>(o => o.UseNpgsql(container.GetConnectionString()));
```

Start the container in `InitializeAsync`, apply migrations, dispose afterwards. Pin the image tag to the production major version.

## Mocks

With NSubstitute, verify with `await repo.Received(1).AddAsync(Arg.Any<Order>(), Arg.Any<CancellationToken>())`. An unconfigured member returns a default, so a test can pass while the code took the empty path; assert on the outcome, not only on calls.

## F#

- Name tests with backticks; return `task { ... }` for async tests.
- Unquote `test <@ total = 25m @>` prints the evaluated expression on failure; FsUnit gives `x |> should equal y`.
- `do!` accepts only a unit-returning task. For a received-call check on a method returning a value, write `repo.Received(1).FindByIdAsync(id, Arg.Any<CancellationToken>()) |> ignore`.
- In a class-based fixture, all `let` bindings come before `interface IClassFixture<...>` and members, or it does not compile.

## Property tests

Use FsCheck for invariants: round trip (serialize then deserialize), idempotence, conservation of totals. Restrict generators to valid domain values instead of filtering. FsCheck 3 moved F# helpers (`Arb`, `Gen`) to the `FsCheck.FSharp` namespace; match the installed major.
