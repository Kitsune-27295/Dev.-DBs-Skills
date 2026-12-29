# Sources

| Source | Contributed, or why nothing | Licence |
|---|---|---|
| `upstream/ecc/skills/agent-sort` | evidence-backed keep versus on-demand classification | MIT |
| `upstream/ecc/skills/agentic-os` | persistent file-based setup; external scheduler. Its `--cwd --command` headless form was not reused: not in the installed CLI help | MIT |
| `upstream/ecc/skills/claude-devfleet` | plan approval, dependency dispatch, reports, polling; auto-merge treated as a risk; its server and tool names are product detail | MIT |
| `upstream/ecc/skills/codehealth-mcp` | baseline and delta gate, never invent scores; vendor score bands not adopted | MIT |
| `upstream/ecc/skills/dmux-workflows` | pane versus worktree isolation, untracked files in worktrees | MIT |
| `upstream/ecc/skills/hermes-imports` | sanitising private workflows | MIT |
| `upstream/ecc/skills/hookify-rules` | pattern pitfalls, rule-file shape | MIT |
| `upstream/ecc/skills/nanoclaw-repl` | nothing: operating notes for that project's own REPL | MIT |
| `upstream/ecc/skills/nasiko-control-plane` | consent-gated pinned install, digest check, telemetry separate from install; its commands are product detail | MIT |
| `upstream/ecc/skills/openclaw-persona-forge` (SKILL, references, `gacha.py`, `gacha.sh`) | persona structure, dosing, real randomness; lobster theme, word pools and art style not adopted | MIT |
| `upstream/ecc/skills/plan-canvas` | review loop and listening requirement; its CLI is product detail | MIT |
| `upstream/ecc/skills/plan-orchestrate` | plan-to-chain compression and catalogue check | MIT |
| `upstream/ecc/skills/repo-scan` | pinned review-then-swap install; the scanner itself is external and not described | MIT |
| `upstream/ecc/skills/security-scan` | config audit surfaces and severity; its scanner package not recommended unreviewed, and its model-specific mode omitted | MIT |
| `upstream/ecc/skills/terminal-opener` (SKILL, script) | argv without shell, plan by default, inherited environment | MIT |
| `upstream/ecc/skills/workspace-surface-audit` | three-state surface inventory, never print values | MIT |
| `upstream/mattpocock-skills/skills/engineering/setup-matt-pocock-skills` | tracker, labels, glossary wiring and CLI traps | MIT |
| `upstream/mattpocock-skills/skills/in-progress/loop-me` | workflow specification interview | MIT |
| `upstream/mattpocock-skills/skills/in-progress/software-factory` | vocabulary, brakes, slot questions; product lists and prices not carried | MIT |

Additional checks, 2026-12-28: Claude Code hooks documentation (first part of the page); local `claude`, `gh` 2.108 help. Text is rewritten.

## Executed 2026-12-29

Hook and its two test commands with Python 3.13; regex widened to `-uf` and `+branch`. `gh` flags checked with
`gh --help` 2.108. Not run: the hook inside a harness, `gh` writes, GitLab.
