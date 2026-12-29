# Sources

Rewritten by task; no text copied. C# snippets were compiled later (below); no F# was. Items on scope validation, `DbContext` concurrency, the minimal API union type, `IDbContextOptionsConfiguration`, F# `let` ordering and the FluentAssertions licence come from general knowledge, not from these sources; check them against current docs.

| Source | Contributed | Licence |
|---|---|---|
| `archive/skills/01-dev/engineering-security/dotnet-csharp-patterns/SKILL.md` | lifetimes, async hygiene, MVVM invariants. Not kept: the `MVVMTK` code numbers (unverified) and "`async void` drops exceptions silently" (wrong) | MIT |
| `archive/.../dotnet-csharp-patterns/references/sources.md` | provenance only, nothing adopted | MIT |
| `archive/.../dotnet-csharp-patterns/references/trigger-evals.md` | prompt ideas for the description | MIT |
| `upstream/ecc/skills/dotnet-patterns/SKILL.md` | options, result values, EF read paths, anti-patterns. Its two-branch minimal API lambda was corrected | MIT |
| `upstream/ecc/skills/csharp-testing/SKILL.md` | test layers, `WebApplicationFactory`, Testcontainers, commands. Its InMemory database advice was rejected | MIT |
| `upstream/ecc/skills/fsharp-testing/SKILL.md` | Unquote, FsUnit, FsCheck, function stubs. Its `do!` and class-ordering samples were corrected | MIT |

## Executed 2026-12-29

Image `mcr.microsoft.com/dotnet/sdk:10.0` (SDK 10.0.405), EF Core 10 packages.

- Ran: all three code blocks (`dotnet build -warnaserror`, coverage and filter commands; minimal API union; database replacement, where removing only the options failed and removing both worked), plus a `CommunityToolkit.Mvvm` ViewModel with the attributes named.
- Not run: a real PostgreSQL container (no Docker socket; the Testcontainers line was compiled only), F# claims, `Microsoft.Testing.Platform` flags, FsCheck.
