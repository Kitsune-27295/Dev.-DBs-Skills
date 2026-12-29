# Testing traps

## Coroutines and Flow

- `runTest` skips `delay` with virtual time, including `withTimeout`. Real blocking work on another dispatcher is not virtual: inject dispatchers.
- Under the default `StandardTestDispatcher` a `launch`ed collector has not started yet, so a `MutableSharedFlow` emission is lost and a debounce test sees nothing. Collect in `backgroundScope` with `UnconfinedTestDispatcher(testScheduler)`, or call `runCurrent()` first; then `advanceTimeBy` past the window and `runCurrent()`.
- Never-ending flows collected in the test scope hang the test; `backgroundScope` cancels them.
- Code using `Dispatchers.Main` needs `Dispatchers.setMain` and `resetMain`.
- `StateFlow` conflates: a Turbine `awaitItem()` expecting an intermediate "loading" state can miss it. Assert the final state, or control the fake so it suspends between states.
- Nesting `runTest` inside a suspending Kotest test adds a second scheduler; use one mechanism.

## Kotest and MockK

- `coEvery` / `coVerify` for suspend functions.
- Specs share instances by default: spec-level mocks keep stubs and call counts across tests (`clearMocks`), and sibling `When` stubbing overwrites each other in `BehaviorSpec`. Pick the isolation mode knowingly.
- Gradle `--tests` filtering by a Kotest test name may not work, depending on the Kotest version; filter by class or use Kotest's filter.
- `useJUnitPlatform()` missing means zero tests run and the build passes: check the count.

## Spring

- Slices: `@WebMvcTest` (no services), `@DataJpaTest` (rolls back each test and may swap in an embedded database: `@AutoConfigureTestDatabase(replace = NONE)` with a container).
- A rolled-back test never runs after-commit listeners or deferred constraints, and `flush` may never happen: flush explicitly when asserting a violation.
- Security filters apply in MockMvc slices; use `with(jwt())`, `@WithMockUser` and `csrf()` instead of disabling filters.
- Every distinct set of mock beans and properties builds another context; keep them uniform for speed.

## Quarkus

- A test class without `@QuarkusTest` is a plain unit test: fast, no CDI, no injected config.
- `@TestTransaction` rolls back; `@Transactional` on a test method commits. Neither covers requests made with REST Assured, which run in the server's own transaction: create data through the API or commit it first, and clean up.
- Prefer Dev Services over hand-managed containers. `@TestProfile` restarts the application.

## Any framework

- Do not mock value objects or the thing under test; a spy that stubs the class's own method tests little.
- Assert outcomes and refused paths (401, 403, 404, 409, invalid input, duplicate key), not only that a mock was called.
- No `Thread.sleep`; await a condition with a timeout.
