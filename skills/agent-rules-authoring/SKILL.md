---
name: agent-rules-authoring
description: "Use before answering any request about the instructions a coding agent follows in a project (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `.agents/rules`, `.claude/rules`), even a short one: writing, trimming, splitting or auditing them, making a rule or convention apply only to some files, a rule that is ignored or contradicts another, turning a habit into a permanent rule, or deciding what needs a hook or permission instead of written guidance. Not for Agent Skills (`skill-creation-workflow`), evaluating an LLM app (`ai-evals`), skill routing, or context budgets."
---

# Agent Rules Authoring (`CLAUDE.md`, `AGENTS.md`, rules & Multi-IDE)

One idea: **keep passive rules short, properly triggered, and inside the host's byte and token budgets; put hard security boundaries in `Deny`/`Ask` permissions or hooks, and delegate multi-step procedures to `.agents/skills/`.**

> **Kind:** procedure, model-invoked; the audit mode is a report that changes nothing. **Role:** executor, or reviewer when auditing.
> **Scope boundary:** `SKILL.md` authoring and `agentskills.io` spec facts: `skill-creation-workflow`.

## 1. Choose the right artifact before writing

| Need | Artifact | Enforced? |
|---|---|---|
| Core repo-wide facts/conventions needed in a directory subtree | `AGENTS.md` / `GEMINI.md` (no frontmatter; always active for subtree) | Advisory |
| Scoped passive constraint for specific files or topics | `.agents/rules/<name>.md` (`glob`, `model_decision`, `manual`, or minimal `always_on`) | Advisory |
| Multi-step procedure, checklist, or bundled scripts | `.agents/skills/<name>/SKILL.md` (progressive disclosure; see `skill-creation-workflow`) | Advisory |
| Zero-exception security or destructive-command block | Permissions (`Deny` / `Ask`) or lifecycle hooks (`hooks.json`) | **Enforced** |

Done when: each new or moved rule has one artifact type and one home.

## 1a. Manage `CLAUDE.md` and `AGENTS.md`

**`AGENTS.md`** ([agents.md](https://agents.md/)) is a README for agents: plain Markdown, no required fields, any headings, at the repository root. Usual content: project overview, build and test commands, code style, testing, security, commit and PR rules. A subproject may carry its own: the file nearest to the edited one wins, and an explicit user prompt overrides every file. It complements `README.md` and does not replace it. The [examples](https://agents.md/#examples) are short: headings such as setup commands, code style, testing instructions and PR instructions, each a terse imperative bullet with the exact command in backticks and `<placeholder>` names. Write that way: a command to run, not a description of the project.

**`CLAUDE.md`** holds what only Claude Code needs. Tool-neutral facts live in `AGENTS.md` and `CLAUDE.md` imports it (`@AGENTS.md`) or links it; never hand-edit two copies. Where a host concatenates the files instead of choosing the nearest, both texts reach the model, so remove contradictions rather than rely on order.

**Behavior rules** (Karpathy-style, one line each, merged with the project's facts): think before coding (state assumptions, ask when a wrong guess is costly); simplicity first (only what was asked); surgical changes (touch only what the request needs); goal-driven execution (name the check that proves done; turn a bug into a failing test first). Merge them with project facts and keep the trade-off note: trivial edits skip the ritual.

**Update procedure**
1. Measure lines and bytes of the file and everything it imports; if over budget, cut before adding.
2. Check every command and path against the repository; delete what is stale or the model already knows.
3. Give each fact one home: shared in `AGENTS.md`, tool-specific in `CLAUDE.md`, file-scoped in a rule with a trigger, procedures in a skill; graduate recurring `MEMORY.md` notes into their home and remove the stale source note once promoted.
4. Resolve conflicts by rewording; project rules win over generic behavior rules.
5. Move anything a command can check into a hook, permission, lint, type, or CI, then delete the duplicate prose.
6. For each new line name the failure or recurring need it prevents.
7. Run the project's own instruction checks (budgets, link and rule tests).

Done when: every command and path in the file was run or found, and the file is inside its budget.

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

Done when: the front matter is the first line, parses, and has the field its trigger requires.

## 3. Respect byte limits, token budgets, and deduplication

- **Antigravity per-file cap (`24,000` bytes):** measured *after* expanding `@`-include references; files over the cap are truncated on line boundaries.
- **Antigravity aggregate rules budget (`20,000` tokens):** `always_on` and global rules share `defaultRulesBudget` (separate from the skills/tools budget). Over-budget rules are **demoted from inline text to file-path pointers** for on-demand reading. Built-in plugin rules are exempt.
- **Deduplication:** Antigravity deduplicates rules by resolved file path, so a rule is injected at most once per turn even if discovered via multiple paths.
- **Keep rules lean:** state concrete, verifiable constraints (paths, commands, forbidden APIs); cut generic advice the model already knows, and move long workflows into `.agents/skills/`. Before adding or pruning a rule, tool or hook because the model changed, measure accuracy and cost per task first.

Done when: the size after includes was measured and no constraint is stated twice.

## 4. Separate advisory rules from `Deny > Ask > Allow` permissions

Text rules guide judgment; they cannot guarantee a block. A correction becomes a check (or a design change that removes the class) before it becomes a rule. Enforce security and destructive boundaries in Antigravity permissions, where conflicts resolve strictly as:

`Deny` (highest) > `Ask` (middle) > `Allow` (lowest)

- **`Deny`** blocks immediately without exception (e.g., destructive commands or forbidden paths).
- **`Ask`** prompts for approval and **outranks `Allow`**—a broad `command(*)` in `Ask` still prompts even if `command(git)` is in `Allow`.
- **`Allow`** permits silently only when unmatched by any `Deny` or `Ask` rule.

Read [references/hooks-and-ignored-rules.md](references/hooks-and-ignored-rules.md) when writing or trusting a hook or permission that blocks, when a rule is ignored, or when deriving rules from existing code.

Detailed permission conflict examples and multi-IDE layout: [references/triggers-budgets-and-permissions.md](references/triggers-budgets-and-permissions.md) (read when writing permission tiers or debugging unexpected prompts).

Done when: each must-never rule is a permission, hook or check, tried on an allowed and a denied case.

## 5. Scaffold or validate a rule file

Ready-to-use `.agents/rules/rule-authoring.md` meta-rule template and valid frontmatter examples for all four triggers: [references/rule-authoring-template.md](references/rule-authoring-template.md) (read when creating a new rule file or installing a self-checking meta-rule in a project).

Validate every new or edited rule before shipping:
1. Frontmatter parses as strict YAML; `trigger` is one of `always_on`, `model_decision`, `glob`, `manual` (no camelCase or typos).
2. `model_decision` has a non-empty `description`; `glob` has a non-empty `globs` pattern.
3. Expanded file size is well under `24,000` bytes, and `always_on` rules stay tiny to protect the `20,000`-token shared pool.
4. No rule is duplicated between `AGENTS.md`, `GEMINI.md`, and `.agents/rules/*.md` (use pointers instead; single source of truth).
5. LF line endings, forward-slash paths, no secrets or machine-specific paths.

Done when: the host shows the rule loaded for a task it should match, or the report says this was not checked.

## Audit report

When asked to audit, change nothing and report, worst first: file and line, what an agent would do wrong because of it, the smallest fix. End with what was not checked (for example whether a host really loads a rule).

## Gotchas

- **Silent skip on bad frontmatter:** misspelling `always_on` (e.g., `alwaysOn`), omitting `description` on `model_decision`, or leaving an unquoted `*` / `: ` in YAML silently drops the rule with no error.
- **Frontmatter in `AGENTS.md` / `GEMINI.md`:** standalone directory files do not support frontmatter; put triggered rules in `.agents/rules/*.md`.
- **`Ask` overrides `Allow`:** adding a specific command to `Allow` does not bypass a broader wildcard rule in `Ask`.
- **Demotion under budget pressure:** stuffing long checklists into `always_on` rules pushes other rules over the 20,000-token `defaultRulesBudget` and demotes them to path pointers; move procedures to `.agents/skills/` or `glob`/`model_decision` rules.
- **Manual rules in CLI:** `trigger: manual` relies on `@-mention` in the chat UI and is unavailable in CLI harnesses.

## Quick Decision Checklist

- [ ] For `CLAUDE.md`/`AGENTS.md`: is each fact in one home, every command verified, and the file inside its budget?
- [ ] Should this be a passive rule rather than a `.agents/skills/` procedure or a `Deny`/`Ask` permission?
- [ ] Is `trigger` in `snake_case` with its required companion field (`description` or `globs`) properly quoted?
- [ ] Is the file well under 24,000 bytes (including `@`-include references) and protecting the 20,000-token `always_on` pool?
- [ ] Are hard security or destructive blocks placed in `Deny`/`Ask` permissions or hooks instead of prose?
- [ ] Is each constraint stated once across `AGENTS.md`, `GEMINI.md`, and `.agents/rules/*.md`?

## Deep references

- [references/triggers-budgets-and-permissions.md](references/triggers-budgets-and-permissions.md) — read when configuring workspace/global discovery precedence, `@`-include references, `Deny > Ask > Allow` permissions, or cross-IDE rule layouts (Antigravity, Claude Code, Cursor).
- [references/rule-authoring-template.md](references/rule-authoring-template.md) — read when scaffolding a new `.agents/rules/*.md` file or installing the `.agents/rules/rule-authoring.md` meta-rule template.
- [references/prompt-patterns.md](references/prompt-patterns.md) — read when wording a rule, brief or instruction: structure, examples versus rules, constraint phrasing, output contracts, testing the wording by eval.
- [references/trigger-evals.md](references/trigger-evals.md) — read when tuning or testing this skill's description.
- [references/sources.md](references/sources.md) — read when checking verified source statuses, reading limits, or claims not adopted.
