# Per-host hook contracts and the always-on tier table

Read when a migration source has hooks (so you can report exactly what is lost and which tier the target is on), when you must keep an always-on ruleset alive on another host, or when you pick where a host reads its instruction file. Locations and formats for Claude Code, Cursor and Codex instructions, rules, skills and MCP are in [config-surfaces-by-agent.md](config-surfaces-by-agent.md); this file adds the **hook** contracts and the instruction paths of the other hosts, and does not repeat that file. Skill-folder paths, extra frontmatter keys and the **location of hook manifests** per host are in [harness-install-matrix.md](harness-install-matrix.md); this file owns hook events, output shapes and the always-on tier. The two sources differ in places, so check both: the matrix lists a hook manifest for Grok Build while this file records that Grok's passive hook output cannot inject (a hook can exist and still not deliver rules), and it lists a different skills path for Muse than the one in section 3.

Last verified 2026-12-02 against one public MIT-licensed project's portability notes and Cursor hook notes (attribution in [sources.md](sources.md)), read in full, restated here, nothing run. **Every row is that project's claim, valid for the version it names**; the vendor gives a verified version only where the table below shows one, and one Cursor contract was read from the shipped client on 2026-09-14. Hosts change per release: re-verify before writing to a host. The design rules for such hooks (levels, compaction, subagents, fail-open) are in `context-and-harness-engineering`, reference `always-on-rule-injection-hooks.md`.

## 1. What migrates, per the rule of this skill

Hooks stay in the "do not migrate, list in the hand-back" class (`SKILL.md` section 2). What this file adds is the **report**: for each hook the source had, name the target's tier from section 3 and one of three outcomes: an equivalent hook exists (rewrite by hand with the contract below), only an instruction file exists (the behavior survives as fixed text; levels, switching and subagent reach are lost), or nothing exists. An always-on rule file and hooks that inject the same text are **alternatives**: no hook can remove a rule from context, so keeping both makes switching off impossible and lower levels contradict the rule.

## 2. Hook contracts by host

### 2.1 Cursor (docs read 2026-09-14; client 3.20.17 on Windows read directly)

| Event | Output field | Delivery | Evidence |
|---|---|---|---|
| `sessionStart` | `additional_context` | Stored on the conversation and sent as system context with **every** request of that conversation | Field documented; persistence verified in the client |
| `beforeSubmitPrompt` | `continue: true` plus `additional_context` | Wrapped as a system reminder for that turn. Inline up to **10,000 characters**; longer payloads are written to a file the agent is told to read; above **1,000,000** the payload is dropped | Docs list only `continue` and `user_message`; the injection field was found in the client validator: **undocumented, version-dependent** |
| `subagentStart` | `permission`, `user_message` only | **No injection**: the client has an unused context slot the hook path never fills | Docs and client |
| `preToolUse`, `postToolUse` | `additional_context` exists | Costs a process per tool call; usually not worth it | Docs |

Rules of the contract:

- Stdout is parsed as JSON; empty stdout means "nothing to add", raw text is logged as a parse error and ignored. Exit code 2 means "block"; other non-zero codes fail open.
- `user_message` on `beforeSubmitPrompt` is shown only when `continue` is false, so a guidance hook never sets it.
- Every hook process gets a host version variable, the workspace root and its alias for the Claude-style project variable. The version variable is assigned in one place only, so it does not leak into terminals inside the host.
- **Windows cost and wrapper:** the payload goes through a temp file and the command runs inside `powershell -NoProfile -NonInteractive -ExecutionPolicy Bypass` reading the file as input; measured **1.05 to 1.3 s per hook run**, and `beforeSubmitPrompt` is awaited, so each prompt waits that long. macOS and Linux pipe directly.
- `sessionStart` is fire-and-forget: a prompt sent in the first fraction of a second can leave before the context attaches. **Cloud agents never fire `sessionStart`**; project-level `beforeSubmitPrompt` still runs.
- The host reloads `hooks.json` on save; a new chat is needed. A hooks tab and an output channel show executions and parse errors.
- Install by **merge**: keep foreign hooks, replace only your own entries (recognised by the script path in `command`) so a second install never duplicates; refuse a file that is not a valid JSON object; uninstall removes only your own entries and deletes the file only if nothing else was in it; refuse a checkout path with shell metacharacters.
- The host can also run hooks declared by a Claude-format plugin and then sets both its own and the Claude plugin variables; prefer the host's own output shape.
- Delivery test: hook execution is not delivery. Ask the model to quote the injected header after each step (start, level switch, off); the vendor's table records two passes and one step not run. A "subagent has no rules" check is expected to show none.

### 2.2 Output shapes of the other hook-capable hosts (vendor claims)

| Host | Events used | What to emit | Known traps |
|---|---|---|---|
| Claude Code | `SessionStart`, `UserPromptSubmit`, `SubagentStart`; `SessionStart` matcher `startup\|resume\|clear\|compact`; per-hook `timeout` in seconds | `SessionStart`: raw stdout is accepted. `SubagentStart`: structured `hookSpecificOutput` with `additionalContext` | Raw stdout on `SubagentStart` drops the context; the status-line setting is Claude-only |
| Codex (shares the Claude hook file) | same three | `hookSpecificOutput` with `hookEventName` and `additionalContext`; the mode still shows through that context line | **Do not emit `systemMessage`**: it renders as a yellow warning every session. A top-level `additionalContext` is not accepted |
| GitHub Copilot CLI and VS Code | `sessionStart`, `userPromptSubmitted`; file `version: 1`; separate `bash` and `powershell` command fields; `timeoutSec` | Top-level `additionalContext` on `sessionStart`; output ignored elsewhere | The VS Code variant sets only the Claude plugin-root variable (an install path containing `agent-plugins` under a `.vscode` folder), not the Copilot data variable: detect it by that path |
| Qoder | **No `SessionStart`**: `UserPromptSubmit` injects the ruleset on every prompt (first prompt initialises state); `PreToolUse` with a `task\|Task` matcher for subagents; plugin-root variable expanded by the host | `hookSpecificOutput` with `additionalContext` | One JSON object per invocation; the vendor emits a `SubagentStart` event name from a `PreToolUse` registration, not checked against the host docs |
| CodeBuddy | Loads the Claude-format manifests and expands the Claude plugin-root variable; adds its own plugin-root variable only for its hook processes | `hookSpecificOutput` JSON (raw stdout would also work but is echoed into the chat) | **Discards `SubagentStart` output**: no subagent injection |
| Cursor | section 2.1 | snake_case `additional_context` (+ `continue` on the prompt event) | Empty stdout when there is nothing to say |
| Grok Build | none used | none | Passive hook output **cannot inject** instructions, so hooks are not used; rely on a skill description plus an explicit command |
| Gemini CLI, Qwen Code | none used | none | Gemini auto-loads `hooks/hooks.json`: **do not place a Claude-named hook file there**. Qwen installs through Gemini compatibility, so levels do not persist |
| Hermes | `pre_llm_call` plugin hook | return a context payload | Context is persisted in stored history for cache-stable replay: re-inject only when the level changed or compaction removed the marker |
| OpenCode, Kilo | Plugin transform hooks on the system prompt, not shell hooks | push a system part every turn | Register the same function on **both** the context hook and the compaction hook, or the compaction request loses the rules and the provider cache |
| pi, Oh My Pi | `before_agent_start` extension hook | write a named structured section (keeps the cached prefix when other extensions change theirs); an array-shaped system prompt stays an array | Clear a stale section when the level is off |

## 3. Tier table: where each host reads always-on rules

Tier: **P** = plugin or hooks with levels, **E** = extension or manifest that loads the files but has no persistent levels, **I** = instruction file only. "Verified" is the version the vendor names; blank means none stated. All paths are claims to re-check.

| Host | Tier | Always-on instructions and skills | Hooks, levels, subagents | Verified |
|---|---|---|---|---|
| Claude Code | P | plugin manifest, commands, hook file | levels, statusline, subagent hook | |
| Codex | P | plugin manifest, same hook file | levels; subagent hook reachable | |
| CodeBuddy | P | Claude-format plugin unchanged; state in its own config dir | levels; no subagent injection | CLI 2.161.2 |
| Qoder | P | `AGENTS.md`; `.qoder/rules/`; skills via manifest | prompt-hook injection every turn; task-tool hook for subagents | |
| Cursor | P | `.cursor/rules/*.mdc` (instruction alternative) or hooks | levels; no subagent injection; no `sessionStart` in cloud | 3.20.17 |
| GitHub Copilot CLI | P | `AGENTS.md`, `.github/copilot-instructions.md`, `~/.copilot/copilot-instructions.md` | plugin hooks as 2.2 | |
| OpenCode | P | server plugin, `.opencode/command/` | system part every turn; `plugin` entry in `opencode.json` | |
| Kilo Code | P | the OpenCode plugin via `kilo.jsonc` (project or `~/.config/kilo/`); else `AGENTS.md` | as OpenCode | CLI 7.8.3 |
| pi | P | extension package | structured section each turn | |
| Oh My Pi | P | runs the pi extension unchanged | ruleset arrives every turn | 18.6.1 |
| Hermes Agent | P | native plugin | `pre_llm_call`; commands rewritten | |
| Devin CLI | E | `plugin.json`, skills | none | |
| Grok Build | E | root plugin manifest, skills, commands | hooks not usable for injection | |
| Goose | E | `AGENTS.md` from the git root down and `~/.agents/AGENTS.md`; `.goosehints` in `~/.config/goose/`; plugin imports skills as `name:skill` | no hooks, no levels | 1.53.0 |
| Kimi Code | E | manifest field points the system prompt at `AGENTS.md` every turn; skills double as slash commands | no hooks | 2.1.1 |
| OpenClaw | E | skills generated from the canonical ones; installed from a hub | none | |
| Gemini CLI | E | manifest `contextFileName` -> `AGENTS.md`; `commands/*.toml`; skills auto-discovered | do not use `hooks/hooks.json` for foreign hooks | |
| Qwen Code | E | Gemini-compatible extension install; commands migrated | no persistent levels | 0.24.7 |
| Antigravity CLI | E | `plugin.json`, skills, commands converted to skills, project `AGENTS.md` | no hooks | CLI 1.3.3 |
| Muse Code | I | project `AGENTS.md` (or `CLAUDE.md`) once the workspace is trusted; `~/.config/muse/AGENTS.md`; skills to `~/.agents/skills/` | none | 1.4.2 |
| Windsurf | I | `.windsurf/rules/*.md` | none | |
| Cline (extension, CLI) | I | `.clinerules/`; `~/.cline/rules/` or `~/Documents/Cline/Rules/`; project `AGENTS.md`; skills in `.agents/skills/` | none | CLI 3.0.68 |
| GitHub Copilot (IDE) | I | `.github/copilot-instructions.md` | none | |
| Antigravity IDE | I | root `AGENTS.md`; `.agents/rules/` for workspace rules | none | |
| CodeWhale | I | root `AGENTS.md`; fallbacks `CLAUDE.md`, `.claude/instructions.md` | none | |
| VS Code + Codex extension | I | `AGENTS.md` (root or `~/.codex/AGENTS.md`) | none (plugin row adds hooks) | |
| JetBrains Junie | I | `AGENTS.md` only after **Guidelines Path** is set in settings; legacy `.junie/guidelines.md` | none | |
| Amp | I | `AGENTS.md` from the working directory up to `$HOME`; `~/.config/amp/AGENTS.md`; falls back to `AGENT.md`, `CLAUDE.md` | none | |
| Factory Droid | I | `AGENTS.md` from the working directory to the git root (also under `.factory/`, `.agents/`); `~/.factory/AGENTS.md`; skills in `.factory/skills/` or `~/.factory/skills/` | none | |
| Command Code | I | `AGENTS.md` as project memory; skills `.commandcode/skills/` (global with a flag) or `.agents/skills/` | none | |
| Freebuff CLI | I | project `AGENTS.md` (or `CLAUDE.md` if none); `~/.agents.md`; skills `.agents/skills/` or `.claude/skills/`, project or home | none | |
| DeepSeek Harness | I | `AGENTS.md` (or `CLAUDE.md`) from the root to the working directory plus `~/.dsh/AGENTS.md` (`$DSH_HOME`), into the first request of each session; skills `~/.agents/skills/` | none | 0.2.0-rc.2 |
| Jules | I | root `AGENTS.md` | none | |
| Kiro | I | `.kiro/steering/*.md`, global or project | none | |
| Zed | I | worktree-root `AGENTS.md` among its default rule files | none | |
| Generic agents | I | `AGENTS.md` or the skill folders loaded directly | none | |

Reading the table: an **I** host gets the behavior as fixed text; a **P** host can keep levels. Always check "skills location" separately from "instruction file": several hosts read `AGENTS.md` but need skill folders copied by hand.

## 4. Rules for the migration report

1. For each source hook, record event, what it injected or checked, and the target tier; copy nothing.
2. If the goal was "keep this discipline on", prefer the portable instruction file on **I/E** targets and say levels and subagent reach are lost; on **P** targets offer to write the hook by hand from section 2.
3. Never write a hook into a host whose output cannot inject (Grok row) or whose subagent output is discarded (CodeBuddy row); state the gap.
4. Warn about latency where the host awaits the hook (Cursor on Windows) and about the single-file trap where the host auto-loads a hook path (Gemini).
5. Do not copy a project's rule file into a user-level bundle on a host that also reads the same file from the project (duplicate context, `SKILL.md` section 4).
6. Mark the report "per-host facts last verified" with the date of this file and the version column; a row with no version is unverified.
