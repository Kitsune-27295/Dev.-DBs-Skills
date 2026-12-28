# Sources

| Upstream path | Contributed | Not adopted, and why |
|---|---|---|
| upstream/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md | One-wave rule (in its description), test updates, conditions for applying it | Nothing |
| upstream/pstack/skills/principle-outcome-oriented-execution/SKILL.md | End state over transitional stability, planned and reversible breakage, full verification at the end | Nothing; bounded here so a broken state is not shipped |

Added by this library, not from upstream: the three-way zero-reference check, expand, migrate, contract for live data, running instances or external consumers, and authorization before destructive steps.

Licence: MIT (copyright 2026; holder named in the upstream LICENSE). Restated in own words.
