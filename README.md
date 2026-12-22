# Dev.-DBs-Skills

Catálogo unificado de **Agent Skills** portáteis ([`agentskills.io`](https://agentskills.io)) para **Claude Code**, **Antigravity IDE**, **Codex CLI**, **Cursor**, **VS Code** e **Windsurf**, utilizáveis e instaláveis via **servidor MCP (*stdio*)** ou **CLI Python / `npx skills`**.

---

## O que este projeto faz

Catálogo modular de **149 Agent Skills** organizadas em **7 escopos numerados** (`skills/01-dev/` + escopos especializados `skills/02-`..`07-`), permitindo carregar via MCP ou instalar **apenas o sub-MCP do escopo necessário** ao projeto:

- **`01-dev/` (111 skills — Engenharia de Software):** preserva integralmente todas as 83 skills originais (60 de `cursor/plugins/pstack` + pack-original/vendored), 9 skills de engenharia adicionadas na expansão inicial 6 skills de ecossistemas/workspaces (`workspace-ecosystems`), 6 de qualidade web (`web-quality`) e 6 de engenharia reversa (`reverse-engineering`, 2 delas vendorizadas sem modificação), em 10 subcategorias:
  - **Pilares (3):** `automate-me`, `poteto-help`, `setup-pstack`.
  - **Arquitetura & Migração (6):** `architect`, `backend-and-api-engineering`, `blast-radius`, `codebase-migration-protocol`, `correct`, `knowledge-map`.
  - **Princípios de Engenharia (24):** `principle-*`.
  - **Cloud-Native, Agentes & Harness (15):** `agent-rules-authoring`, `ai-evals`, `arena`, `deliverable-formats`, `docker-and-podman`, `headless-agent-driving`, `ketchup`, `ketchup-video`, `make-bot-ui`, `mcp-server-architect`, `recall`, `reflect`, `skill-creation-workflow`, `swarm`, `unslop`.
  - **Documentação, Pesquisa Oficial & Visual (17):** `canvas-design`, `diagramming-systems`, `docx`, `frontend-design`, `gsap-core`, `gsap-performance`, `gsap-plugins`, `gsap-timeline`, `mermaid-diagram`, `official-docs-research`, `pdf`, `pptx`, `teach`, `technical-writing`, `theme-factory`, `ui-design-system`, `xlsx`.
  - **Workflow, Git & Modos de Pensamento (10):** `bro`, `figure-it-out`, `git-branch-and-pull-requests`, `how`, `in-your-own-words`, `poteto-mode`, `reframe`, `sharpen`, `show-me-your-work`, `why`.
  - **Verificação, Bancos, Stacks & Segurança (18):** `benchmark-checklist`, `create-formal-verification-skill`, `create-verification-skill`, `database-audit`, `database-diagnostics`, `dotnet-csharp-patterns`, `github-actions-security-and-ci`, `interrogate`, `maintain-formal-verification-skill`, `maintain-verification-skill`, `no-comments`, `no-prose`, `react-nextjs-performance`, `rust-best-practices`, `spring-boot-java`, `statechart`, `tdd`, `typescript-best-practices`.
  - **Ecossistemas & Workspaces (6):** `component-authoring`, `ecosystem-ops`, `package-authoring`, `verify-cap`, `verify-nv`, `workspace-ops`.
  - **Qualidade Web (6):** `accessibility`, `best-practices`, `core-web-vitals`, `performance`, `seo`, `web-quality-audit`.
  - **Engenharia Reversa (6):** `clean-room-reimplementation`, `craft-anything`, `craft-anything-rebuild-workflow`, `craft-anything-setup-and-operation`, `rea-setup-and-environment`, `reverse-engineer-anything`.
- **`02-media-and-video/` (4 skills):** `ffmpeg`, `motion-graphics`, `raster-image-workflows`, `svg-character-animation`.
- **`03-game-dev/` (1 skill):** `phaser-animations`.
- **`04-cad-and-3d/` (1 skill):** `freecad-python-scripting`.
- **`05-product-and-ops/` (3 skills):** `brain-dump-capture`, `meeting-minutes`, `product-launch-and-store-notes`.
- **`06-second-brain/` (10 skills):** `deepread`, `document-architect`, `json-canvas`, `obsidian-bases`, `obsidian-markdown`, `second-brain-harness`, `source-ingest`, `verify-sb`, `weak-signal-synthesizer`, `web-research-agent`.
- **`07-narrative-vault/` (19 skills):** `anime-image-prompt-synthesis`, `authors-council`, `canon-query`, `chapter-workflow`, `character-psychology-profiler`, `conflict-arbitration`, `dossier-compile`, `fact-placement`, `foreshadowing-audit`, `lore-brain-dump`, `narrative-architecture-audit`, `prose-revision`, `reader-sim`, `revision-pass`, `scene-drafting`, `story-arc`, `story-coauthor`, `story-critique`, `tone-and-voice-audit`.

## Por que usar este repositório

- **Zero dependências externas em runtime:** tanto o servidor MCP em Node.js ESM ([bin/mcp-server.mjs](bin/mcp-server.mjs)) como os scripts CLI ([install_skills.py](install_skills.py) e [check_skills.py](check_skills.py)) usam exclusivamente bibliotecas padrão.
- **Dupla via de consumo (MCP + instalação local):** carregue instruções sob demanda via *progressive disclosure* (`skill://index.json`, `get_skill`) sem poluir o contexto com todas as skills de uma vez, ou instale uma seleção exata no workspace/máquina.
- **Integridade verificada por SHA-256 e validação estática:** cada arquivo em `skills/` possui hash registrado em [MANIFEST.sha256](MANIFEST.sha256) e passa por validação de frontmatter, links relativos e referências cruzadas.
- **Portabilidade multi-agente:** o instalador (`install_skills`, `--agent` no Python) conhece `claude`, `antigravity`, `agents`, `codex`, `cursor`, `copilot`, `devin`, `dsh`, `gemini`, `grok`, `hermes`, `kiro`, `opencode`, `qoder`, `rovodev` e `vibe`.
---

## Início Rápido (Getting Started)

> **Pré-requisitos:** **Node.js >= 18** para o servidor MCP (ou `npx skills`), e/ou **Python 3.9+** para os scripts locais.

### 1. Conectar via MCP direto do GitHub (sem clonar)

**Claude Code:**

```bash
claude mcp add dev-dbs-skills -- npx -y github:Kitsune-27295/Dev.-DBs-Skills
```

**Codex CLI:**

```bash
codex mcp add dev-dbs-skills -- npx -y github:Kitsune-27295/Dev.-DBs-Skills
```

**Antigravity IDE (`mcp_config.json`), Cursor, Windsurf ou Claude Desktop:**

```json
{
  "mcpServers": {
    "dev-dbs-skills": {
      "command": "npx",
      "args": ["-y", "github:Kitsune-27295/Dev.-DBs-Skills"]
    }
  }
}
```

**VS Code (`.vscode/mcp.json`):**

```json
{
  "servers": {
    "dev-dbs-skills": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "github:Kitsune-27295/Dev.-DBs-Skills"]
    }
  }
}
```

**Sub-MCPs modulares por escopo (recomendado para economizar janela de contexto):**

```bash
# Listar os escopos disponíveis e gerar snippet pronto para mcp_config.json:
node bin/mcp-server.mjs --list-scopes
node bin/mcp-server.mjs --scope 01-dev --print-mcp-config

# Ativar apenas um sub-MCP dedicado (01-dev .. 07-narrative-vault):
node bin/mcp-01-dev.mjs
node bin/mcp-06-second-brain.mjs
node bin/mcp-server.mjs --scope 01-dev,02-media-and-video
```

**Execução MCP completa a partir de um clone local:**

```json
{
  "mcpServers": {
    "dev-dbs-skills": {
      "command": "node",
      "args": ["/caminho/para/Dev.-DBs-Skills/bin/mcp-server.mjs"]
    }
  }
}
```

Depois de conectado, basta pedir ao agente no chat:
- *"Lista ou pesquisa skills de arquitetura/princípios neste MCP e aplica `architect`."*
- *"Usa `install_skills` para instalar `interrogate`, `sharpen` e `tdd` neste projeto para o Antigravity/Claude."*

### 2. Instalar via CLI sem servidor MCP

**Script Python incluído ([install_skills.py](install_skills.py)):**

```bash
# Instalar todas as skills no projeto atual (./.claude/skills)
python install_skills.py --project .

# Instalar globalmente no usuário (~/.claude/skills)
python install_skills.py --user

# Instalar num diretório específico (ex.: Antigravity global ou .agents/skills do projeto)
python install_skills.py --target ~/.gemini/config/skills

# Instalar apenas um escopo específico (ex.: 01-dev ou 02-media-and-video)
python install_skills.py --project . --scope 01-dev

# Pré-visualizar ou sobrescrever skills modificadas
python install_skills.py --target ~/.gemini/config/skills --dry-run
python install_skills.py --target ~/.gemini/config/skills --force
```

**CLI `npx skills` (alvo explícito de agentes):**

```bash
# Global apenas para Claude Code e Antigravity IDE (evite -a '*')
npx skills add Kitsune-27295/Dev.-DBs-Skills -g -a claude,antigravity --copy -y

# Apenas uma skill específica
npx skills add Kitsune-27295/Dev.-DBs-Skills -g -a claude,antigravity -s 'architect' --copy -y
```

---

### 3. Instalar como plugin do Claude Code (por categoria)

O repositório é também um *marketplace* do Claude Code ([.claude-plugin/marketplace.json](.claude-plugin/marketplace.json)): cada categoria de `skills/` é um plugin, e `dev-dbs-all` traz todas. As skills de plugin são invocadas com prefixo (`/dev-dbs-architecture:architect`).

```text
/plugin marketplace add Kitsune-27295/Dev.-DBs-Skills
/plugin install dev-dbs-architecture@dev-dbs-skills
/plugin install dev-dbs-all@dev-dbs-skills
```

## Como o Servidor MCP Funciona

Implementado em [src/mcp-core.mjs](src/mcp-core.mjs) e exposto em [bin/mcp-server.mjs](bin/mcp-server.mjs) (compatível com MCP `2024-11-05`, `2025-03-26`, `2025-06-18`, `2025-11-25` e `2026-07-28`):

| Superfície MCP | Identificadores | O que faz |
|---|---|---|
| **Tools — Descoberta & Uso** | `list_skills`, `search_skills`, `get_skill`, `read_skill_file` | Lista/pesquisa as skills, lê `SKILL.md` sob demanda (com `include_references` opcional) e acede a `references/sources.md`, templates e scripts `.sql` com proteção contra *path traversal*. |
| **Tools — Instalação & Auditoria** | `install_skills`, `check_installed_skills` | Copia 1, várias ou todas (`["*"]`) as skills para `claude`, `antigravity`, `agents`, `codex`, `cursor` ou `target_dir`, verifica hashes SHA-256 em [MANIFEST.sha256](MANIFEST.sha256) e valida links/frontmatter. |
| **Resources** | `skill://index.json`, `skill://{name}/{+path}` | Expõe o catálogo JSON completo e qualquer arquivo interno via URI `skill://`. |
| **Prompts** | Todas as skills em `prompts/list` / `prompts/get` | Permite invocar qualquer skill como *prompt*/*slash* do cliente MCP com argumento opcional `context`. |

---

## Catálogo Completo

| # | Categoria | Skill | Resumo |
|---:|---|---|---|
| 1 | Skills Pilares | [`automate-me`](skills/01-dev/pillars/automate-me/SKILL.md) | Draft or revise a personal `-mode` skill via skill authoring and `unslop`, optionally pulling fresh evidence from recent transcripts... |
| 2 | Skills Pilares | [`poteto-help`](skills/01-dev/pillars/poteto-help/SKILL.md) | Guides users through pstack setup, /poteto-mode, start-of-task skill selection (max 3 skills, process -> implementation -> review, p... |
| 3 | Skills Pilares | [`setup-pstack`](skills/01-dev/pillars/setup-pstack/SKILL.md) | Configure which models pstack uses per role, complexity levels 0-4, subagent model routing, 4 KB always-on budget, and fallback poli... |
| 4 | Arquitetura & Design | [`architect`](skills/01-dev/architecture/architect/SKILL.md) | Sketch types, signatures, and module seams before code using Matt Pocock deep-module vocabulary (Module, Interface, Implementation,... |
| 5 | Arquitetura & Design | [`backend-and-api-engineering`](skills/01-dev/architecture/backend-and-api-engineering/SKILL.md) | Design, scaffold, and harden backend services and REST/GraphQL/gRPC APIs: size workload assumptions first (read/write ratio, p99 QPS... |
| 6 | Arquitetura & Design | [`blast-radius`](skills/01-dev/architecture/blast-radius/SKILL.md) | Find what a change could break beyond the diff across six axes (Code, Data, Interfaces, Tests, Docs, Release), gate migrations/break... |
| 7 | Arquitetura & Design | [`codebase-migration-protocol`](skills/01-dev/architecture/codebase-migration-protocol/SKILL.md) | Language-agnostic protocol for migrating a legacy codebase across languages, runtimes, or frameworks (C/C++/Fortran/Python/Java/JS t... |
| 8 | Arquitetura & Design | [`correct`](skills/01-dev/architecture/correct/SKILL.md) | Apply the SpaceXSI Inverse Trust Pyramid and pstack /correct ratchet: turn repeated agent mistakes into architecture, directory-stru... |
| 9 | Arquitetura & Design | [`knowledge-map`](skills/01-dev/architecture/knowledge-map/SKILL.md) | Give an AI agent a persistent, auditable map of a folder (code, docs, notes) so it answers structural questions without crawling fil... |
| 10 | Princípios de Engenharia | [`principle-attack-the-premise`](skills/01-dev/principles/principle-attack-the-premise/SKILL.md) | Apply when two or more fixes that share one premise have failed the same gate. Write the premise down and test it directly before yo... |
| 11 | Princípios de Engenharia | [`principle-boundary-discipline`](skills/01-dev/principles/principle-boundary-discipline/SKILL.md) | Apply when wiring validation, error handling, or framework adapters. Concentrate guards at system boundaries (CLI, config, network,... |
| 12 | Princípios de Engenharia | [`principle-build-the-lever`](skills/01-dev/principles/principle-build-the-lever/SKILL.md) | Apply to any non-trivial work, not just bulk work: edits, migrations, analyses, checks. Build the tool that does it or proves it (co... |
| 13 | Princípios de Engenharia | [`principle-encode-lessons-in-structure`](skills/01-dev/principles/principle-encode-lessons-in-structure/SKILL.md) | Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. Encode the rule as a lin... |
| 14 | Princípios de Engenharia | [`principle-exhaust-the-design-space`](skills/01-dev/principles/principle-exhaust-the-design-space/SKILL.md) | Apply when facing a novel UI interaction or architectural decision with no precedent in the codebase. Build 2-3 competing prototypes... |
| 15 | Princípios de Engenharia | [`principle-experience-first`](skills/01-dev/principles/principle-experience-first/SKILL.md) | Apply when product, UX, or feature-scope tradeoffs come up. Choose user delight over implementation convenience; ship fewer polished... |
| 16 | Princípios de Engenharia | [`principle-explain-the-number`](skills/01-dev/principles/principle-explain-the-number/SKILL.md) | Apply before you measure, and before you trust, report, or act on a number you measured: a speedup, a regression, a throughput, a la... |
| 17 | Princípios de Engenharia | [`principle-fix-root-causes`](skills/01-dev/principles/principle-fix-root-causes/SKILL.md) | Apply when debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when... |
| 18 | Princípios de Engenharia | [`principle-foundational-thinking`](skills/01-dev/principles/principle-foundational-thinking/SKILL.md) | Apply SpaceXSI foundations-before-software-factories and Matt Pocock software-factory design: choose core types/data structures, seq... |
| 19 | Princípios de Engenharia | [`principle-guard-the-context-window`](skills/01-dev/principles/principle-guard-the-context-window/SKILL.md) | Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summari... |
| 20 | Princípios de Engenharia | [`principle-laziness-protocol`](skills/01-dev/principles/principle-laziness-protocol/SKILL.md) | Apply Ponytail lazy-senior-dev discipline and Reuse-First Ladder: solve the whole problem with the least new code (skip -> codebase... |
| 21 | Princípios de Engenharia | [`principle-make-operations-idempotent`](skills/01-dev/principles/principle-make-operations-idempotent/SKILL.md) | Apply when designing idempotent commands, database transactions, race-condition ladders (unique constraint, atomic conditional UPDAT... |
| 22 | Princípios de Engenharia | [`principle-migrate-callers-then-delete-legacy-apis`](skills/01-dev/principles/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | Apply when introducing a new internal API while old callers still exist. Migrate callers and delete the old API in the same wave ins... |
| 23 | Princípios de Engenharia | [`principle-minimize-reader-load`](skills/01-dev/principles/principle-minimize-reader-load/SKILL.md) | Apply when reviewing or shaping code that's hard to trace. Count layers between question and answer, and hidden state in the reader'... |
| 24 | Princípios de Engenharia | [`principle-model-the-domain`](skills/01-dev/principles/principle-model-the-domain/SKILL.md) | Apply when writing stateful logic, or when code branches a lot, keeps several booleans or flags in sync, grows an if/else chain per... |
| 25 | Princípios de Engenharia | [`principle-never-block-on-the-human`](skills/01-dev/principles/principle-never-block-on-the-human/SKILL.md) | Apply when tempted to ask 'should I do X?' on reversible work. Use when invoking principle-never-block-on-the-human. |
| 26 | Princípios de Engenharia | [`principle-outcome-oriented-execution`](skills/01-dev/principles/principle-outcome-oriented-execution/SKILL.md) | Apply during planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture; don't preserve smo... |
| 27 | Princípios de Engenharia | [`principle-prove-it-works`](skills/01-dev/principles/principle-prove-it-works/SKILL.md) | Apply after completing a task, before declaring done. Verify against the real artifact (run the feature, read the actual value, insp... |
| 28 | Princípios de Engenharia | [`principle-redesign-from-first-principles`](skills/01-dev/principles/principle-redesign-from-first-principles/SKILL.md) | Apply when integrating a new requirement into an existing design. Use when invoking principle-redesign-from-first-principles. |
| 29 | Princípios de Engenharia | [`principle-separate-before-serializing-shared-state`](skills/01-dev/principles/principle-separate-before-serializing-shared-state/SKILL.md) | Apply when concurrent actors might write to the same file, branch, key, or state object. Eliminate the sharing first; serialize stru... |
| 30 | Princípios de Engenharia | [`principle-sequence-verifiable-units`](skills/01-dev/principles/principle-sequence-verifiable-units/SKILL.md) | Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs. Break work into small uni... |
| 31 | Princípios de Engenharia | [`principle-subtract-before-you-add`](skills/01-dev/principles/principle-subtract-before-you-add/SKILL.md) | Apply when sequencing an addition, refactor, simplification, or safe deletion audit (Ponytail Gain): remove dead code, redundant val... |
| 32 | Princípios de Engenharia | [`principle-test-behavior-not-implementation`](skills/01-dev/principles/principle-test-behavior-not-implementation/SKILL.md) | Apply when you write, change, or keep a test. Assert what the code's users can observe, so that the test fails when that behavior br... |
| 33 | Princípios de Engenharia | [`principle-type-system-discipline`](skills/01-dev/principles/principle-type-system-discipline/SKILL.md) | Apply when designing types, reviewing a function signature, or writing code in any statically-typed language. Make illegal states un... |
| 34 | Cloud-Native, Agentes & Harness | [`agent-harness-setup`](skills/01-dev/cloud-native-ai/agent-harness-setup/SKILL.md) | Boots and diagnoses one standard AI agent harness in a project for Claude Code and Antigravity: instruction files, a PreToolUse writ... |
| 35 | Cloud-Native, Agentes & Harness | [`agent-rules-authoring`](skills/01-dev/cloud-native-ai/agent-rules-authoring/SKILL.md) | Creates, audits and keeps lean the instruction files agents read: `CLAUDE.md`, `AGENTS.md` (agents.md format), `GEMINI.md` and `.age... |
| 36 | Cloud-Native, Agentes & Harness | [`ai-evals`](skills/01-dev/cloud-native-ai/ai-evals/SKILL.md) | Builds the evaluation loop for an LLM app, RAG pipeline or agent: collect realistic questions and full traces, run error analysis (o... |
| 37 | Cloud-Native, Agentes & Harness | [`arena`](skills/01-dev/cloud-native-ai/arena/SKILL.md) | Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use when asked for /aren... |
| 38 | Cloud-Native, Agentes & Harness | [`deliverable-formats`](skills/01-dev/cloud-native-ai/deliverable-formats/SKILL.md) | Routes a finished deliverable (editable doc, slide deck, design/prototype, animation/video, dashboard, spreadsheet, whiteboard) to t... |
| 39 | Cloud-Native, Agentes & Harness | [`docker-and-podman`](skills/01-dev/cloud-native-ai/docker-and-podman/SKILL.md) | Design, optimize, harden, and troubleshoot OCI containers across Docker, Docker Compose, and daemonless rootless Podman: multi-stage... |
| 40 | Cloud-Native, Agentes & Harness | [`headless-agent-driving`](skills/01-dev/cloud-native-ai/headless-agent-driving/SKILL.md) | Drive an AI coding-agent CLI (Claude Code, Codex, Gemini CLI, OpenCode, Aider, Copilot, Grok, Kimi and others) as an unattended subp... |
| 41 | Cloud-Native, Agentes & Harness | [`ketchup`](skills/01-dev/cloud-native-ai/ketchup/SKILL.md) | Catch the user up on what changed in this chat since their last message, in plain words and small visuals. List every item waiting o... |
| 42 | Cloud-Native, Agentes & Harness | [`ketchup-video`](skills/01-dev/cloud-native-ai/ketchup-video/SKILL.md) | Catch the user up like /ketchup, with a short subtitled video of slides for what happened and the waiting calls as text under it. Us... |
| 43 | Cloud-Native, Agentes & Harness | [`make-bot-ui`](skills/01-dev/cloud-native-ai/make-bot-ui/SKILL.md) | Build a custom server-backed UI (page, dashboard, buttons) that wakes a webhook bot while keeping the sender key on the server and o... |
| 44 | Cloud-Native, Agentes & Harness | [`mcp-server-architect`](skills/01-dev/cloud-native-ai/mcp-server-architect/SKILL.md) | Design, document, implement, containerize, and manage the full CRUD lifecycle of Model Context Protocol (MCP) servers across local s... |
| 45 | Cloud-Native, Agentes & Harness | [`recall`](skills/01-dev/cloud-native-ai/recall/SKILL.md) | Reconstruct working context from chat history, live state, dated chief-of-staff wiki logs, and shared records; or compact in-flight... |
| 46 | Cloud-Native, Agentes & Harness | [`reflect`](skills/01-dev/cloud-native-ai/reflect/SKILL.md) | Mine the active transcript for durable learnings and route each to a concrete edit on an existing skill, audit and prune project aut... |
| 47 | Cloud-Native, Agentes & Harness | [`skill-creation-workflow`](skills/01-dev/cloud-native-ai/skill-creation-workflow/SKILL.md) | Owns the lifecycle of an Agent Skill (SKILL.md) and agentskills.io spec facts: capture intent and a baseline, run admission, design... |
| 48 | Cloud-Native, Agentes & Harness | [`swarm`](skills/01-dev/cloud-native-ai/swarm/SKILL.md) | Fan out N parallel workers, drain them, and return one report. Use when asked for /swarm, 'swarm this', or parallel coverage, races,... |
| 49 | Cloud-Native, Agentes & Harness | [`unslop`](skills/01-dev/cloud-native-ai/unslop/SKILL.md) | Cut AI tells from any writing while preserving meaning and intended tone. Not for stripping code comments (`no-comments`) or structu... |
| 50 | Documentação & Ensino | [`canvas-design`](skills/01-dev/documentation/canvas-design/SKILL.md) | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to crea... |
| 51 | Documentação & Ensino | [`diagramming-systems`](skills/01-dev/documentation/diagramming-systems/SKILL.md) | Author, lay out, and validate standalone editable system diagrams (.drawio mxGraph XML and explorable single-file HTML architecture/... |
| 52 | Documentação & Ensino | [`docx`](skills/01-dev/documentation/docx/SKILL.md) | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templates (.dotx fi... |
| 53 | Documentação & Ensino | [`frontend-design`](skills/01-dev/documentation/frontend-design/SKILL.md) | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic directio... |
| 54 | Documentação & Ensino | [`gsap-core`](skills/01-dev/documentation/gsap-core/SKILL.md) | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsi... |
| 55 | Documentação & Ensino | [`gsap-performance`](skills/01-dev/documentation/gsap-performance/SKILL.md) | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP ani... |
| 56 | Documentação & Ensino | [`gsap-plugins`](skills/01-dev/documentation/gsap-plugins/SKILL.md) | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText,... |
| 57 | Documentação & Ensino | [`gsap-timeline`](skills/01-dev/documentation/gsap-timeline/SKILL.md) | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreogr... |
| 58 | Documentação & Ensino | [`mermaid-diagram`](skills/01-dev/documentation/mermaid-diagram/SKILL.md) | Decides whether a Mermaid diagram earns its place beside prose, then drafts, validates, repairs and edits syntax-correct diagrams (f... |
| 59 | Documentação & Ensino | [`official-docs-research`](skills/01-dev/documentation/official-docs-research/SKILL.md) | Discover, fetch, verify, and cite current official documentation for any library, framework, CLI, SaaS API, or standard instead of g... |
| 60 | Documentação & Ensino | [`pdf`](skills/01-dev/documentation/pdf/SKILL.md) | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, com... |
| 61 | Documentação & Ensino | [`pptx`](skills/01-dev/documentation/pptx/SKILL.md) | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide deck... |
| 62 | Documentação & Ensino | [`teach`](skills/01-dev/documentation/teach/SKILL.md) | Explain a body of work plainly so a person actually understands it. Runs the `how` and `why` skills and weaves what they find into o... |
| 63 | Documentação & Ensino | [`technical-writing`](skills/01-dev/documentation/technical-writing/SKILL.md) | Layered technical-writing and library-docs standard: Diátaxis 4 forms, Google developer style, STE, Global English, explore/exploit... |
| 64 | Documentação & Ensino | [`theme-factory`](skills/01-dev/documentation/theme-factory/SKILL.md) | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 p... |
| 65 | Documentação & Ensino | [`ui-design-system`](skills/01-dev/documentation/ui-design-system/SKILL.md) | Build systematic UI design systems: generate primary/secondary/neutral/semantic design tokens from a brand hex color, calculate 8pt... |
| 66 | Documentação & Ensino | [`xlsx`](skills/01-dev/documentation/xlsx/SKILL.md) | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read,... |
| 67 | web-quality | [`accessibility`](skills/01-dev/web-quality/accessibility/SKILL.md) | Audit and improve web accessibility following WCAG 2.2 guidelines. Use when asked to "improve accessibility", "a11y audit", "WCAG co... |
| 68 | web-quality | [`best-practices`](skills/01-dev/web-quality/best-practices/SKILL.md) | Apply modern web development best practices to a web page: HTTPS and security headers (CSP, HSTS, SRI), browser compatibility, depre... |
| 69 | web-quality | [`core-web-vitals`](skills/01-dev/web-quality/core-web-vitals/SKILL.md) | Optimize Core Web Vitals (LCP, INP, CLS) for better page experience using field and lab evidence. Use when asked to "improve Core We... |
| 70 | web-quality | [`performance`](skills/01-dev/web-quality/performance/SKILL.md) | Optimize web performance for faster loading and better user experience. Use when asked to "speed up my site", "optimize performance"... |
| 71 | web-quality | [`seo`](skills/01-dev/web-quality/seo/SKILL.md) | Optimize for search engine visibility and ranking. Use when asked to "improve SEO", "optimize for search", "fix meta tags", "add str... |
| 72 | web-quality | [`web-quality-audit`](skills/01-dev/web-quality/web-quality-audit/SKILL.md) | Run an evidence-led web quality audit covering performance, accessibility, SEO, best practices, and agentic browsing. Use when asked... |
| 73 | Workflow & Modos de Pensamento | [`bro`](skills/01-dev/workflow-mattpocock/bro/SKILL.md) | Restate the last message in plain human language, with no jargon: context first, short literal sentences, the project's glossary ter... |
| 74 | Workflow & Modos de Pensamento | [`figure-it-out`](skills/01-dev/workflow-mattpocock/figure-it-out/SKILL.md) | Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews a... |
| 75 | Workflow & Modos de Pensamento | [`git-branch-and-pull-requests`](skills/01-dev/workflow-mattpocock/git-branch-and-pull-requests/SKILL.md) | Deliver clean Git commits, pull request metadata, stacked PRs, and finished branches safely: write Conventional Commits from staged... |
| 76 | Workflow & Modos de Pensamento | [`how`](skills/01-dev/workflow-mattpocock/how/SKILL.md) | Explain subsystem architecture, runtime flow, onboarding mental models, and placement/ownership/layering questions ("where should th... |
| 77 | Workflow & Modos de Pensamento | [`in-your-own-words`](skills/01-dev/workflow-mattpocock/in-your-own-words/SKILL.md) | Restate in your own words what you think the user's goals are and what problem they're trying to solve. Use when asked for /in-your-... |
| 78 | Workflow & Modos de Pensamento | [`poteto-mode`](skills/01-dev/workflow-mattpocock/poteto-mode/SKILL.md) | poteto's rigorous execution mode (`pstack` 22 playbooks including behavior-preserving refactoring + smell-to-treatment catalog, Matt... |
| 79 | Workflow & Modos de Pensamento | [`reframe`](skills/01-dev/workflow-mattpocock/reframe/SKILL.md) | Teach the expert words for what the operator is building, borrow words from neighboring fields that solved the same problem, then re... |
| 80 | Workflow & Modos de Pensamento | [`sharpen`](skills/01-dev/workflow-mattpocock/sharpen/SKILL.md) | Make a task deeper and resolve design-tree decisions through relentless frontier grilling (including human-in-the-loop workflow loop... |
| 81 | Workflow & Modos de Pensamento | [`show-me-your-work`](skills/01-dev/workflow-mattpocock/show-me-your-work/SKILL.md) | Keep a reviewable decision trail for long-running or unattended work: a TSV log with one row per decision (what, why, evidence, resu... |
| 82 | Workflow & Modos de Pensamento | [`why`](skills/01-dev/workflow-mattpocock/why/SKILL.md) | Investigate design rationale, regressions, postmortems, hard bugs or primary-source technical questions (commit/PR archaeology, prim... |
| 83 | Verificação, TDD & Segurança | [`benchmark-checklist`](skills/01-dev/engineering-security/benchmark-checklist/SKILL.md) | Vet a perf measurement (limiter, tuning, limits, errors, repeatability, relevance, and whether the work happened) before you report... |
| 84 | Verificação, TDD & Segurança | [`create-formal-verification-skill`](skills/01-dev/engineering-security/create-formal-verification-skill/SKILL.md) | Generate a project-local skill that formally verifies the code where a bug costs the most and tests reach the least, in any language... |
| 85 | Verificação, TDD & Segurança | [`create-verification-skill`](skills/01-dev/engineering-security/create-verification-skill/SKILL.md) | Generate a project-local verification skill that drives your app the way a user does — any language, framework, or platform. Use whe... |
| 86 | Verificação, TDD & Segurança | [`database-audit`](skills/01-dev/engineering-security/database-audit/SKILL.md) | Read-only audit and router for an app database across seven areas: exposure, backups/restore, usage cost, transactions/races, schema... |
| 87 | Verificação, TDD & Segurança | [`database-diagnostics`](skills/01-dev/engineering-security/database-diagnostics/SKILL.md) | Read-only health check of one database engine with ready SELECT scripts: PostgreSQL 16 to 18 (31 scripts: locks, bloat, wraparound,... |
| 88 | Verificação, TDD & Segurança | [`dotnet-csharp-patterns`](skills/01-dev/engineering-security/dotnet-csharp-patterns/SKILL.md) | Author and review .NET/C# and CommunityToolkit.Mvvm 8.x code cleanly: constructor DI with ArgumentNullException checks, primary cons... |
| 89 | Verificação, TDD & Segurança | [`github-actions-security-and-ci`](skills/01-dev/engineering-security/github-actions-security-and-ci/SKILL.md) | Author, audit, and harden GitHub Actions workflows (.github/workflows/*.yml): eliminate ${{ }} shell/script injection via env vars,... |
| 90 | Verificação, TDD & Segurança | [`interrogate`](skills/01-dev/engineering-security/interrogate/SKILL.md) | Adversarial code review of a diff or PR (including a two-axis standards and spec review), a one-shot whole-repo quality audit, plus... |
| 91 | Verificação, TDD & Segurança | [`maintain-formal-verification-skill`](skills/01-dev/engineering-security/maintain-formal-verification-skill/SKILL.md) | Bring a project's formal verification back in line with the code after the code changes: find the commits that touched verified code... |
| 92 | Verificação, TDD & Segurança | [`maintain-verification-skill`](skills/01-dev/engineering-security/maintain-verification-skill/SKILL.md) | Periodic pass that keeps a project's verification skill and feature map honest: parallel source readers per feature, one live sessio... |
| 93 | Verificação, TDD & Segurança | [`no-comments`](skills/01-dev/engineering-security/no-comments/SKILL.md) | Strip workaround/excuse comments with Comment Sicko, ban inline justification comments (SpaceXSI), encode claimed constraints as lin... |
| 94 | Verificação, TDD & Segurança | [`no-prose`](skills/01-dev/engineering-security/no-prose/SKILL.md) | Audit unstructured agent-facing prose, replace enforceable rules with code, types, lints, and tests, and prune remaining text by bli... |
| 95 | Verificação, TDD & Segurança | [`react-nextjs-performance`](skills/01-dev/engineering-security/react-nextjs-performance/SKILL.md) | Optimize React and Next.js applications in priority order: eliminate async request waterfalls, trim client bundle size (direct impor... |
| 96 | Verificação, TDD & Segurança | [`rust-best-practices`](skills/01-dev/engineering-security/rust-best-practices/SKILL.md) | Idiomatic Safe Rust engineering: ownership vs borrowing (&T, &str, &[T], Cow), avoiding redundant .clone() and intermediate .collect... |
| 97 | Verificação, TDD & Segurança | [`spring-boot-java`](skills/01-dev/engineering-security/spring-boot-java/SKILL.md) | Write and review Spring Boot 3/4 Java code safely: inspect pom.xml/build.gradle first (Boot 3 spring-boot-starter-web + Jackson 2 co... |
| 98 | Verificação, TDD & Segurança | [`statechart`](skills/01-dev/engineering-security/statechart/SKILL.md) | Check a TLA+ model with TLC or a Lean 4 proof and draw it as Mermaid. Report shortest bug paths for TLA+, and plain-English lemma gr... |
| 99 | Verificação, TDD & Segurança | [`tdd`](skills/01-dev/engineering-security/tdd/SKILL.md) | Test-driven bug fixing and vertical-slice integration tests: write one failing behavioral test first against a real non-production d... |
| 100 | Verificação, TDD & Segurança | [`typescript-best-practices`](skills/01-dev/engineering-security/typescript-best-practices/SKILL.md) | TypeScript best practices, plus deep-module package boundaries enforced with dependency-cruiser (entry-point imports only, tests thr... |
| 101 | Ecossistemas & Workspace | [`component-authoring`](skills/01-dev/workspace-ecosystems/component-authoring/SKILL.md) | Add or refactor code, schemas, templates, or harness assets across the 4 Component Repos without creating role overlap. Not for oper... |
| 102 | Ecossistemas & Workspace | [`ecosystem-ops`](skills/01-dev/workspace-ecosystems/ecosystem-ops/SKILL.md) | Operate narrative-vault-ecosystem pipelines (validate-map, sync-repos, verify-all, provision-vault) and assembly tests. Not for edit... |
| 103 | Ecossistemas & Workspace | [`package-authoring`](skills/01-dev/workspace-ecosystems/package-authoring/SKILL.md) | Authoring and refactoring modules inside `packages/cap-*` while preserving the L0-L3 DAG, inward dependency policy, explicit config... |
| 104 | Ecossistemas & Workspace | [`verify-cap`](skills/01-dev/workspace-ecosystems/verify-cap/SKILL.md) | Project-local verification skill and feature map for capability-ecosystem (Novo): runs doctor checks, drives real CLI/ingest/DAG gat... |
| 105 | Ecossistemas & Workspace | [`verify-nv`](skills/01-dev/workspace-ecosystems/verify-nv/SKILL.md) | Project-local verification skill and feature map for narrative-vault-ecosystem: runs doctor checks, drives `eco run verify-all` and... |
| 106 | Ecossistemas & Workspace | [`workspace-ops`](skills/01-dev/workspace-ecosystems/workspace-ops/SKILL.md) | Running workspace-wide verification (`scripts/verify.py`), `ruff`, `ty check`, `pytest`, preparing diff-grounded PR/commit summaries... |
| 107 | Engenharia Reversa | [`clean-room-reimplementation`](skills/01-dev/reverse-engineering/clean-room-reimplementation/SKILL.md) | Rebuild software's observable behaviour from observation: triage the original's licence (clean room only when needed; not legal advi... |
| 108 | Engenharia Reversa | [`craft-anything`](skills/01-dev/reverse-engineering/craft-anything/SKILL.md) | Investigate how shipped software works (programs, apps, packages, firmware, web bundles) with evidence-backed answers through the Cr... |
| 109 | Engenharia Reversa | [`craft-anything-rebuild-workflow`](skills/01-dev/reverse-engineering/craft-anything-rebuild-workflow/SKILL.md) | Conduct Craft Anything's rebuild loop (Study, Build, Check, Refine until Ready) for website, game and app targets in Clean room or D... |
| 110 | Engenharia Reversa | [`craft-anything-setup-and-operation`](skills/01-dev/reverse-engineering/craft-anything-setup-and-operation/SKILL.md) | Install, build, connect, verify, operate and remove Craft Anything (early-alpha Rust reverse-engineering app, its craft-anything-cli... |
| 111 | Engenharia Reversa | [`rea-setup-and-environment`](skills/01-dev/reverse-engineering/rea-setup-and-environment/SKILL.md) | Install, register, boot, verify, diagnose, update and uninstall REA (the rea-agents MCP server and `rea` CLI) on Windows, macOS and... |
| 112 | Engenharia Reversa | [`reverse-engineer-anything`](skills/01-dev/reverse-engineering/reverse-engineer-anything/SKILL.md) | Reverse engineer native, managed, Electron/JavaScript, packaged, firmware, and browser targets with REA, and build agent environment... |
| 113 | Mídia & Vídeo | [`ffmpeg`](skills/02-media-and-video/ffmpeg/SKILL.md) | Process, transcode, resize, trim, sync, extract audio from, or concatenate video and audio files reliably with FFmpeg: apply web/Rem... |
| 114 | Mídia & Vídeo | [`motion-graphics`](skills/02-media-and-video/motion-graphics/SKILL.md) | Plan and build short, design-led, non-narrated motion graphics where motion carries the message (kinetic typography, hero stat count... |
| 115 | Mídia & Vídeo | [`raster-image-workflows`](skills/02-media-and-video/raster-image-workflows/SKILL.md) | Decide when to generate or edit raster bitmap images vs code/SVG assets, craft specific photographic or illustrative prompts, enforc... |
| 116 | Mídia & Vídeo | [`svg-character-animation`](skills/02-media-and-video/svg-character-animation/SKILL.md) | Animate layered SVG character rigs cleanly in browsers, GSAP timelines, CSS transforms, or frame-driven video engines (Remotion): pr... |
| 117 | Desenvolvimento de Jogos | [`phaser-animations`](skills/03-game-dev/phaser-animations/SKILL.md) | Implement and debug frame animations in Phaser 4: register global animations safely in this.anims (guarding duplicates across Scene... |
| 118 | CAD & Modelagem 3D | [`freecad-python-scripting`](skills/04-cad-and-3d/freecad-python-scripting/SKILL.md) | Write parametric FreeCAD Python scripts, macros, FeaturePython objects, and headless geometry pipelines cleanly: separate headless A... |
| 119 | Produto & Operações | [`brain-dump-capture`](skills/05-product-and-ops/brain-dump-capture/SKILL.md) | Transform a messy, unstructured brain dump of mixed ideas, tasks, plans, and fragments into a structured actionable view with zero i... |
| 120 | Produto & Operações | [`meeting-minutes`](skills/05-product-and-ops/meeting-minutes/SKILL.md) | Transform meeting transcripts, recordings, or rough notes from short internal meetings (<= 60 min) into concise, actionable minutes:... |
| 121 | Produto & Operações | [`product-launch-and-store-notes`](skills/05-product-and-ops/product-launch-and-store-notes/SKILL.md) | Plan product launches, verify computed business-plan viability, and write user-facing App Store (<= 4,000 chars) and Google Play (<=... |
| 122 | Second Brain & Vaults | [`deepread`](skills/06-second-brain/deepread/SKILL.md) | Use when the user asks to deeply read a book, article, PDF, or document set; extract claims and evidence; build a knowledge map; or... |
| 123 | Second Brain & Vaults | [`document-architect`](skills/06-second-brain/document-architect/SKILL.md) | Architect, structure, edit, and verify high-craft documents across Markdown, Word (.docx), PDF, and compiled manuscripts from Second... |
| 124 | Second Brain & Vaults | [`json-canvas`](skills/06-second-brain/json-canvas/SKILL.md) | Creates, edits, and validates JSON Canvas 1.0 files (.canvas, used by Obsidian): text, file, link, and group nodes, directed edges,... |
| 125 | Second Brain & Vaults | [`obsidian-bases`](skills/06-second-brain/obsidian-bases/SKILL.md) | Creates, edits, and fixes Obsidian Bases (.base files and inline base code blocks): filters, computed formulas, prefixed properties... |
| 126 | Second Brain & Vaults | [`obsidian-markdown`](skills/06-second-brain/obsidian-markdown/SKILL.md) | Authors, refactors, and fixes Obsidian Flavored Markdown notes: wikilinks, block references, embeds, callouts, YAML properties (fron... |
| 127 | Second Brain & Vaults | [`second-brain-harness`](skills/06-second-brain/second-brain-harness/SKILL.md) | Operates the local Second Brain vault via its sb CLI and fail-closed MCP servers: checks status, searches notes, assembles cited con... |
| 128 | Second Brain & Vaults | [`source-ingest`](skills/06-second-brain/source-ingest/SKILL.md) | Convert local documents (PDF, DOCX, XLSX/XLS, PPTX, HTML, manuscript ZIP) and repository archives into inbox Markdown via native `ca... |
| 129 | Second Brain & Vaults | [`verify-sb`](skills/06-second-brain/verify-sb/SKILL.md) | Project-local verification skill and feature map for Second_Brain-Template-Framework: runs doctor checks, drives `sb status`, `sb --... |
| 130 | Second Brain & Vaults | [`weak-signal-synthesizer`](skills/06-second-brain/weak-signal-synthesizer/SKILL.md) | Identify emerging cross-domain trends and 3–6 month projections by connecting disparate signals across `00_Inbox/`, `03_Sources/`, a... |
| 131 | Second Brain & Vaults | [`web-research-agent`](skills/06-second-brain/web-research-agent/SKILL.md) | Research the public web and answer with a cited report that states how much of each source was retrieved: distinct queries, open eve... |
| 132 | Narrativa & Ficção | [`anime-image-prompt-synthesis`](skills/07-narrative-vault/anime-image-prompt-synthesis/SKILL.md) | Writes ONE set of three separate prompts for original anime characters and key visuals, never variants: a Master prompt (what the im... |
| 133 | Narrativa & Ficção | [`authors-council`](skills/07-narrative-vault/authors-council/SKILL.md) | Convene a seven-author editorial roundtable (J.K. Rowling, Negi Haruba, Rikito Nakamura, Ichiei Ishibumi, Ken Akamatsu, Kentaro Yabu... |
| 134 | Narrativa & Ficção | [`canon-query`](skills/07-narrative-vault/canon-query/SKILL.md) | Query story canon, characters, and worldbuilding without fanon bleed using nv search, nv context, and nv ask. Not for editing chapte... |
| 135 | Narrativa & Ficção | [`chapter-workflow`](skills/07-narrative-vault/chapter-workflow/SKILL.md) | Validate chapters, CCF v1.1 character/world schemas, wikilink moves, and lore consistency via nv CLI. Not for canon research queries... |
| 136 | Narrativa & Ficção | [`character-psychology-profiler`](skills/07-narrative-vault/character-psychology-profiler/SKILL.md) | Builds and documents the psychology of fictional characters (canon characters, characters only mentioned in canon, and original char... |
| 137 | Narrativa & Ficção | [`conflict-arbitration`](skills/07-narrative-vault/conflict-arbitration/SKILL.md) | Formal protocol for arbitrating canon collisions, source contradictions, and Point of Divergence (POD) branchings. Not for routine c... |
| 138 | Narrativa & Ficção | [`dossier-compile`](skills/07-narrative-vault/dossier-compile/SKILL.md) | Compile frozen canon sources into subject-specific canonical baselines in 15_Canon/. Not for character psychology profiling (use cha... |
| 139 | Narrativa & Ficção | [`fact-placement`](skills/07-narrative-vault/fact-placement/SKILL.md) | Decide where a story fact lives and whether it earns a note: pick the one zone that owns it, carry its provenance, give a rule its s... |
| 140 | Narrativa & Ficção | [`foreshadowing-audit`](skills/07-narrative-vault/foreshadowing-audit/SKILL.md) | Track clues, setups, red herrings, and payoffs across serialized chapters and arcs to prevent orphaned Chekhov promises. Not for lin... |
| 141 | Narrativa & Ficção | [`lore-brain-dump`](skills/07-narrative-vault/lore-brain-dump/SKILL.md) | Triage unstructured author brain dumps of plot hooks, character arcs, worldbuilding fragments, and timeline ideas into zero-loss nar... |
| 142 | Narrativa & Ficção | [`narrative-architecture-audit`](skills/07-narrative-vault/narrative-architecture-audit/SKILL.md) | Review-only structural audit of a manuscript chapter or arc across promises, causal chain, character change, information flow, and s... |
| 143 | Narrativa & Ficção | [`prose-revision`](skills/07-narrative-vault/prose-revision/SKILL.md) | Revise existing chapter or scene prose at line level without moving a fact: gate it, build a do-not-touch list, diagnose rhythm, AI-... |
| 144 | Narrativa & Ficção | [`reader-sim`](skills/07-narrative-vault/reader-sim/SKILL.md) | Simulate a first-time reader of a draft chapter paragraph by paragraph, reporting attention, curiosity, confusion, and trust. Not fo... |
| 145 | Narrativa & Ficção | [`revision-pass`](skills/07-narrative-vault/revision-pass/SKILL.md) | Plan and execute a structured 3-scale revision (structure, scene, line) with defect list first and author approval second. Not for i... |
| 146 | Narrativa & Ficção | [`scene-drafting`](skills/07-narrative-vault/scene-drafting/SKILL.md) | Draft a new chapter or scene from the vault's canon: scope the word band, read the bible and timeline, search canon without fanon bl... |
| 147 | Narrativa & Ficção | [`story-arc`](skills/07-narrative-vault/story-arc/SKILL.md) | Structure and track narrative arcs and plot threads in 40_Timeline/Arcs/ using but-therefore causality and dramatic spine. Not for i... |
| 148 | Narrativa & Ficção | [`story-coauthor`](skills/07-narrative-vault/story-coauthor/SKILL.md) | Co-author long-form fiction across seven narrative layers (structure, theme, character arc, worldbuilding, story bible, scene brief,... |
| 149 | Narrativa & Ficção | [`story-critique`](skills/07-narrative-vault/story-critique/SKILL.md) | Critique a chapter, scene or outline through eight single-purpose lenses, with deterministic gates first and an exact quote behind e... |
| 150 | Narrativa & Ficção | [`tone-and-voice-audit`](skills/07-narrative-vault/tone-and-voice-audit/SKILL.md) | Audit manuscript chapters against character voice guides, negative thematic boundaries, sensory texture, and formality registers. No... |

## Validação e Testes

Execute antes de abrir *pull requests* ou após sincronizar atualizações:

```bash
# 1. Validar frontmatter YAML, links relativos e referências cruzadas das skills e o MANIFEST.sha256 (após editar qualquer arquivo em skills/: python check_skills.py --write-manifest)
python check_skills.py skills

# 2. Redundância: parágrafos repetidos entre skills (cópia quase literal falha; o resto vai para revisão)
python check_skills.py --redundancy

# 3. Executar a suíte de testes do servidor MCP e do instalador (handshake, tools, resources, prompts, SHA-256, stdio)
node --test test/*.test.mjs
```

> Em Windows PowerShell com política restrita para scripts `.ps1`, use `node --test test/*.test.mjs`, `npm.cmd test` ou `npx.cmd -y github:Kitsune-27295/Dev.-DBs-Skills`.

---

## Estrutura do Repositório

```text
Dev.-DBs-Skills/
├── AGENTS.md               # Regras de manutenção, lint e fluxo para agentes
├── README.md               # Documentação principal, catálogo e guia MCP/CLI
├── NOTICE.md               # Créditos, licenças upstream e notas sobre fontes
├── MANIFEST.sha256         # Checksums SHA-256 de todos os arquivos em skills/
├── FOUNDATION.sha256       # Hashes dos corpos foundation pstack (60 skills)
├── package.json            # Metadados npm/MCP, bins por escopo e scripts
├── bin/
│   ├── mcp-runner.mjs               # Núcleo CLI compartilhado dos servidores MCP
│   ├── mcp-server.mjs               # Entrada completa (--scope <NN-scope|all>)
│   ├── mcp-01-dev.mjs               # Sub-MCP escopo 01-dev
│   ├── mcp-02-media-and-video.mjs   # Sub-MCP escopo 02-media-and-video
│   ├── mcp-03-game-dev.mjs          # Sub-MCP escopo 03-game-dev
│   ├── mcp-04-cad-and-3d.mjs        # Sub-MCP escopo 04-cad-and-3d
│   ├── mcp-05-product-and-ops.mjs   # Sub-MCP escopo 05-product-and-ops
│   ├── mcp-06-second-brain.mjs      # Sub-MCP escopo 06-second-brain
│   └── mcp-07-narrative-vault.mjs   # Sub-MCP escopo 07-narrative-vault
├── src/mcp-core.mjs                 # Implementação MCP parametrizada por escopo
├── install_skills.py                # Instalador CLI Python (--scope, --agent)
├── check_skills.py                  # Validador estático, redundância e manifesto
├── sync_mcp.py                      # Sync fast-forward do clone MCP instalado
├── scripts/                         # Sync e checagem de drift dos espelhos MIT
├── upstream/                        # Espelhos MIT (pstack, ponytail, mattpocock-skills)
├── test/                            # Suíte de testes MCP e parity de alvos
└── skills/                          # Escopos numerados (01-dev + NN-*)
    ├── 01-dev/ (98 skills em 8 subcategorias)
    ├── 02-media-and-video/ (4 skills)
    ├── 03-game-dev/ (1 skill)
    ├── 04-cad-and-3d/ (1 skill)
    ├── 05-product-and-ops/ (3 skills)
    ├── 06-second-brain/ (10 skills)
    └── 07-narrative-vault/ (19 skills)
```

---

## Ajuda, Manutenção e Contribuição

- **Ajuda e problemas:** consulte [NOTICE.md](NOTICE.md) e o arquivo `references/sources.md` dentro de cada skill para fontes primárias, ou abra um registro em [GitHub Issues](https://github.com/Kitsune-27295/Dev.-DBs-Skills/issues).
- **Manutenção e licença:** mantido por [@Kitsune-27295](https://github.com/Kitsune-27295), distribuído sob licença MIT ([package.json](package.json)) e com atribuições detalhadas em [NOTICE.md](NOTICE.md).
- **Como contribuir:** skills de desenvolvimento ficam em `skills/01-dev/<categoria>/<nome>/` e demais domínios em `skills/NN-<escopo>/<nome>/` (nome único em todo o pacote; categoria/escopo novo exige entrada e plugin `dev-dbs-<escopo>` em [.claude-plugin/marketplace.json](.claude-plugin/marketplace.json)); ao adicionar ou alterar qualquer arquivo em `skills/`, rode `python check_skills.py --write-manifest` e `--write-readme` para atualizar [MANIFEST.sha256](MANIFEST.sha256) e o catálogo acima, validando tudo com `python check_skills.py skills` e `node --test test/*.test.mjs`.
