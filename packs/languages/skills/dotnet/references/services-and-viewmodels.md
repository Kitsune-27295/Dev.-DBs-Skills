# Services, data access and ViewModels

Version-dependent items: check current docs for the project's .NET, EF Core and toolkit versions.

## Contents
- Services and configuration
- EF Core
- Minimal APIs
- CommunityToolkit.Mvvm 8.x

## Services and configuration

- Constructor injection; guard with `ArgumentNullException.ThrowIfNull(dep)` where nullability is not enforced. No `new SomeService()` inside a class that should receive it.
- Fail at start, not at first request: `services.AddOptions<SmtpOptions>().BindConfiguration("Smtp").ValidateDataAnnotations().ValidateOnStart();`. The `required` keyword does not make the binder require a key.
- Expected failures (empty order, not found) are return values the caller must handle; exceptions are for faults. Keep one convention per codebase.
- Log with message templates (`LogInformation("Order {OrderId} placed", id)`), not interpolation, so fields stay queryable.
- Keep user-facing text in resources (`ResourceManager` or `IStringLocalizer`).

## EF Core

- Read paths: `AsNoTracking()` and project to the shape needed. `Include` of two collections multiplies rows; consider `AsSplitQuery()`.
- An `Include` that is missing returns an empty or null navigation, not an error.

## Minimal APIs

A handler that returns two different `TypedResults` needs a declared union, or the lambda does not compile:

```csharp
orders.MapGet("/{id:guid}", async Task<Results<Ok<OrderDto>, NotFound>> (
    Guid id, IOrderReader reader, CancellationToken ct) =>
    await reader.FindAsync(id, ct) is { } dto ? TypedResults.Ok(dto) : TypedResults.NotFound());
```

- Return DTOs, not entities: navigation cycles and private columns leak through serialization.
- Put `RequireAuthorization()` on the route group, then check ownership of the loaded record inside: authentication is not authorization.

## CommunityToolkit.Mvvm 8.x

Base class: `ObservableObject` by default; `ObservableValidator` for form validation (`[NotifyDataErrorInfo]`, `ValidateAllProperties()`); `ObservableRecipient` for messaging (a class that already derives from the validator takes an `IMessenger` instead).

- The class and every enclosing class must be `partial`, or the source generator reports errors and the properties do not exist.
- Field names are `name` or `_name`; the generated property is `Name`.
- From 8.4 `[ObservableProperty]` can sit on a `partial` property; it needs a newer `LangVersion`. Keep the style the project uses.
- Async commands return `Task`, never `async void`. `[RelayCommand] Task SaveAsync()` generates `SaveCommand` (suffix dropped). Add a `CancellationToken` parameter and `IncludeCancelCommand = true` for cancel support. By default the command is disabled while running.
- A button that stays disabled: the property is missing `[NotifyCanExecuteChangedFor(nameof(SaveCommand))]`. A computed label that does not refresh: missing `[NotifyPropertyChangedFor]`.
- Mutating a list or object and assigning the same reference raises nothing, because the setter compares for equality. Assign a new instance, or use `ObservableCollection` for item changes.
