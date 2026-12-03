# Harness Install Matrix (skills folders, frontmatter, hooks, subagents)

Where each agent harness reads Agent Skills, and what else it honours. Built 2026-12-02 for the pack installer (`install_skills` MCP tool, `install_skills.py --agent`).

Evidence marks in every cell:

- **V**: read in the vendor's own docs on 2026-12-02 (URL in the Sources list).
- **I**: stated only in Impeccable's harness docs (repo pbakaus/impeccable, Apache-2.0, Copyright 2025 Paul Bakaus; `docs/HARNESSES.md`, `README.md`, `scripts/lib/transformers/providers.js`, `scripts/lib/utils.js`, `docs/CLI-CONTRACT.md`, read 2026-12-02). Unverified against the vendor.
- **?**: no source found; do not write there.

Paths change between releases. Re-check the vendor page before writing outside the folders the installer already uses.

## 1. Skill folders (what the pack installer writes)

`agent` is the value for the MCP `install_skills` tool and `install_skills.py --agent`. Hosts without an `agent` value are not in the installer because their native folder could not be verified; most of them read `.agents/skills`, so `agent: agents` (or `--target`) covers them.

| Harness | `agent` | Project folder | User folder | Also reads |
|---|---|---|---|---|
| Claude Code | claude | `.claude/skills` V | `~/.claude/skills` V | - |
| Codex CLI | codex | `.agents/skills` V (cwd up to repo root) | `~/.agents/skills` V; admin `/etc/codex/skills` V | no `.codex/skills` on the vendor page V |
| Antigravity (App, CLI, IDE) | antigravity | `.agents/skills` V (default) | `~/.gemini/config/skills` V | `.agent/skills` V (legacy, backward compatible); `~/.gemini/antigravity/skills` V (IDE legacy) |
| Cursor | cursor | `.cursor/skills` V | `~/.cursor/skills` V | `.agents`, `.claude`, `.codex` skills folders V |
| GitHub Copilot (VS Code) | copilot | `.github/skills` V | `~/.copilot/skills` V | `.claude/skills`, `.agents/skills` I |
| Gemini CLI | gemini | `.gemini/skills` V | `~/.gemini/skills` V | `.agents/skills` alias V (wins over `.gemini` in the same tier) |
| Kiro | kiro | `.kiro/skills` V | `~/.kiro/skills` V | `.agents/skills`, `~/.agents/skills` V (CLI 3.7.1+) |
| OpenCode | opencode | `.opencode/skills` V | `~/.config/opencode/skills` V | `.claude/skills`, `.agents/skills` and their `~` forms V |
| Qoder | qoder | `.qoder/skills` V | `~/.qoder/skills` V | - |
| Rovo Dev | rovodev | `.rovodev/skills` V | `~/.rovodev/skills` V | `.agents/skills`, `~/.agents/skills` V |
| Mistral Vibe | vibe | `.vibe/skills` V (trusted folders only) | `~/.vibe/skills` V | `.agents/skills`, `~/.agents/skills` V |
| Grok Build | grok | `.grok/skills` V | `~/.grok/skills` V | `~/.agents/skills` V; Claude Code skills V |
| Hermes Agent | hermes | `.hermes/skills` V (git checkout, after `hermes skills trust`) | `~/.hermes/skills` V | project `.agents/skills` V; `~/.agents/skills` only via `skills.external_dirs` V |
| Devin | devin | `.devin/skills` V | `~/.config/devin/skills` V; Windows `%APPDATA%\devin\skills` V | `.agents`, `.windsurf`, `.kiro`, `.claude`, `.github`, `.codex` skills folders V |
| DeepSeek Harness | dsh | `.dsh/skills` V | `$DSH_HOME/skills`, default `~/.dsh/skills` V | `.agents/skills`, `$DSH_AGENTS_HOME/skills` (default `~/.agents/skills`) V |
| Replit Agent | use agents | `.agents/skills` V | none documented | - |
| Pi | use agents | `.pi/skills` I | `~/.pi/agent/skills` I | `.agents/skills`, `~/.agents/skills` V |
| Oh My Pi | use agents | `.omp/skills` I | `~/.omp/agent/skills` I | `.agents/skills` I |
| Trae / Trae China | use target | `.trae/skills` / `.trae-cn/skills` I | `~/.trae/skills` / `~/.trae-cn/skills` I | ? (vendor page did not render) |
| Veto | use target | `.veto/skills` I | ? | ? |
| Muse | use target | none | ? (two unverified Impeccable-side claims: `~/workspace/custom-skills`, and `~/.agents/skills/` in `per-host-hook-contracts.md`; neither is a vendor doc) | - |

## 2. Frontmatter honoured beyond `name` and `description`

The Agent Skills spec defines `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`. Unknown keys are ignored by every harness listed (I); the pack's own rule (only `name` and `description`) is portable everywhere.

| Harness | Extra keys honoured | Mark |
|---|---|---|
| Claude Code | `user-invocable`, `argument-hint`, `disable-model-invocation`, `allowed-tools`, `model`, `effort`, `context`, `agent`, `hooks` | I |
| Codex CLI | none in frontmatter (validator rejects unknown top-level keys, I); UI metadata in sidecar `agents/openai.yaml` (`interface`, `policy.allow_implicit_invocation`, `dependencies`) | V |
| Antigravity | documents only `name` (optional, defaults to folder) and `description` | V |
| Cursor | `paths` (`globs` legacy), `disable-model-invocation`, `icon`, `color`, `metadata` | V |
| GitHub Copilot | `argument-hint`, `user-invocable`, `disable-model-invocation`, `context: fork` (experimental) | V |
| Gemini CLI | none documented beyond name and description; others parsed and ignored (I) | V |
| Kiro | `license`, `compatibility`, `metadata` (name 64 chars, description 1,024) | V |
| OpenCode | `disable-model-invocation`, `metadata.opencode/autoinvoke`; `license`, `compatibility` accepted, not interpreted | V |
| Qoder | not documented on the skills page | ? |
| Rovo Dev | `allowed-tools`, `license`, `compatibility`, `metadata` | V |
| Mistral Vibe | `user-invocable`, `disable-model-invocation`, `allowed-tools` | V |
| Grok Build | `when-to-use`, `paths`, `allowed-tools` (no effect), `argument-hint`, `user-invocable`, `disable-model-invocation`, `metadata`; `model`, `effort`, `license`, `compatibility` accepted, not applied | V |
| Hermes Agent | `version`, `platforms`, `metadata` (`metadata.hermes.*` toolset gates), `required_environment_variables` | V |
| Devin | `allowed-tools`, `triggers` (user, model), `permissions` (allow, deny, ask), `subagent`, `agent` | V |
| DeepSeek Harness | `whenToUse`, `metadata`, `disable-model-invocation`, `user-invocable` | V |
| Pi | `license`, `compatibility`, `metadata`, `allowed-tools` (parsed, ignored), `disable-model-invocation` | V |

Rule: `allowed-tools` means different things (restriction, pre-approval, or nothing) per host; Impeccable omits it for Claude Code because it blocked skill activation in non-interactive sessions (Impeccable issue 736, I). Do not rely on it for safety.

## 3. Hooks, subagents and the ask-the-user tool

All cells **I** (Impeccable docs; vendor pages not read for these surfaces) unless marked V. This table only says where an after-edit hook manifest lives; hook events, output shapes and the always-on tier per host are owned by [per-host-hook-contracts.md](per-host-hook-contracts.md).

| Harness | Hook manifest | Subagent format | Ask-the-user tool |
|---|---|---|---|
| Claude Code | `.claude/settings.json` (`PostToolUse`, `Stop`, `SessionStart`) | `.claude/agents/*.md` (name, description, tools, model, effort, maxTurns) | `AskUserQuestion` |
| Codex CLI | `.codex/hooks.json` or `$CODEX_HOME/hooks.json`; needs `/hooks` trust; off on Windows | TOML in the skill's own `agents/` folder, or `.codex/agents/` | structured user-input tool when available, else chat |
| Cursor | `.cursor/hooks.json` (`postToolUse`) | `.cursor/agents/*.md` (model, readonly) | ask in chat |
| GitHub Copilot | `.github/hooks/*.json` (default branch) | `.github/agents/*.agent.md` (name, description) | ask in chat |
| Grok Build | `.grok/hooks/*.json`; needs `/hooks-trust`; also reads Claude hooks | `.grok/agents/*.md` (Claude-compatible) | `AskUserQuestion` |
| Gemini CLI | `.gemini/settings.json` (`BeforeTool`, `AfterAgent`; no per-edit) | none emitted | ask in chat |
| Antigravity | `.agents/hooks.json` (beside `.agents`, not `.agent`); global `~/.gemini/config/hooks.json` | supported, no stable file format | ask in chat |
| Hermes Agent | Python plugin, enabled with `hermes plugins enable` | none | ask in chat |
| Devin | `.devin/hooks.v1.json`, plus Claude-format `.claude/settings.json` | `.devin/agents/`, `.agents/agents/`, `~/.config/devin/agents/`; `subagent` key V | `ask_user_question` when available |
| DeepSeek Harness | in-process plugins (cordis.yml), no manifest | preset config only | `ask_user_question` |
| OpenCode | none | none; slash command needs `.opencode/commands/<name>.md` | `question` tool |
| Kiro, Qoder, Rovo Dev, Vibe, Pi, Oh My Pi, Trae, Veto, Muse | none documented | none | ask in chat |

Harnesses without a subagent format run reviewer roles inline; skills that spawn subagents must degrade loudly there.

## 4. Claims checked for the pack installer

| Claim (ledger L4) | Result | Action |
|---|---|---|
| Codex user folder is `~/.agents/skills`, not `~/.codex/skills` | Confirmed V (project `.agents/skills` too) | Installer fixed for both scopes |
| Antigravity native project folder is `.agent/skills` | Refuted V: vendor default is `.agents/skills`; `.agent/skills` is legacy | Installer unchanged (`.agents/skills`) |
| Pack misses about 15 harnesses | 11 added with vendor-verified folders; Pi, Oh My Pi, Trae, Trae China, Veto, Muse left out (native folders unverified) | Use `agents` or `target_dir` for those |

## Sources (fetched 2026-12-02)

- Codex: https://learn.chatgpt.com/docs/build-skills (308 from developers.openai.com/codex/skills)
- Antigravity: https://antigravity.google/docs/skills
- Cursor: https://cursor.com/docs/context/skills (308 to docs.grok.com/build/agents-window/skills)
- GitHub Copilot: https://code.visualstudio.com/docs/agents/reference/agent-skills-reference and https://code.visualstudio.com/docs/copilot/customization/agent-skills
- Gemini CLI: https://geminicli.com/docs/cli/skills/
- Kiro: https://kiro.dev/docs/skills/
- OpenCode: https://opencode.ai/docs/skills/
- Qoder: https://docs.qoder.com/extensions/skills
- Rovo Dev: https://support.atlassian.com/rovo/docs/extend-rovo-dev-cli-with-agent-skills
- Mistral Vibe: https://docs.mistral.ai/vibe/code/cli/skills
- Grok Build: https://docs.grok.com/build/features/skills-plugins-marketplaces (301 from docs.x.ai)
- Hermes Agent: https://hermes-agent.nousresearch.com/docs/user-guide/features/skills
- Devin: https://docs.devin.ai/cli/extensibility/skills/overview
- DeepSeek Harness: https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md
- Pi: https://github.com/badlogic/pi-mono/blob/main/packages/coding-agent/docs/skills.md (only the `.agents` folders are literal)
- Replit: https://docs.replit.com/replitai/skills
- Not usable: https://docs.trae.ai/ide/skills (page body did not render); https://agentskills.io/clients.md (client list not in the served text)
