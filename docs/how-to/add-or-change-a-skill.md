# Add or change a skill

The authoring method is owned by the [`skill-creation-workflow`](../../skills/skill-creation-workflow/SKILL.md)
skill: admission check, baseline, description, trigger and output evals. This page covers only what this repository
adds to it.

## Layout

`skills/<name>/SKILL.md`, with `references/`, `scripts/` and `assets/` as needed. The folder name equals the `name`
in the front matter. A domain skill goes in `packs/<pack>/skills/<name>/` instead
([ADR 0008](../adr/0008-domain-packs.md)): a new pack also needs a plugin in `.claude-plugin/marketplace.json`.

## Steps

1. Edit or create the folder.
2. A new skill also goes into the `ACTIVE` list in [`test/contract.test.mjs`](../../test/contract.test.mjs). The
   list is the deliberate gate on what the server serves.
3. Run `npm run verify`.
4. Restart the server to serve the change. It reads the catalog once, at startup.

## Restore an archived skill

```bash
git mv archive/skills/<path>/<name> skills/<name>
npm run verify
```

Then fix what the check reports: an archived skill may name other archived skills. A vendored folder (it has an
`UPSTREAM.md`) must stay unmodified, so restoring one that names archived skills needs a decision first.
