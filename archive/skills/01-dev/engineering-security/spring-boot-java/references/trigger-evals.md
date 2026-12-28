# Trigger evals for `spring-boot-java`

## Should trigger
1. "Why is my @DataJpaTest failing with missing CacheManager in this Spring Boot 3 app?"
2. "Add a new validated REST endpoint returning ProblemDetail errors in our Spring Boot 4 service."
3. "Review this Spring @Service where @Transactional calls another @Transactional method inside the same class."
4. "Fix JPA N+1 queries and migrate this RestTemplate call to RestClient."

## Should NOT trigger (near-miss)
1. "Scaffold a Fastify TypeScript REST service with PostgreSQL." -> `backend-and-api-engineering`
2. "Review this C# ObservableValidator ViewModel." -> `dotnet-csharp-patterns`
3. "Harden our .github/workflows/ci.yml against script injection." -> `github-actions-security-and-ci`
