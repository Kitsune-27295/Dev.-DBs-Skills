# Pack synthesis for `tdd`

Pack additions on top of the pstack `tdd` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Prefer a real boundary over mocks (mattpocock/skills tdd, MIT)

Among the executable checks, prefer a vertical-slice route or integration test against an isolated, non-production database over a unit test built on mocks. Mock only at a boundary production already isolates, and wrap external dependencies behind clean SDK-style interfaces rather than generic fetchers.

## Seams, anti-patterns, and loop discipline (mattpocock/skills tdd, MIT)

- **Pre-agreed seams gate:** confirm the test boundary/seam with the user before writing any test; never write tests against an unconfirmed internal seam.
- **No tautological tests:** never recompute expected assertions using the same formula as the implementation; derive expected values from an independent source of truth.
- **No mock drift:** keep boundary mocks grounded in recorded responses, vendor types/docs, or contract tests so mocks never return shapes production cannot produce.
- **Refactoring stays outside red->green:** keep each vertical slice strict (`red -> green`); defer structural refactoring to the review stage.
