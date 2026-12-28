# CLI and checks

## `node bin/cli.mjs`

| Command | Does |
|---|---|
| `doctor` | Checks Node, the catalog and both handshakes; prints the client configuration |
| `check` | Validates the repository (rules below) |
| `check --redundancy` | Paragraphs repeated across skills: 90% overlap fails, 55% is listed for review |
| `install (--project DIR \| --user \| --target PATH)` | Copies the skills. `--agent claude\|agents\|antigravity`, `--pack a,b\|all` ([domain packs](../../packs/README.md)), `--dry-run`, `--force` |
| `sync [--dir PATH]` | Updates an installed clone, see [Release and sync](../how-to/release-and-sync.md) |

## What `check` rejects

- A skill folder without `SKILL.md`, invalid front matter, or a `name` that differs from the folder, in `skills/` and
  in every `packs/*/skills/`.
- A skill name used twice, descriptions totalling over 5,000 characters (core) or 3,000 (a pack), or a pack with no
  plugin in `marketplace.json`.
- A description over 1,000 characters, or a `SKILL.md` over 500 lines or 20,000 bytes.
- A numbered step without "Done when:", a stepped skill without a "Kind:" line, or an example whose front matter
  is not the first line of its code block.
- A relative link that does not resolve, or that leaves the skill folder.
- A skill file that names an archived skill in code formatting.
- A broken relative link in the root Markdown files or in `docs/`.
- A `marketplace.json` version that differs from `package.json`.

## npm scripts

| Script | Runs |
|---|---|
| `npm run verify` | Everything CI runs for Node: lint, typecheck, check, tests |
| `npm run lint` / `format` | Biome, check / write |
| `npm run typecheck` | `tsc --noEmit` over the JSDoc types |
| `npm test` | `node --test` |

## Trigger eval

`node scripts/trigger_eval.mjs [--runs 2] [--split fresh] [--model sonnet] [--skills DIR] [--pack NAME]` asks Claude Code, for each prompt in
`evals/triggers.tsv`, which skill it loads. It needs the `claude` CLI signed in and spends model calls, so it is not
part of `verify`. Run it when a `description` changes ([ADR 0005](../adr/0005-triggers-measured-on-a-real-host.md)).

CI also runs the Python checks bundled with `skill-creation-workflow` and the upstream mirror checks, see
[`ci.yml`](../../.github/workflows/ci.yml).
