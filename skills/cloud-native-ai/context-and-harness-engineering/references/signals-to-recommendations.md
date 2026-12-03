# Signals to Recommendations

Last verified 2026-11-30. These mappings are our own heuristics, not a standard; each row is a starting hypothesis that still needs the evidence line in the report.

## 1. Hooks and permissions (preferred when enforcement matters)

| Repo signal | Candidate | Why enforcement beats prose |
|---|---|---|
| Formatter or linter config plus a CI lint step | Post-edit hook that runs the formatter on the changed file | Style drift is checked on every edit with no model tokens |
| Test command in CI and a fast unit suite | Stop or pre-commit hook that runs the quick suite | "Run tests before finishing" is routinely forgotten |
| `.env*` files, key-shaped strings, secret scanner config | Pre-tool hook or deny rule blocking reads and writes of secret paths | A rule in prose does not stop a read |
| Migrations folder, production-looking connection strings | Permission rule requiring confirmation for migration or destructive DB commands | The cost of one mistake is high and asymmetric |
| Generated or vendored directories | Deny rule on edits there | Edits are lost on the next generation |

A hook must be fast, quiet on success and print a short actionable message on failure. Say which event it uses and what it blocks.

## 2. Skills

Recommend a skill when a multi-step procedure recurs and is specific to this repo or domain: a release checklist found in `docs/`, a migration runbook, a repeated scaffold. Prefer an existing pack skill over writing one, and name it. If a new one is needed, hand off to `skill-creation-workflow`. A one-line fact is an instruction-file rule, not a skill.

## 3. MCP servers

Recommend only when the repo shows a live system the agent must query or act on and no CLI covers it (an issue tracker the team uses daily, a database console in a dev container). Estimate the always-loaded cost as the number of tools times roughly 100 to 300 tokens per definition, labelled ESTIMATED, and name the CLI alternative in the rejected line. Connect read-only first.

## 4. Subagents

Recommend when a task regularly produces output far larger than its conclusion: a large test suite, a log analysis, a wide search across a monorepo. Give it the narrowest tools and a one-line return contract. Model and effort for the subagent: `model-effort-routing`.

## 5. Instruction-file rules

One line each, only for facts the agent cannot derive from the repo and that a hook cannot enforce: the single command that runs the tests, a non-obvious layout rule, a banned library. Size, placement and routing: `skill-orchestrator`. If a rule already exists, do not repeat it.

## 6. Token cost estimates

State two numbers per item, as ESTIMATED: always-loaded (a skill description, server tool definitions, an instruction-file line) and per use (a hook costs no model tokens unless it blocks and prints a message; a subagent costs a fresh context window per call). Compare against the existing always-loaded total when it can be read; do not claim precision.

## 7. Report template

```
Signals seen: <path list, one line each>
Top 3: <item, one clause each>
Hooks (<=2) / Skills (<=2) / MCP (<=2) / Subagents (<=2) / Rules (<=2):
  - item | evidence | why | token cost (ESTIMATED) | rejected / why not
Watch (one occurrence only): ...
Not recommended: ... with reason
Approve? <which items>; nothing was installed.
```
