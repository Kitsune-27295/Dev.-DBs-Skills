# Archive

Skills removed from the active catalog on 2026-12-28 ([ADR 0001](../docs/adr/0001-archive-legacy-catalog.md)).
Nothing here is served, installed, packaged or linted.

- `skills/`: the 148 skills under their original paths, unchanged. Vendored folders keep their `LICENSE` and
  `UPSTREAM.md`.
- `FOUNDATION.sha256`: pins the bodies of the 60 skills taken from `pstack`; the upstream sync verifies them.

To bring one back: [Add or change a skill](../docs/how-to/add-or-change-a-skill.md). The whole v6 layout is the tag
`legacy-v6.0.0`.
