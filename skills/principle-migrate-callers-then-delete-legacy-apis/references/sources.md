# Sources

| Upstream path | Contributed | Not adopted, and why |
|---|---|---|
| upstream/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md | One-wave rule (in its description), test updates, conditions for applying it | Nothing |
| upstream/pstack/skills/principle-outcome-oriented-execution/SKILL.md | End state over transitional stability, planned and reversible breakage, full verification at the end | Nothing; bounded here so a broken state is not shipped |
| `upstream/ecc/skills/database-migrations/SKILL.md` | `references/live-database-changes.md`: way back or marked irreversible, applied migrations immutable, separate backfill, concurrent index, batching with skip-locked. MIT | Per-tool command listings; its `NOT NULL` lock-and-rewrite claim (contradicted by the pack audit reference) |
| `archive/skills/01-dev/engineering-security/database-audit/references/expand-contract-migrations.md`, `area-migrations.md` | Same file: lock facts, phase order, ORM and dirty-version pitfalls. MIT | Audit procedure and report shape: outside this principle |

Added by this library, not from upstream: the three-way zero-reference check, expand, migrate, contract for live data, running instances or external consumers, and authorization before destructive steps.

Licence: MIT (copyright 2026; holder named in the upstream LICENSE). Restated in own words.

## ECC full read (2026-12-28)

MIT, Copyright (c) 2026 Affaan Mustafa. Restated in own words.

- `upstream/ecc/skills/living-docs-governance/SKILL.md`: record deliberate removals.

## Full read of upstream and archive (2026-12-28)

Mechanisms restated in own words.

- `archive/skills/01-dev/engineering-security/database-audit/references/orm-gaps-and-shared-databases.md` (MIT (repository `LICENSE`))
