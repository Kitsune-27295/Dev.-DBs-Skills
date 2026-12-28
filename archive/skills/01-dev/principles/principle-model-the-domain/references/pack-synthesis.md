# Pack synthesis for `principle-model-the-domain`

Pack additions on top of the pstack `principle-model-the-domain` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Canonical vocabulary and decisions (mattpocock/skills domain-modeling, MIT)

- Keep a `GLOSSARY.md` for one bounded context, or a `GLOSSARY-MAP.md` when there are several, next to `docs/adr/` decision records, and keep code symbol names aligned with the glossary terms.
- **Glossary hygiene:** include an `_Avoid_` synonym list per term, bold cross-referenced glossary terms, and exclude general programming concepts or implementation details.
- **3-condition ADR bar & lifecycle:** create an ADR in `docs/adr/` only when a decision is (1) hard to reverse, (2) surprising without context, AND (3) the result of a real trade-off; skip otherwise. When superseded, write the replacement ADR listing the old choice under Considered Options and delete the superseded ADR.

## Database audits

`database-audit` owns the database audit; read [database-audit-and-diagnostics.md](database-audit-and-diagnostics.md) only for the engine diagnostic list.

## Additional Guides
- [`database-audit-and-diagnostics.md`](database-audit-and-diagnostics.md)
