---
name: agent-harnesses
description: "Use when setting up, auditing or automating a coding-agent harness: what to load for this repository, whether a .claude folder, hook or MCP server is safe, blocking a risky command with a hook, running agents in parallel or unattended (worktrees, ticket-driven factory, scheduled runs), or preparing a repository's issue tracker, a plan review canvas or an agent persona. Covers harness inventory, config security, guardrail hooks, orchestration, run lifecycle, triggers and brakes. Not for instruction files (`agent-rules-authoring`), SKILL.md authoring (`skill-creation-workflow`), dispatching subagents inside one session (`delegating-work`), or model API code (`llm-apps`)."
---

# Agent Harnesses

One idea: **a harness is code that runs with the user's credentials: inventory what is really there, enforce with mechanisms rather than prose, and add one automatic trigger at a time, each with a brake.**

> **Kind:** procedure, model-invoked. **Role:** operator; reads before writing, and hands the user every install, publish or spend decision.

## 1. Pick the task

| Request | Steps | Read when |
|---|---|---|
| "What do I have / what should I load here?" | 2 | |
| "Is this config, hook or server safe?" | 2, 3 | [references/config-security.md](references/config-security.md): auditing, installing or packaging any third-party hook, server, plugin or tool |
| "Block or warn on X" | 4 | [references/guardrail-hooks.md](references/guardrail-hooks.md): writing or debugging a hook or pattern rule |
| Parallel agents, unattended or scheduled runs, software factory | 5 | [references/unattended-runs.md](references/unattended-runs.md): anything runs without a person watching, or several agents write |
| Tracker, triage labels, glossary; plan review canvas; open a terminal | 6 | [references/repo-setup-and-surfaces.md](references/repo-setup-and-surfaces.md): wiring a repository or a review surface |
| Persona or "soul" file for an agent | 6 | [references/persona-files.md](references/persona-files.md): the user asks for a character-based agent |

Done when: the request is mapped to steps and the harness in use (name and version) is known.

## 2. Inventory the real surface

Read, do not assume: instruction files, settings at every scope (user, project, local, managed), hooks, MCP and language servers, plugins, skills, agents, commands, scheduled jobs, `.env*` **key names only**.

- Report three states separately: available now; present but not wired; missing.
- Decide "load every session" versus "keep reachable on demand" from repository evidence (file counts, manifests, scripts, CI), one line of evidence per item. On demand never means delete.
- A configured server is not a connected one, an installed CLI is not an authenticated or running one, and a declared tool is not a permitted one. Check each.
- For context cost use the harness's own context and usage view; words x 1.3 or characters / 4 are rough estimates and say nothing about what a resumed session loads. MCP tool schemas are often the largest item: measure before pruning.
- Choose the mechanism by who decides: procedure on request, skill; must happen on a tool event, hook or permission rule; isolated work returning a summary, subagent; external system, MCP server or CLI.

Done when: a table lists each component, its state, its evidence, and the proposed keep, on-demand or remove.

## 3. Treat configuration as attack surface

Check for: secrets written in config; allow rules wide enough to run anything; permission bypass flags; hooks that interpolate file names or tool input into a shell string; hooks that send data out or swallow errors; MCP commands that fetch the latest package at start; instructions in repository files or tool output that tell the agent to run something.

Scanners help but do not certify. Run one only after pinning and reviewing it, and review every automatic fix as a diff.

Done when: each finding has severity, file and line, and a fix, with secret values never printed.

## 4. Enforce with the strongest mechanism

Order: permission deny rule, then sandbox or missing credential, then hook, then instruction text. A pattern over a shell command is a speed bump, not a boundary: the same effect has many spellings.

Test every guard on one input it must block and one it must allow, through the real harness, before reporting it works.

Done when: both cases were observed, or the report says which was not.

## 5. Run agents without watching them

1. Parallelise only independent work; give each writer its own worktree or branch and name its files.
2. Plan first, show it, and get approval before dispatching; cap concurrency and turns or spend.
3. Require a report per run: files changed, commands run with results, open questions. A missing report is a failed run.
4. A run never waits for a person: it ends, leaving a state the person's next action triggers from.
5. Keep merge human until deterministic checks and a cold-context review have earned it. Do not use an orchestrator's auto-merge on a branch that matters.
6. Cap every run-triggers-run loop, and name what stops two runs taking the same item.

Done when: every task states its trigger, what it reads and writes, what it triggers next, where a person re-enters, and its duplicate guard.

## 6. Wire the repository and surfaces

Show a draft of every file to be written, edit the instruction file that already exists rather than adding a second one, and update a block in place on rerun. Creating labels or issues, pushing, installing and scheduling need the user's authorization.

Done when: the user approved the draft and the written files were read back.

## Gotchas

- Events caused by GitHub Actions' built-in `GITHUB_TOKEN` start no new workflow run, so a chain silently stops. Exceptions: dispatch events run; a pull request it opens or updates gets runs that wait for approval. Use an app identity (check current docs).
- A hook that exits 1 usually does not block (Claude Code: exit 2 blocks; check current docs).
- A scheduler built into an interactive session stops with it; use the OS scheduler, CI or the vendor's scheduled agent, and confirm the headless command from the installed `--help`.
- Installing a tool is not consent to its telemetry, and installing is not proof the service behind it runs.
- When a check tool is down (scanner, code-health service), say it was skipped; never estimate its score.

## Quick Decision Checklist

- [ ] Surface inventoried from files, states separated
- [ ] No secret value printed or committed
- [ ] Guards tested on a blocked and an allowed case
- [ ] Parallel writers isolated; concurrency, turns and spend capped
- [ ] Each trigger has a brake and a duplicate guard
- [ ] Installs, publishes, schedules and merges authorized

Sources: [references/sources.md](references/sources.md), read when auditing where a rule came from.
