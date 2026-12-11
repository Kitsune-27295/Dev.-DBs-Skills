# Pack synthesis for `tdd`

Pack additions on top of the pstack `tdd` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Prefer a real boundary over mocks (mattpocock/skills tdd, MIT)

Among the executable checks, prefer a vertical-slice route or integration test against an isolated, non-production database over a unit test built on mocks. Mock only at a boundary production already isolates.
