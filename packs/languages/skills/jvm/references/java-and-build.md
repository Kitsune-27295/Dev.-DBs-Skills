# Java language traps and build verification

## Language (Java 17+)

- A record is only shallowly immutable. Copy collections in the compact constructor: `items = List.copyOf(items);` (also rejects `null` elements).
- `Stream.toList()` returns an unmodifiable list; `Collectors.toList()` promises neither mutability nor the reverse.
- `Optional` is a return type, not a field, parameter or serialized property. Never return `null` from an `Optional` method.
- `BigDecimal.equals` compares scale (`2.0` is not equal to `2.00`); compare money with `compareTo` or store minor units.
- A JPA enum defaults to ordinal storage; use `@Enumerated(EnumType.STRING)`.
- Restore the interrupt flag (`Thread.currentThread().interrupt()`) when you catch `InterruptedException`.
- Bound every retry and give every outbound call a timeout. Retry only idempotent operations and named transient errors, not `Exception`.
- Virtual threads (21+): do not pool them; limit the scarce resource with a semaphore or pool instead. Before JDK 24, blocking inside `synchronized` pins the carrier thread (JEP 491); check current docs.

```java
record Basket(java.util.List<String> items) {
  Basket { items = java.util.List.copyOf(items); }   // caller's later add() no longer leaks in
}
```

## Verification commands

Run only what the build configures; a missing plugin goal downloads it and may fail or report nothing.

| Check | Maven | Gradle |
|---|---|---|
| Compile, tests, integration tests | `./mvnw verify` | `./gradlew build` |
| One test class | `./mvnw test -Dtest=FooTest` | `./gradlew test --tests '*FooTest'` |
| Static analysis | `./mvnw spotbugs:check pmd:check checkstyle:check` | `./gradlew spotbugsMain pmdMain checkstyleMain` |
| Coverage gate | `jacoco` `check` goal bound in the POM | `jacocoTestCoverageVerification`, or `koverVerify` |
| Dependency CVEs | `./mvnw org.owasp:dependency-check-maven:check` | `./gradlew dependencyCheckAnalyze` |
| Kotlin lint | per plugin | `./gradlew detekt ktlintCheck` |

- `mvn verify -DskipTests` proves compilation and packaging only. Say so.
- `mvn test` does not run `*IT` integration tests; `verify` does, if failsafe is configured.
- JaCoCo's `check` needs its `prepare-agent` execution, otherwise there is no data and nothing is enforced.
- A coverage threshold (teams often use 80% lines) is the project's choice; do not lower it to pass.
- `spotlessApply` rewrites files: run `spotlessCheck` when verifying, and apply only on files you own in the change.
- Dependency scanners need a vulnerability feed and may need an API key; a failed download is "not scanned", not "no CVEs".
- A text grep for `password =` is a hint, not a secret scan; check git history with the project's scanner.

## Review the diff

No stray `System.out` or `printStackTrace`, no exception message copied into an HTTP response, no wildcard origin, configuration changes documented.
