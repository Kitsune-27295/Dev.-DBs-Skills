---
name: agent-rules-authoring
description: "Authors, structures, and validates project rules (`.agents/rules/*.md`, `AGENTS.md`, `GEMINI.md`) for Google Antigravity IDE and multi-IDE workspaces: picks the right `snake_case` trigger (`always_on`, `model_decision`, `glob`, `manual`), stays within the 24,000-byte per-file cap and 20,000-token shared rules budget, separates advisory rules from enforced `Deny > Ask > Allow` permissions, and delegates multi-step procedures to `.agents/skills/`. Not for creating Agent Skills (`skill-creation-workflow`), routing skills or auditing `CLAUDE.md` Karpathy rules (`skill-orchestrator`), or model and effort selection (`model-effort-routing`). Use when creating, auditing, or fixing `.agents/rules/*.md` files, choosing Antigravity rule triggers or globs, configuring `Deny`/`Ask`/`Allow` permission precedence, splitting `AGENTS.md` from modular rules, or scaffolding a `.agents/rules/rule-authoring.md` meta-rule."
---

# Agent Rules Authoring (`.agents/rules/*.md` & Multi-IDE)

One idea: **keep passive rules short, properly triggered, and inside the host's byte and token budgets; put hard security boundaries in `Deny`/`Ask` permissions or hooks, and delegate multi-step procedures to `.agents/skills/`.**

> **Scope boundary:** `SKILL.md` authoring and `agentskills.io` spec facts: `skill-creation-workflow`. Skill selection protocol, `CLAUDE.md` Karpathy template and conflict resolution: `skill-orchestrator`. Model/effort routing and 4 KB always-loaded instruction budget: `model-effort-routing`.

## 1. Choose the right artifact before writing

| Need | Artifact | Enforced? |
|---|---|---|
| Core repo-wide facts/conventions needed in a directory subtree | `AGENTS.md` / `GEMINI.md` (no frontmatter; always active for subtree) | Advisory |
| Scoped passive constraint for specific files or topics | `.agents/rules/<name>.md` (`glob`, `model_decision`, `manual`, or minimal `always_on`) | Advisory |
| Multi-step procedure, checklist, or bundled scripts | `.agents/skills/<name>/SKILL.md` (progressive disclosure; see `skill-creation-workflow`) | Advisory |
| Zero-exception security or destructive-command block | Permissions (`Deny` / `Ask`) or lifecycle hooks (`hooks.json`) | **Enforced** |

## 2. Pick the trigger and write valid YAML frontmatter

Standalone `AGENTS.md` and `GEMINI.md` files take **no frontmatter**. Modular files in `.agents/rules/*.md` (workspace) or `~/.gemini/config/rules/*.md` (global) use `snake_case` `trigger:` values:

| `trigger` | Required companion field | When it loads | Best for |
|---|---|---|---|
| `always_on` | none | Every turn (shares the 20,000-token rules pool) | Tiny, non-negotiable cross-cutting invariants |
| `glob` | `globs` (e.g., `"*.tsx, *.jsx"`) | When creating, modifying, or touching matching files | Language, framework, or subtree standards |
| `model_decision` | `description` (concise trigger summary) | On demand when the model decides the task matches | Domain or workflow guidance not tied to one file extension |
| `manual` | none | Only when explicitly `@-mention`ed in chat (unavailable in CLI harness) | Rare, opt-in refactoring or review checklists |

- **Strict YAML:** quote any `description` or `globs` value containing `: `, `*`, or commas. An invalid trigger spelling or missing required field (`description` for `model_decision`, `globs` for `glob`) causes Antigravity to **skip the rule silently**.
- Discovery order, precedence (workspace CWD→root > declared JSON > `~/.gemini/config/` > built-in), and cross-IDE mapping (`.claude/rules/` `paths:`, `.cursor/rules/`): [references/triggers-budgets-and-permissions.md](references/triggers-budgets-and-permissions.md) (read when scoping rules across directories, monorepos, or multiple IDEs).

## 3. Respect byte limits, token budgets, and deduplication

- **Per-file cap (`24,000` bytes):** measured *after* expanding `@`-include references; files over the cap are truncated on line boundaries.
- **Aggregate rules budget (`20,000` tokens):** `always_on` and global rules share `defaultRulesBudget` (separate from the skills/tools budget). Over-budget rules are **demoted from inline text to file-path pointers** for on-demand reading. Built-in plugin rules are exempt.
- **Deduplication:** Antigravity deduplicates rules by resolved file path, so a rule is injected at most once per turn even if discovered via multiple paths.
- **Keep rules lean:** state concrete, verifiable constraints (paths, commands, forbidden APIs); cut generic advice the model already knows, and move long workflows into `.agents/skills/`.

## 4. Separate advisory rules from `Deny > Ask > Allow` permissions

Text rules guide judgment; they cannot guarantee a block. Enforce security and destructive boundaries in Antigravity permissions, where conflicts resolve strictly as:

`Deny` (highest) > `Ask` (middle) > `Allow` (lowest)

- **`Deny`** blocks immediately without exception (e.g., destructive commands or forbidden paths).
- **`Ask`** prompts for approval and **outranks `Allow`**—a broad `command(*)` in `Ask` still prompts even if `command(git)` is in `Allow`.
- **`Allow`** permits silently only when unmatched by any `Deny` or `Ask` rule.

Detailed permission conflict examples and multi-IDE layout: [references/triggers-budgets-and-permissions.md](references/triggers-budgets-and-permissions.md) (read when writing permission tiers or debugging unexpected prompts).

## 5. Scaffold or validate a rule file

Ready-to-use `.agents/rules/rule-authoring.md` meta-rule template and valid frontmatter examples for all four triggers: [references/rule-authoring-template.md](references/rule-authoring-template.md) (read when creating a new rule file or installing a self-checking meta-rule in a project).

Validate every new or edited rule before shipping:
1. Frontmatter parses as strict YAML; `trigger` is one of `always_on`, `model_decision`, `glob`, `manual` (no camelCase or typos).
2. `model_decision` has a non-empty `description`; `glob` has a non-empty `globs` pattern.
3. Expanded file size is well under `24,000` bytes, and `always_on` rules stay tiny to protect the `20,000`-token shared pool.
4. No rule is duplicated between `AGENTS.md`, `GEMINI.md`, and `.agents/rules/*.md` (use pointers instead; `ssot-and-dry`).
5. LF line endings, forward-slash paths, no secrets or machine-specific paths.

## Gotchas

- **Silent skip on bad frontmatter:** misspelling `always_on` (e.g., `alwaysOn`), omitting `description` on `model_decision`, or leaving an unquoted `*` / `: ` in YAML silently drops the rule with no error.
- **Frontmatter in `AGENTS.md` / `GEMINI.md`:** standalone directory files do not support frontmatter; put triggered rules in `.agents/rules/*.md`.
- **`Ask` overrides `Allow`:** adding a specific command to `Allow` does not bypass a broader wildcard rule in `Ask`.
- **Demotion under budget pressure:** stuffing long checklists into `always_on` rules pushes other rules over the 20,000-token `defaultRulesBudget` and demotes them to path pointers; move procedures to `.agents/skills/` or `glob`/`model_decision` rules.
- **Manual rules in CLI:** `trigger: manual` relies on `@-mention` in the chat UI and is unavailable in CLI harnesses.

## Quick Decision Checklist

- [ ] Should this be a passive rule rather than a `.agents/skills/` procedure or a `Deny`/`Ask` permission?
- [ ] Is `trigger` in `snake_case` with its required companion field (`description` or `globs`) properly quoted?
- [ ] Is the file well under 24,000 bytes (including `@`-include references) and protecting the 20,000-token `always_on` pool?
- [ ] Are hard security or destructive blocks placed in `Deny`/`Ask` permissions or hooks instead of prose?
- [ ] Is each constraint stated once across `AGENTS.md`, `GEMINI.md`, and `.agents/rules/*.md`?

## Deep references

- [references/triggers-budgets-and-permissions.md](references/triggers-budgets-and-permissions.md) — read when configuring workspace/global discovery precedence, `@`-include references, `Deny > Ask > Allow` permissions, or cross-IDE rule layouts (Antigravity, Claude Code, Cursor).
- [references/rule-authoring-template.md](references/rule-authoring-template.md) — read when scaffolding a new `.agents/rules/*.md` file or installing the `.agents/rules/rule-authoring.md` meta-rule template.
- [references/trigger-evals.md](references/trigger-evals.md) — read when tuning or testing this skill's description.
- [references/sources.md](references/sources.md) — read when checking verified source statuses, reading limits, or claims not adopted.
