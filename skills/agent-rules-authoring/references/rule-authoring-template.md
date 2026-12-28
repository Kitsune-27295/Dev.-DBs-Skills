# Rule Authoring Templates (`.agents/rules/*.md`)

Read when scaffolding a new `.agents/rules/*.md` file or installing a self-checking meta-rule in a project.

## 1. Valid Frontmatter Snippets (All 4 Antigravity Triggers)

```yaml
# Always active (keep tiny; shares the 20,000-token defaultRulesBudget)
---
trigger: always_on
---
```

```yaml
# Path-scoped (loads when creating, modifying, or touching matching files)
---
trigger: glob
globs: "src/web/**/*.tsx, src/web/**/*.css"
description: "Frontend component and styling invariants."
---
```

```yaml
# Model-decided (loads only when description matches the task)
---
trigger: model_decision
description: "Apply when creating or editing database migrations or schema files."
---
```

```yaml
# Manual (explicit @-mention in chat UI; unavailable in CLI harness)
---
trigger: manual
---
```

## 2. Ready-to-Use Meta-Rule Template (`.agents/rules/rule-authoring.md`)

Drop this file into `.agents/rules/rule-authoring.md` so Antigravity validates future rules automatically:

```markdown
---
trigger: model_decision
description: "Apply when creating, editing, or auditing project rules in .agents/rules/*.md, AGENTS.md, or GEMINI.md."
---

# Project Rule Authoring Standard

1. **Valid frontmatter (`snake_case` triggers):** every `.agents/rules/*.md` file starts with strict YAML frontmatter using `trigger: always_on | model_decision | glob | manual`. Always include `description` for `model_decision` and `globs` for `glob`; quote values containing `: `, `*`, or commas. Do not add frontmatter to standalone `AGENTS.md` or `GEMINI.md`.
2. **Budget discipline:** keep each rule file well under 24,000 bytes (including `@`-include references) and keep `always_on` rules minimal so the shared 20,000-token `defaultRulesBudget` does not demote rules to path pointers.
3. **Separation of concerns:** keep `AGENTS.md` short (repo-wide invariants only); move file-type standards to `trigger: glob` rules; move multi-step workflows, checklists, and scripts to `.agents/skills/<name>/SKILL.md`.
4. **Enforce hard blocks outside prose:** zero-exception security or destructive-command rules belong in `Deny`/`Ask` permissions or hooks, never in advisory text alone.
5. **Single source of truth:** state each constraint once; link instead of duplicating across `AGENTS.md`, `GEMINI.md`, and `.agents/rules/*.md`.
```
