# Reuse ladder and seams

Read when about to write new code, add a dependency, or add or keep a module, interface or adapter.

## Reuse ladder

List first everything the change must reach (callers, tests, fixtures, config, exports). Then take the first rung that fully works:

1. **Not needed at all:** an option or flexibility nobody asked for. Name what you skipped in one line.
2. **Already in the codebase:** a helper, component or pattern, used the way the surrounding code uses it. Prevents: a near-copy that later drifts.
3. **Standard library or platform feature,** unless the project has its own wrapper or component for it.
4. **Installed dependency.** A few lines never justify adding one.
5. **New code,** the minimum that works.

The ladder shortens the solution, never the job: callers, tests and fixtures the change breaks are part of it. Code that is moved or merged keeps its validation and error handling. Between options of equal size, take the one that is right on edge cases. Never cut validation at trust boundaries, data-loss handling, security, accessibility or an explicit requirement.

A deliberate shortcut gets a comment, `shortcut: <the limit>, <when to upgrade>`. Prevents: a known ceiling that nobody can find by search.

## Depth and seams

- A module's interface is everything a caller must know: types, invariants, call order, error modes, required configuration, performance. A small signature can still hide a wide interface.
- **Deletion test:** imagine deleting the module. If the complexity disappears, it was a pass-through; if it reappears across its callers, it earns its place.
- **One adapter is a hypothetical seam, two are a real one.** Add a port only when something varies across it (typically production plus a test stand-in). A dependency with a faithful local stand-in can stay inside the module, with no port on its public interface.
- Test through the interface. Once tests exist there, delete the tests on the shallow pieces it absorbed. Prevents: tests that break on every internal change.

## Before adding a package

Confirm in the registry that the exact name, publisher and version exist, including for a one-off `npx -y` or similar. Prevents: a guessed or misremembered name running whatever someone later publishes under it.
