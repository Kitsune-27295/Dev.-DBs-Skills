# Triggers, Budgets, Discovery Precedence & Permissions

Read when configuring workspace/global discovery precedence, `@`-include references, `Deny > Ask > Allow` permissions, or cross-IDE rule layouts.

## 1. Antigravity Discovery & Loading Precedence

Antigravity discovers rules and customizations hierarchically from the current working directory (CWD) up to the repository root (e.g., `.git` directory) and merges them in priority order (highest to lowest):

1. **Workspace project (hierarchical CWD → repo root):** `GEMINI.md`, `AGENTS.md`, `.agents/rules/*.md` (also `.agent/`, `_agents/`, `_agent/`), `.agents/rules.json`.
2. **Workspace declared configs:** explicit entries in workspace `skills.json` / `plugins.json`.
3. **Global machine-local config:** `~/.gemini/config/` (e.g., `~/.gemini/config/rules/*.md`).
4. **Built-in customizations:** default plugins/rules mounted by name (exempt from `defaultRulesBudget`).
5. **Global declared configs:** explicit entries in global JSON configs.

Rules are deduplicated by resolved file path so a file inherited via multiple paths is injected at most once per turn.

## 2. Size Caps, Expansion & Demotion

- **Per-file limit (`24,000` bytes):** applied *after* expanding `@`-include references. Oversized files are truncated on line boundaries, risking silently dropped trailing constraints.
- **Aggregate pool (`20,000` tokens, `defaultRulesBudget`):** shared by all `always_on` and global rules, separate from the customization budget for skills, workflows, subagents, and MCP tools.
- **Demotion behavior:** when total `always_on` + global rule tokens exceed `defaultRulesBudget`, excess rules are demoted from inline text to file-path pointers so the agent must read them on demand.
- **Mitigation:** keep `always_on` rules tiny (a few dozen lines of hard invariants); shift file-specific constraints to `trigger: glob` and topic-specific rules to `trigger: model_decision`.

## 3. Permission Precedence (`Deny > Ask > Allow`)

Use Antigravity permissions (`Deny > Ask > Allow`, Antigravity-specific) rather than Markdown prose whenever an action must be blocked or gated deterministically:

| Tier | Precedence | Behavior | Example pitfall |
|---|---|---|---|
| `Deny` | 1 (highest) | Blocks immediately, no override | Put destructive commands (`rm -rf`, force-push) and secret paths here |
| `Ask` | 2 (middle) | Pauses for explicit user approval | Broad `command(*)` in `Ask` overrides a specific `command(git)` in `Allow` |
| `Allow` | 3 (lowest) | Runs without prompting if unmatched by `Deny`/`Ask` | Only effective when no broader `Ask`/`Deny` rule matches the same operation |

## 4. Multi-IDE Interoperability Map

Keep shared repo-wide instructions in one canonical file (`AGENTS.md`) and use tool-specific folders only for scoped deltas (`agent-rules-authoring` owns `CLAUDE.md`/`AGENTS.md` governance; `skill-creation-workflow` owns `.agents/skills/`):

| Concept | Antigravity IDE | Claude Code | Cursor |
|---|---|---|---|
| Repo-wide standing instructions | `AGENTS.md` / `GEMINI.md` | `CLAUDE.md` (can `@AGENTS.md`) | `AGENTS.md` / `.cursor/rules/` (`alwaysApply`) |
| Path-scoped rules | `.agents/rules/*.md` (`trigger: glob`, `globs: "..."`) | `.claude/rules/*.md` (`paths: [...]`) | `.cursor/rules/*.mdc` (`globs: ...`) |
| Model-decided rules | `.agents/rules/*.md` (`trigger: model_decision`, `description: "..."`) | `.claude/rules/*.md` or skills | `.cursor/rules/*.mdc` (`description: ...`) |
| On-demand multi-step procedures | `.agents/skills/<name>/SKILL.md` | `.claude/skills/` or `.agents/skills/` | `.agents/skills/<name>/SKILL.md` |
