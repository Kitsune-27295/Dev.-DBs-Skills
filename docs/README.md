# Documentation

Organised by what the reader needs ([Diátaxis](https://diataxis.fr/)).

| Need | Page |
|---|---|
| Learn: first run, from clone to a served skill | [Getting started](tutorials/getting-started.md) |
| Do: add or change a skill, or restore an archived one | [Add or change a skill](how-to/add-or-change-a-skill.md) |
| Do: release, update an installed clone, roll back | [Release and sync](how-to/release-and-sync.md) |
| Do: move from the 150-skill catalog | [Migrate from v6](how-to/migrate-from-v6.md) |
| Look up: MCP tools, prompts, resources, protocol | [MCP interface](reference/mcp.md) |
| Look up: commands and checks | [CLI and checks](reference/cli.md) |
| Look up: the three rule pillars every agent session loads (copies; the live files are in `~/.claude/rules/`) | [Operating contract](rules/operating-contract.md), [Born correct](rules/born-correct.md), [Know before asserting](rules/research-before-guessing.md) |
| Understand: modules, boundaries, decisions | [Architecture](explanation/architecture.md) |
| Understand: why it is this way | [Decision records](adr/) |
| Study: what was integrated from upstream and the archive, and what was not | [Integration matrix](explanation/integration-matrix.md) |
| Study: all 293 ECC skills, with the verdict for each | [ECC triage](explanation/ecc-triage.md) |
| Study: every other file of upstream and archive, with its verdict | [Full-read verdicts](explanation/full-read-verdicts.tsv) |
| Study: where each pstack and superpowers rule lives in the catalog | [Parity ledger](parity/ledger.tsv) |
| Study: whether the inherited rules change outcomes | [Rules effect eval](explanation/rules-effect-eval.md) |
| Do: turn on a domain pack | [Domain packs](../packs/README.md) |
| Study: the repository audited with its own skills | [Repository audit](explanation/repo-audit.md) |
| Study: whether the domain packs change outcomes | [Pack effect eval](packs/effect-eval.md) |
| Study: two public skill frameworks, skill by skill | [Framework audit](explanation/agent-framework-audit.md) |

Keep one home per fact: a page links to the owner instead of repeating it. `npm run check` fails on a broken link.
