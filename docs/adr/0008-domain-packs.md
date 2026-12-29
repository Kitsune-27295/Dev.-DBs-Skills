# ADR 0008: Domain skills in opt-in packs, synthesised from what was left out

- Status: accepted (2026-12-28)

## Context

307 upstream and archived skills were left out as domain, stack, format or product specific
(`docs/explanation/ecc-triage.md`, `full-read-verdicts.tsv`). The owner asked for that knowledge as skills, written
anew through `skill-creation-workflow`, not copied back. The core catalog's descriptions already use about 4,650 of the
5,000 characters a host's listing can carry (ADR 0006), so about 50 more skills cannot join it.

## Decision

1. Domain skills live in `packs/<pack>/skills/<name>/`. `skills/` stays the core catalog, unchanged in size.
2. Nothing in a pack is served or installed unless asked for: the server takes `--packs a,b` (or `all`, also
   `DEVDBS_PACKS`), the installer `--pack`, and the marketplace has one plugin per pack.
3. A pack's descriptions total at most 3,000 characters; names are unique across the core and all packs; every other
   repository check applies to pack skills as to core ones.
4. A pack skill synthesises several sources by task. It is rewritten, holds only what a capable model would likely get
   wrong or not know, and dates or versions every claim that ages.
5. `docs/packs/ledger.tsv` has one row per left-out source skill: destination skill, or `-` with the reason. A test
   fails on a missing row or a destination that does not exist. This is coverage per skill, not per rule.
6. Product-bound sources keep their transferable mechanism; a tool that only installs or describes its own product is
   recorded as `-`.
7. Offensive or reverse-engineering content keeps its authorization preconditions. Personal or project-local skills are
   recorded as `-`: they belong in their own project (admission rule 4 of `skill-creation-workflow`).

## Consequences

- A user who wants a domain turns its pack on; the default listing does not grow.
- The repository gains about 50 skills to keep true; versions and dates make staleness visible.
- No behavior gain is claimed. Triggers are measured; output effect is not, unless a pack says so.

## Rejected

- Adding them to `skills/`: the listing budget, and the core would fire on domain words it should not.
- Restoring the archived folders: copies, stale and overlapping; the owner asked for synthesis.
- One skill per source skill: 307 descriptions fit no listing.
