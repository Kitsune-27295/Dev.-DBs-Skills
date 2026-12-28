# Dev.-DBs-Skills

A small MCP server that delivers [Agent Skills](https://agentskills.io/) to coding agents, and the repository that
checks them. It serves three skills:

| Skill | What it owns |
|---|---|
| [`skill-creation-workflow`](skills/skill-creation-workflow/SKILL.md) | The lifecycle of a skill: intent, admission, description, evals, packaging, retirement |
| [`ai-evals`](skills/ai-evals/SKILL.md) | Evaluating an app, RAG pipeline or agent: error analysis, rubrics, judges, gates |
| [`agent-rules-authoring`](skills/agent-rules-authoring/SKILL.md) | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` and rule files |

The other 147 skills of earlier versions are kept, unchanged, in [`archive/`](archive/README.md). Upgrading from v6? Read
[Migrate from v6](docs/how-to/migrate-from-v6.md) first.

## Quick start

Requires Node 22 or later and Git.

```bash
git clone https://github.com/Kitsune-27295/Dev.-DBs-Skills
cd Dev.-DBs-Skills
npm ci
npm run doctor   # checks the checkout and prints the client configuration
```

Without cloning: `claude mcp add dev-dbs-skills -- npx -y github:Kitsune-27295/Dev.-DBs-Skills`.

## Documentation

Start at [docs/](docs/README.md). Contributing: [CONTRIBUTING.md](CONTRIBUTING.md). Security:
[SECURITY.md](SECURITY.md). Changes: [CHANGELOG.md](CHANGELOG.md).

## Licence and provenance

MIT, see [LICENSE](LICENSE). Third-party material and its licences are listed in [NOTICE.md](NOTICE.md).
