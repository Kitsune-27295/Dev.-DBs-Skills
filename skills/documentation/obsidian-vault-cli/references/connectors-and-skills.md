# Connectors and official skills

Restated from the Obsidian Connectors help page and a video walkthrough, both as clipped 2026-12-02. Install commands and the agent list change; re-check <https://obsidian.md/help/connectors> before running one.

## What the connectors are

Official agent skills published by the Obsidian team in the open repository `obsidianmd/obsidian-skills` (<https://github.com/obsidianmd/obsidian-skills>). They teach an agent to write Obsidian-flavored notes, handle Bases and Canvas files, drive the running app through the CLI, and sync or publish without the desktop app. The user keeps the data; nothing is hosted by the connector.

| Skill | Purpose | Needs |
|:---|:---|:---|
| `obsidian-markdown` | Notes in Obsidian Flavored Markdown (wikilinks, embeds, callouts, properties) | File access only |
| `obsidian-bases` | Create and edit Bases (views, filters, formulas, summaries) | File access only |
| `json-canvas` | Create and edit Canvas files (JSON Canvas format) | File access only |
| `obsidian-cli` | Operate the vault through the CLI, including plugin and theme development | Running desktop app with CLI enabled, plus shell access |
| `obsidian-headless` | Sync and publish vaults from the command line without the app | Obsidian Headless (separate tool, installed from npm) |
| `defuddle` | Extract clean Markdown from web pages | Defuddle (separate tool) |
| `knap` | Render Markdown templates from JSON or CSV | Knap (separate tool) |

Bundled? No: Defuddle, Knap and Headless are separate tools; per the docs the skill asks before installing one from npm. Answer that prompt deliberately (supply-chain trade-off: `dependency-supply-chain`).

Format rules live in those skills. This pack does not restate or validate them; when a note, Base or Canvas must be valid, load or consult the official skill.

## Installing per agent (as documented)

| Agent | How |
|:---|:---|
| Claude (app) | Add Obsidian from the official Claude plugin directory |
| Claude Code CLI | `claude plugin marketplace add obsidianmd/obsidian-skills`, then `claude plugin install obsidian@obsidian-skills`; update later with `claude plugin update obsidian@obsidian-skills` |
| ChatGPT, Codex, Dots | Add Obsidian from the ChatGPT plugin directory (one plugin serves all three) |
| Antigravity | `agy plugin install https://github.com/obsidianmd/obsidian-skills` |
| Cursor | Install Obsidian from the Cursor Marketplace |
| Hermes | Hermes Marketplace, or `hermes plugins install obsidian` |
| Kiro | `kiro-cli powers install obsidian` |
| Grok Bot | "Add to Grok Bot" on the Obsidian plugin page |
| Muse | Ask Muse to install from the repository; it runs in Meta's cloud, so `obsidian-cli` does not work there, and Headless would sign in and sync inside Meta's cloud |
| GitHub Copilot, OpenCode, others | `npx skills add https://github.com/obsidianmd/obsidian-skills` (asks which agents), or copy `plugins/obsidian/skills/*` into the agent's skills folder (e.g. `~/.copilot/skills/` for Copilot) |

Installing a third-party plugin or skill runs or loads someone else's instructions into the agent. Do it only on the user's request, from the official source above, and prefer reading the repository content first. Packaging or hosting rules for skills: `skill-creation-workflow`.

## Requirements and limits

- The CLI skill needs: Obsidian desktop app running, **Command line interface** enabled (docs: Settings > General; the video says Settings > About > Advanced), and an agent able to run shell commands on that machine.
- Markdown, Bases and Canvas skills work in any agent that can read and write the vault's files, with no app running.
- The skills are plain Agent Skills, so they run wherever the host reads that format (the video lists Codex, Claude Code, Antigravity/Gemini, Grok Bot, Muse, Cursor, Hermes, Kiro, GitHub Copilot, OpenCode and more).
- Skills can be installed globally or scoped to the vault folder (per the video); the scope decides which projects see them.

## Why this matters for shared vaults

Per the video, because every agent reads the same skills and goes through the same CLI, edits come out consistent across Claude Code, Codex and Gemini via Antigravity: one bridge to one vault, which also lets a user rotate between subscriptions. The video also reports that an official MCP is planned rather than shipped; this is the presenter's statement, unverified here. Consistency is not safety: apply the preflight and tiers from [SKILL.md](../SKILL.md) regardless of which agent runs.

## Privacy

Connectors send nothing themselves. Notes an agent reads become part of the conversation and are processed by the user's model provider; check that provider's privacy terms before pointing an agent at a vault with sensitive notes.
