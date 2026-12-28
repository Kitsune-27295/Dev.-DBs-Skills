# Sources — `agent-rules-authoring`

> Historical record. Skill names here belong to earlier versions of the library: archived under `archive/skills/` or since renamed. None of them is served.

Verified 2026-12-03.

| Source | Retrieved status | What it contributed |
|---|---|---|
| Built-in Antigravity guide (`agy-customizations/SKILL.md` and `docs/rules.md`) | Read verbatim 2026-12-03 | Discovery locations (`.agents/rules/*.md`, `AGENTS.md`, `GEMINI.md`, `~/.gemini/config/`), 5-level loading precedence, deduplication by resolved path, `24,000`-byte per-file cap (after `@`-include expansion, line-boundary truncation), `20,000`-token `defaultRulesBudget` with demotion to path pointers, built-in exemption, no frontmatter on standalone `AGENTS.md`/`GEMINI.md` |
| `https://antigravity.google/docs/rules/` & `https://www.antigravityskills.org/antigravity-rules` | Grounded web search 2026-12-03 | Four `snake_case` triggers (`always_on`, `model_decision` + `description`, `glob` + `globs`, `manual`), silent-skip behavior on invalid trigger spelling or missing companion fields, CLI unavailability of `manual` rules |
| `https://antigravity.google/docs/permissions/` | Grounded web search 2026-12-03 | Strict permission precedence `Deny > Ask > Allow`, including `Ask` wildcard outranking narrower `Allow` entries |
| `https://agentskills.io/home` | Read verbatim 2026-12-03 | Separation between passive rules and modular on-demand Agent Skills (`SKILL.md`, `scripts/`, `references/`, `assets/`) |
| Owners in the earlier 150-skill library, now archived (poteto-help and a context skill) | Cross-referenced locally 2026-12-03 | Deterministic enforcement vs advisory prose, `.claude/rules/` (`paths:`) via poteto-help, `.cursor/rules/*.mdc` mapping via `context-and-harness-engineering` |
| `https://agents.md/` and `#examples` | Read 2026-12-04 (HTTP 200) | Purpose, no required fields, suggested sections, nearest-file precedence, relation to README, shape of the example file |
| `https://github.com/multica-ai/andrej-karpathy-skills` (`CLAUDE.md`) | Read 2026-12-04 (HTTP 200) | Four behavior principles, trade-off note, in own wording |
| tinh2/skills-hub-registry `prompt-engineering` | Read 2026-12-18 from a pasted copy; no LICENSE, ideas only | Topics only (specific requests, context, structure, pitfalls, verification), rewritten from scratch in `references/prompt-patterns.md`; no text copied |

## Reading limits & claims not adopted
- User-supplied third-party references (`lytos.org`, `inference.sh`, `medium.com`, `agenticskills.io`, `coreyhaines31/marketingskills`) were not directly fetched; no unverified claims or text were copied from them.
- CLI unavailability of `manual` rules comes from grounded search commentary rather than the built-in `docs/rules.md`; verify against the target Antigravity CLI version before relying on it.

## ECC full read (2026-12-28)

MIT, Copyright (c) 2026 Affaan Mustafa. Restated in own words.

- `upstream/ecc/skills/delivery-gate/SKILL.md`: what a hook may block on.
- `upstream/ecc/skills/gateguard/SKILL.md`: denial and parallel calls.
- `upstream/ecc/skills/inherit-legacy-style/SKILL.md`: rules derived from code.
- `upstream/ecc/skills/skill-comply/prompts/scenario_generator.md`: testing an ignored rule.

## Full read of upstream and archive (2026-12-28)

Mechanisms restated in own words.

- `upstream/chrome-devtools-mcp/docs/configuration.md` (BSD-3-Clause)
- `upstream/agy-fast/dist/mcp-server.mjs` (MIT)
- `archive/skills/01-dev/cloud-native-ai/agent-harness-setup/` (MIT (repository `LICENSE`))
- `archive/skills/01-dev/principles/principle-guard-the-context-window/references/tool-output-offload.md` (MIT (repository `LICENSE`))
- `archive/skills/01-dev/reverse-engineering/clean-room-reimplementation/references/licence-triage-and-modes.md` (MIT (repository `LICENSE`))

## Parity with pstack and superpowers (2026-12-28)

MIT. Restated in own words.

- `upstream/pstack/skills/correct/SKILL.md` (MIT)
- `upstream/superpowers/skills/writing-skills/references/CLAUDE_MD_TESTING.md` (MIT)
