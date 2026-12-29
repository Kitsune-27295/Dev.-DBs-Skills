---
name: dotnet
description: Use when writing, reviewing or testing C#, F# or .NET code, such as an ASP.NET Core API, a DbContext used across threads, async hangs, a WPF or MAUI ViewModel whose button stays disabled, or xUnit tests. Covers dependency lifetimes, cancellation, EF Core, options, minimal APIs, CommunityToolkit.Mvvm, xUnit and FsCheck. Not for Java or Kotlin, or for choosing a test-first process (`test-driven-development`).
---

# .NET

One idea: most .NET defects that compile cleanly are about lifetime (of a service, a task, a context or a binding), so check lifetimes before style.

> **Kind:** reference procedure, model-invoked. **Role:** author or reviewer of .NET code.

## 1. Read the project's versions

Open the `csproj` or `fsproj`, `Directory.Build.props`, `Directory.Packages.props` and `global.json`. Note target framework, `LangVersion`, nullable setting, test framework and its major version, and assertion and mocking libraries. Follow what is there; do not swap a library to match a habit.

Done when: framework, language and test stack versions are stated from files.

## 2. Check lifetimes and async

- **Captive dependency:** a singleton (including every `BackgroundService`) must not take a scoped service such as `DbContext` in its constructor. Create a scope with `IServiceScopeFactory` per unit of work. Scope validation is on by default only in Development, so production can share one context silently.
- **One `DbContext`, one operation at a time.** `Task.WhenAll` over two queries on the same context throws or corrupts state. Use `IDbContextFactory` or await in turn.
- **No sync over async** (`.Result`, `.Wait()`, `GetAwaiter().GetResult()`): deadlocks under a UI or legacy ASP.NET synchronization context and starves the thread pool elsewhere.
- **`async void` only for event handlers.** An exception there cannot be awaited or caught by the caller and usually ends the process.
- Pass `CancellationToken` through every I/O call, including `SaveChangesAsync`. `ConfigureAwait(false)` belongs in general-purpose library code, not in ViewModel code that touches UI state afterwards.

Read [references/services-and-viewmodels.md](references/services-and-viewmodels.md) when touching DI registration, EF Core, options, minimal APIs or a `CommunityToolkit.Mvvm` ViewModel.

Done when: each new service has a stated lifetime and each async path forwards cancellation.

## 3. Test at the layer that can fail

- Unit-test decisions with hand-written fakes or a mocking library; prefer plain function stubs in F#.
- Test queries, constraints and migrations on the real database engine (Testcontainers). The EF Core InMemory provider enforces no relational behavior and Microsoft discourages it for tests (check current docs).
- Test HTTP behavior through `WebApplicationFactory`.

Read [references/testing.md](references/testing.md) when writing or fixing xUnit, integration, F# or property tests.

Done when: the new test failed for the intended reason, then passed.

## 4. Verify

```bash
dotnet build -warnaserror
dotnet test --collect:"XPlat Code Coverage"
dotnet test --filter "FullyQualifiedName~OrderService"
```

These `--collect` and `--filter` flags are for the VSTest runner. If `global.json` sets the test runner to `Microsoft.Testing.Platform` (.NET 10+), or the framework uses it, filter and coverage flags differ: take them from `dotnet test --help` in the project.

`-warnaserror` may surface old warnings; record the baseline first. A filter that matches nothing can still look green, so read the test count. Coverage collection needs the `coverlet.collector` package.

Done when: build and tests ran, and the count of executed tests is what you expected.

## Gotchas

- `FluentAssertions` 8 and later (2025) needs a paid Xceed licence for commercial use; 7.x stays Apache-2.0. Do not upgrade across it without the user's decision; check the current licence.
- `dotnet watch test` is for the developer's loop, not for an agent run: it never exits.
- A record holding a `List` compares that member by reference, not by content.
- Applying EF migrations to a shared or production database (`dotnet ef database update`), `dotnet nuget push` and deploys need the user's authorization.
- `IOptions<T>` is read once; `IOptionsSnapshot<T>` is scoped; singletons that need reloads use `IOptionsMonitor<T>`.

## Quick Decision Checklist

- [ ] No scoped service held by a singleton; no parallel use of one context
- [ ] No sync over async; no `async void` outside event handlers
- [ ] Database behavior tested on the real engine
- [ ] Package licence checked before adding or upgrading
- [ ] Test count read, not just the exit code
