---
name: dotnet-csharp-patterns
description: "Author and review .NET/C# and CommunityToolkit.Mvvm 8.x code cleanly: constructor DI with ArgumentNullException checks, primary constructors, lifetime discipline (Singleton/Scoped/Transient), ConfigureAwait/CancellationToken async hygiene, ResourceManager localization, and MVVM source generators ([ObservableProperty], [RelayCommand], ObservableObject/ObservableValidator/ObservableRecipient, enclosing `partial` trap, MVVMTK0008/0042, avoiding async void and in-place reference mutations). Not for Java/Spring (`spring-boot-java`) or TypeScript (`typescript-best-practices`). Use when writing or reviewing C#/.NET services or WPF/WinUI/MAUI/Avalonia ViewModels."
---

# .NET / C# & CommunityToolkit.Mvvm Patterns

One idea: **enforce explicit dependency lifetimes, cancellation-aware `Task` async paths, and MVVM source-generator invariants so subtle runtime notification and DI lifetime bugs never compile.**

## 1. Core .NET / C# Service Discipline

- **Architecture & DI:** prefer primary constructors or explicit constructor injection paired with `ArgumentNullException.ThrowIfNull(...)`; isolate interfaces (`I<Service>`) per responsibility (`{Core|App|Service}.{Feature}`).
- **Service lifetimes (captive-dependency trap):** never inject a `Scoped` dependency (e.g., `DbContext`) into a `Singleton` service directly — resolve via `IServiceScopeFactory` or adjust lifetimes.
- **Async/Await & Cancellation:** propagate `CancellationToken` through I/O APIs (`Task` / `Task<T>`), avoid `.Result` / `.Wait()` sync-over-async deadlocks, never ship `async void` outside framework UI event handlers, and use `ConfigureAwait(false)` in shared libraries.
- **Localization, Errors & Docs:** keep localized user/error messages in `ResourceManager` resources; write XML doc comments (`/// <summary>`) on public contracts; log with structured `ILogger` message templates rather than string interpolation.

## 2. CommunityToolkit.Mvvm 8.x ViewModel Rules

When targeting WPF, WinUI 3, .NET MAUI, Uno, or Avalonia (`CommunityToolkit.Mvvm` 8.*):

- **Base class selection:**
  - `ObservableObject`: standard `INotifyPropertyChanged` ViewModels.
  - `ObservableValidator`: forms needing `INotifyDataErrorInfo` (`[Required]`, `[NotifyDataErrorInfo]`, `ValidateAllProperties()`).
  - `ObservableRecipient`: ViewModels exchanging `IMessenger` messages (compose `IMessenger` if the class also inherits `ObservableValidator`).
- **Source generator invariants:**
  1. Every class using `[ObservableProperty]` or `[RelayCommand]` — **and every enclosing class if nested** — MUST be declared `partial` (avoids `MVVMTK0008` / `MVVMTK0042`).
  2. Name backing fields in `camelCase` or `_camelCase` (`name` / `_name`), never `PascalCase` (collides with generated property).
  3. Always return `Task` (with optional `CancellationToken`, `IncludeCancelCommand = true`) on async `[RelayCommand]` methods — `async void` generates a sync `RelayCommand` and drops exceptions silently.
  4. Pair computed/dependent state changes with `[NotifyPropertyChangedFor(...)]` and `[NotifyCanExecuteChangedFor(nameof(MyCommand))]`, otherwise buttons stay stuck disabled.
  5. Replace rather than mutate collection/reference instances held by `[ObservableProperty]` fields (`EqualityComparer<T>.Default` swallows same-reference re-assignments).

## Quick Decision Checklist

- [ ] No `Scoped` service captured inside a `Singleton`; constructor nulls guarded cleanly?
- [ ] Async paths return `Task`/`Task<T>`, forward `CancellationToken`, and avoid `.Result`/`.Wait()`?
- [ ] MVVM ViewModels and enclosing types marked `partial`, backing fields lowercase, and `[NotifyCanExecuteChangedFor]` wired?

## Deep references

- [references/sources.md](references/sources.md): synthesis provenance from `.NET/C#` and `mvvm-toolkit` guides. Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
