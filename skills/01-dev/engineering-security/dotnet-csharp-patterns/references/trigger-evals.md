# Trigger evals for `dotnet-csharp-patterns`

## Should trigger
1. "Review this C# service for DI lifetime issues, CancellationToken propagation, and async bugs."
2. "Why is my CommunityToolkit.Mvvm [RelayCommand] Save button not re-enabling after property changes?"
3. "Fix MVVMTK0008 and convert this WPF ViewModel to [ObservableProperty] and ObservableValidator."
4. "Refactor this nested .NET ViewModel and async Task command cleanly."

## Should NOT trigger (near-miss)
1. "Update controllers and @Transactional services in our Spring Boot 3 Java app." -> `spring-boot-java`
2. "Audit our Rust crate for unwrap calls." -> `rust-best-practices`
3. "Design a multi-tenant REST API error contract and PostgreSQL schema." -> `backend-and-api-engineering`
