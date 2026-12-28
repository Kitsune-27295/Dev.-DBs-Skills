# ADR 0001: Archive the legacy skill catalog

- Status: accepted (2026-12-28)
- Supersedes: the catalog decisions recorded in [`NOTICE.md`](../../NOTICE.md) sections 7, 15 and 17
- Amended by: [ADR 0004](0004-restore-ai-evals.md), which serves `ai-evals` again

## Context

The repository served 150 skills, and most of its infrastructure existed to manage that catalog: a generated
manifest, a foundation lock, upstream mirrors, a generated README table, numbered scopes and one MCP entry point
per scope. The goal changed to a lean, well specified foundation for managing and delivering skills over MCP.

## Decision

1. Keep two skills active: `skill-creation-workflow` and `agent-rules-authoring`.
2. Move the other 148 with `git mv` to `archive/skills/<original path under skills/>`. Nothing is rewritten.
3. Keep `upstream/`, its sync script and its scheduled workflow active (Dev order). `FOUNDATION.sha256` moves to
   `archive/`, next to the skills it pins, and `verify-foundation` checks them there.
4. Tag the last state with the full catalog as `legacy-v6.0.0`.
5. The two open pull requests (#87 and #88) are merged into the redesign branch first, so the archive holds
   their fixes.
6. In the two kept skills, edit only what the change made false: commands and references to archived skills.

## Consequences

- Anything that asks the server for an archived skill gets an error. Instruction files that require
  `poteto-mode` or the `principle-*` skills must keep using a server pinned at `legacy-v6.0.0` until they are
  updated. See [the migration guide](../how-to/migrate-from-v6.md).
- Restoring one skill is `git mv archive/skills/<path> skills/<name>`, then `npm run check` and the contract
  test, which lists the active set on purpose.

## Rejected

- Deleting the skills and relying on history: harder to browse and restore.
- Archiving the upstream mirrors with the skills: they are the record of what the sources publish now.
- Serving the archive behind an opt-in flag: it keeps two catalogs alive in one runtime.
