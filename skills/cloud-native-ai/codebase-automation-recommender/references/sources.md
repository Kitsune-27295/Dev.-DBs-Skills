# Sources: Codebase Automation Recommender

Last verified 2026-11-30.

| Source | Status | What it contributed |
|---|---|---|
| This pack's `skill-orchestrator`, `model-effort-routing`, `agent-config-migration`, `skill-creation-workflow` | Read locally 2026-11-30 | Ownership boundaries and the rule that enforcement belongs in hooks and permissions, not prose |
| An audited coding-agent product's built-in recommendation workflow | Read as an idea source only; text not reused | Idea only: read-only repo scan, a small cap per automation type, evidence per recommendation, report before any install. All wording, structure and heuristics here are original |

## Reading limits

- The signal tables and token ranges are our heuristics, not measurements; the report labels them ESTIMATED.
- No script or data file ships with this skill and nothing was executed against a repository.
- Hook events, permission syntax and MCP behavior vary by host and version; verify against the host's documentation before recommending exact settings.

## Claims not adopted

- Any fixed list of "must-have" automations per language: it would be fashion, not evidence from the repo at hand.

## Merge 47 (added 2026-12-01)

Ideas only, no text copied, from ECC v2.2.3 (MIT) observation fichas: `workspace-surface-audit` (ECC-skills-S05.md, "MERGE / REJECT"): inventory the machine's MCP servers, plugins, env and connectors read-only before recommending (section 1). `codebase-onboarding` (ECC-skills-S00.md, "MERGE / REJECT"; rejected as a standalone skill, about 60% covered here plus `codebase-design`): optional entry guide with confirm-before-write and no-overwrite rules (section 5). Section 5 is the only step that may write, and only on request.
