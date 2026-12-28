# Dev.-DBs-Skills

A small MCP server that delivers [Agent Skills](https://agentskills.io/) to coding agents, and the repository that
checks them. It serves 18 core skills; start at [`poteto-mode`](skills/poteto-mode/SKILL.md), which routes to the
others. Another 49 domain skills (languages, web, data, documents, media, business, writing and more) are in opt-in
[packs](packs/README.md).

| Area | Skills |
|---|---|
| Delivery | [`poteto-mode`](skills/poteto-mode/SKILL.md), [`designing-changes`](skills/designing-changes/SKILL.md), [`writing-plans`](skills/writing-plans/SKILL.md), [`executing-plans`](skills/executing-plans/SKILL.md), [`delegating-work`](skills/delegating-work/SKILL.md), [`reviewing-changes`](skills/reviewing-changes/SKILL.md), [`shipping-changes`](skills/shipping-changes/SKILL.md) |
| Quality | [`principle-fix-root-causes`](skills/principle-fix-root-causes/SKILL.md), [`test-driven-development`](skills/test-driven-development/SKILL.md), [`verifying-work`](skills/verifying-work/SKILL.md), [`engineering-principles`](skills/engineering-principles/SKILL.md), [`principle-migrate-callers-then-delete-legacy-apis`](skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) |
| Verification and diagnosis | [`formal-verification`](skills/formal-verification/SKILL.md), [`session-diagnosis`](skills/session-diagnosis/SKILL.md) |
| Writing and authoring | [`technical-writing`](skills/technical-writing/SKILL.md), [`skill-creation-workflow`](skills/skill-creation-workflow/SKILL.md), [`agent-rules-authoring`](skills/agent-rules-authoring/SKILL.md), [`ai-evals`](skills/ai-evals/SKILL.md) |

Most skills of earlier versions are kept, unchanged, in [`archive/`](archive/README.md). Upgrading from v6? Read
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
