# Pack synthesis for `blast-radius`

Pack additions on top of the pstack `blast-radius` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Wider "Cleared" and "Before you merge" sections

- In **Cleared**, cover six surfaces: code, data, interfaces, tests, docs and release. For migrations, auth or production changes also state the rollback path, the compatibility window and any irreversible effect.
- In **Before you merge**, add a post-diff scope reconciliation: list what the diff touched that the plan did not name (`drift`) next to the planned surface.
