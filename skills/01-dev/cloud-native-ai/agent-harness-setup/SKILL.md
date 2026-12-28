---
name: agent-harness-setup
description: "Boots and diagnoses one standard AI agent harness in a project for Claude Code and Antigravity: instruction files, a PreToolUse write guard that denies protected paths and unlisted MCP servers in each host's own format, host config snippets, live deny and failure probes, decision events, and the gates owed when the project calls a model (versioned prompts, eval before release). Not for wording instruction files alone (use agent-rules-authoring), building the eval set (use ai-evals), designing an MCP server (use mcp-server-architect), or picking models (use setup-pstack). Use when asked to set up, boot, standardize or check an agent or LLM harness, add guardrails or PreToolUse hooks to a repo or vault, make a guard work in Antigravity as well as Claude Code, or find out why a hook does not block."
---

# Agent harness setup

One idea: **a guard counts only after you have watched it deny, and watched what happens when it breaks, in the host that will run it.**

Role: executor and verifier. Spawns no agents. It changes host configuration, so: inspect, show the plan, get the user's approval, apply, probe. `check` and `selftest` change nothing.

## Hard rules

1. **Plan before writing.** Show every file to be created or merged. Merge into existing JSON and keep other keys; if a file does not parse, stop and report it.
2. **Antigravity fails open.** A workspace hook that exits non-zero, times out, is missing or prints bad JSON lets the call through. A deny there is exit 0 plus `{"decision":"deny"}`. Never port an exit-2 hook unchanged.
3. **Claude Code fails open too unless `"onFailure": "block"`** (2.1.295 or later).
4. **Never call it a sandbox.** A shell command is refused only when it names a protected path or a control file, or is a `git` form that rewrites the whole tree; globs, variables, scripts and parent folders get through. Say so.
5. **No installers from the internet, no skip-permissions flags, no third-party write tools** added to make setup easier.
6. **Reuse the project's own guard** if it has one (for example a package that already decides writes). Add only the missing host adapter and probes; do not run two guards.

## 1. Inspect

Read the instruction files and `.claude/settings*.json`, `.agents/hooks.json`, `.agents/rules/`, `.mcp.json`. Run the host versions. Run:

```bash
python scripts/harness_guard.py check --root <project>
```

Done when: you can list, per host, what exists, what is missing, and any hook that already enforces something.

## 2. Agree the policy

Ask only what you cannot infer: hosts to support, paths the agent must never write, MCP servers it may call, and whether the project calls a model itself. `.git`, `.claude/`, `.agents/hooks.json`, `.agents/harness/` and `.mcp.json` are always protected. Writes outside the project root are denied.

Done when: the user approved the file list and this file:

```json
{"schema_version": 1, "protected": ["sealed/**"], "allow_mcp_servers": ["docs"]}
```

## 3. Apply

1. Copy `scripts/harness_guard.py` to `.agents/harness/` and write `.agents/harness/harness.json`.
2. Print each host's block and merge it: `python .agents/harness/harness_guard.py snippet --host claude --root <project>` into `.claude/settings.local.json`; `--host antigravity` into `.agents/hooks.json`. The Claude block also carries native `permissions.deny` rules: merge them with the existing list. The command holds absolute paths, so keep both out of version control or regenerate per machine.
3. Add `.agents/harness/events.jsonl` to `.gitignore`.
4. Instructions: facts in `AGENTS.md`, `CLAUDE.md` imports it. Wording and budgets belong to `agent-rules-authoring`.

Done when: `selftest` passes on this machine and `check` reports no gaps for the chosen hosts.

## 4. Probe in the real host

`selftest` proves the script, not the host. In a disposable copy or with disposable file names, in a new session of each host, run the probes in [references/host-contracts.md](references/host-contracts.md) (read before this step and whenever a hook does not fire): allowed write, denied write, unlisted MCP tool, broken guard, subagent.

Done when: each probe has the observed effect recorded next to the host version. A probe you could not run is reported as **unverified**, never as passing.

## 5. When the project calls a model

Read [references/model-gates.md](references/model-gates.md): prompt files with id and version, one event per call, a prompt lock that fails CI, identity and injection cases, and what stays deferred (response cache, difficulty routing, RBAC) with its trigger. Skip this step for projects that only use a coding agent.

## 6. Report

```
Hosts: <name version> — verified | partially | unverified
Applied: <files>
Probes: <probe: observed effect>
Not covered: indirect shell writes, <others>
Undo: remove the entries that run harness_guard.py, then delete .agents/harness/
```

## Gotchas

- Claude Code on Windows without Git Bash runs the hook in PowerShell, where a command starting with a quoted path does not run; with `onFailure: "block"` that blocks every write. Install Git Bash or set `"shell": "powershell"` and prefix `& `.
- Antigravity on Windows runs hooks through `cmd.exe`; keep the `call ` prefix the snippet emits.
- Restart the session after editing hook files, and trust the workspace.
- MCP tool names differ per host; a matcher without them leaves third-party write tools open.
- A moved project or interpreter breaks the absolute command: Claude Code blocks, Antigravity allows. Run `check` and the probes again.
- Scratch or memory writes outside the project are denied by design.
- From the shell, naming an always protected path, `CLAUDE.md` or `AGENTS.md` is refused, reading included, and so are `git reset --hard`, `stash`, `checkout .`, `restore .` and `clean -f`. Run those, and `check` on the installed copy, in your own terminal.

## Quick Decision Checklist

- [ ] User approved the files and the policy?
- [ ] Deny observed in every host claimed as protected?
- [ ] Broken-guard behaviour observed and reported per host?
- [ ] Other keys in host config preserved?
- [ ] Indirect shell writes and unverified items listed in the report?

## Deep references

- [references/host-contracts.md](references/host-contracts.md): payloads, answers, failure behaviour, live probes. Read before step 4 and when a hook does not fire.
- [references/model-gates.md](references/model-gates.md): prompt, eval and event gates. Read when the project calls a model.
- [references/sources.md](references/sources.md): provenance, licences, not adopted, unverified. Read when auditing a claim.
- [references/trigger-evals.md](references/trigger-evals.md): read when editing the description.
