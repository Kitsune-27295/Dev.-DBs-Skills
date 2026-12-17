# Pack synthesis for `typescript-best-practices`

Pack additions on top of the pstack `typescript-best-practices` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Enforce deep-module boundaries (mattpocock/skills setup-ts-deep-modules, MIT; unfinished upstream)

Make each package a deep module whose public surface is its root files, and enforce it with `dependency-cruiser` rather than prose. Vocabulary: `architect` (reference `deep-modules-and-architecture-review.md`).

- **Layout:** `<packages-root>/<name>/` with entry points at the package root (several allowed), implementation in `lib/` and tests in `tests/`. Every subfolder is private by depth, with no per-folder config. Packages are flat (one tier); internals may nest; a package never contains another. Discourage barrel files that re-export a subtree.
- **Four error-level rules:** (1) code outside a package imports only its root files, never subfolder internals; (2) a package's own files import each other freely (keep the `$1` back-reference that excludes the same package, do not flatten it into per-package rules); (3) tests import only entry points and their own fixtures, never internals, not even their own package's, and only tests import a `tests/` folder; (4) no cycles, type-only edges excluded.
- **Steps:** detect the package manager from the lockfile and the packages root (confirm an unusual convention); never overwrite an existing `.dependency-cruiser.*`, merge into it; install `dependency-cruiser` as a dev dependency; write `.dependency-cruiser.cjs` (`.cjs` works in ESM repos) with TypeScript pre-compilation dependencies on and `node_modules` skipped; add a `lint:boundaries` script and fold it into the existing check that runs the typecheck (or tell the user to add it to CI). Do not touch `tsconfig` or add path aliases.
- **Prove the rules bite (done when):** the check passes; a deliberate deep import added to a test fails with the tests-through-entry-points rule; reverting passes again. If zero modules are cruised, the TypeScript version is not parsed (`npx depcruise --info`).
- Document the layout and the four rules in a README next to the packages and add a one-line pointer in the repo's agent instruction file (`agent-rules-authoring`).

## Additional Guides
- [`patterns.md`](patterns.md)
