# Dev.-DBs-Skills

Catálogo unificado de **Agent Skills** portáteis ([`agentskills.io`](https://agentskills.io)) para **Claude Code**, **Antigravity IDE**, **Codex CLI**, **Cursor**, **VS Code** e **Windsurf**, utilizáveis e instaláveis via **servidor MCP (*stdio*)** ou **CLI Python / `npx skills`**.

---

## O que este projeto faz

Catálogo modular de **101 Agent Skills** organizadas em **escopos numerados** (`skills/01-dev/` + escopos especializados `skills/02-`..`05-`), permitindo carregar via MCP ou instalar **apenas o sub-MCP do escopo necessário** ao projeto:

- **`01-dev/` (92 skills — Engenharia de Software):** preserva integralmente todas as 83 skills originais (60 de `cursor/plugins/pstack` + `agent-rules-authoring`, `ai-evals`, `deliverable-formats`, `docker-and-podman`, `gsap-plugins`, `knowledge-map`, `mcp-server-architect`, `react-nextjs-performance`, `skill-creation-workflow`, `ui-design-system`) mais 9 skills novas (`backend-and-api-engineering`, `codebase-migration-protocol`, `official-docs-research`, `diagramming-systems`, `git-branch-and-pull-requests`, `rust-best-practices`, `dotnet-csharp-patterns`, `spring-boot-java`, `github-actions-security-and-ci`) em 7 subcategorias:
  - **Pilares (3):** `automate-me`, `poteto-help`, `setup-pstack`.
  - **Arquitetura & Migração (6):** `architect`, `backend-and-api-engineering`, `blast-radius`, `codebase-migration-protocol`, `correct`, `knowledge-map`.
  - **Princípios de Engenharia (24):** `principle-*`.
  - **Cloud-Native, Agentes & Harness (14):** `agent-rules-authoring`, `ai-evals`, `arena`, `deliverable-formats`, `docker-and-podman`, `ketchup`, `ketchup-video`, `make-bot-ui`, `mcp-server-architect`, `recall`, `reflect`, `skill-creation-workflow`, `swarm`, `unslop`.
  - **Documentação, Pesquisa Oficial & Visual (17):** `canvas-design`, `diagramming-systems`, `docx`, `frontend-design`, `gsap-core`, `gsap-performance`, `gsap-plugins`, `gsap-timeline`, `mermaid-diagram`, `official-docs-research`, `pdf`, `pptx`, `teach`, `technical-writing`, `theme-factory`, `ui-design-system`, `xlsx`.
  - **Workflow, Git & Modos de Pensamento (10):** `bro`, `figure-it-out`, `git-branch-and-pull-requests`, `how`, `in-your-own-words`, `poteto-mode`, `reframe`, `sharpen`, `show-me-your-work`, `why`.
  - **Verificação, Bancos, Stacks & Segurança (18):** `benchmark-checklist`, `create-formal-verification-skill`, `create-verification-skill`, `database-audit`, `database-diagnostics`, `dotnet-csharp-patterns`, `github-actions-security-and-ci`, `interrogate`, `maintain-formal-verification-skill`, `maintain-verification-skill`, `no-comments`, `no-prose`, `react-nextjs-performance`, `rust-best-practices`, `spring-boot-java`, `statechart`, `tdd`, `typescript-best-practices`.
- **`02-media-and-video/` (4 skills):** `ffmpeg`, `motion-graphics`, `raster-image-workflows`, `svg-character-animation`.
- **`03-game-dev/` (1 skill):** `phaser-animations`.
- **`04-cad-and-3d/` (1 skill):** `freecad-python-scripting`.
- **`05-product-and-ops/` (3 skills):** `brain-dump-capture`, `meeting-minutes`, `product-launch-and-store-notes`.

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

# Ativar apenas um sub-MCP dedicado (01-dev, 02-media-and-video, 03-game-dev, 04-cad-and-3d, 05-product-and-ops):
node bin/mcp-01-dev.mjs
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

Implementado em [src/mcp-core.mjs](src/mcp-core.mjs) e exposto em [bin/mcp-server.mjs](bin/mcp-server.mjs) (compatível com MCP `2024-11-05`, `2025-03-26` e `2025-06-18`):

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
| 34 | Cloud-Native, Agentes & Harness | [`agent-rules-authoring`](skills/01-dev/cloud-native-ai/agent-rules-authoring/SKILL.md) | Creates, audits and keeps lean the instruction files agents read: `CLAUDE.md`, `AGENTS.md` (agents.md format), `GEMINI.md` and `.age... |
| 35 | Cloud-Native, Agentes & Harness | [`ai-evals`](skills/01-dev/cloud-native-ai/ai-evals/SKILL.md) | Builds the evaluation loop for an LLM app, RAG pipeline or agent: collect realistic questions and full traces, run error analysis (o... |
| 36 | Cloud-Native, Agentes & Harness | [`arena`](skills/01-dev/cloud-native-ai/arena/SKILL.md) | Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use when asked for /aren... |
| 37 | Cloud-Native, Agentes & Harness | [`deliverable-formats`](skills/01-dev/cloud-native-ai/deliverable-formats/SKILL.md) | Routes a finished deliverable (editable doc, slide deck, design/prototype, animation/video, dashboard, spreadsheet, whiteboard) to t... |
| 38 | Cloud-Native, Agentes & Harness | [`docker-and-podman`](skills/01-dev/cloud-native-ai/docker-and-podman/SKILL.md) | Design, optimize, harden, and troubleshoot OCI containers across Docker, Docker Compose, and daemonless rootless Podman: multi-stage... |
| 39 | Cloud-Native, Agentes & Harness | [`ketchup`](skills/01-dev/cloud-native-ai/ketchup/SKILL.md) | Catch the user up on what changed in this chat since their last message, in plain words and small visuals. List every item waiting o... |
| 40 | Cloud-Native, Agentes & Harness | [`ketchup-video`](skills/01-dev/cloud-native-ai/ketchup-video/SKILL.md) | Catch the user up like /ketchup, with a short subtitled video of slides for what happened and the waiting calls as text under it. Us... |
| 41 | Cloud-Native, Agentes & Harness | [`make-bot-ui`](skills/01-dev/cloud-native-ai/make-bot-ui/SKILL.md) | Build a custom server-backed UI (page, dashboard, buttons) that wakes a webhook bot while keeping the sender key on the server and o... |
| 42 | Cloud-Native, Agentes & Harness | [`mcp-server-architect`](skills/01-dev/cloud-native-ai/mcp-server-architect/SKILL.md) | Design, document, implement, containerize, and manage the full CRUD lifecycle of Model Context Protocol (MCP) servers across local s... |
| 43 | Cloud-Native, Agentes & Harness | [`recall`](skills/01-dev/cloud-native-ai/recall/SKILL.md) | Reconstruct working context from chat history, live state, dated chief-of-staff wiki logs, and shared records; or compact in-flight... |
| 44 | Cloud-Native, Agentes & Harness | [`reflect`](skills/01-dev/cloud-native-ai/reflect/SKILL.md) | Mine the active transcript for durable learnings and route each to a concrete edit on an existing skill, audit and prune project aut... |
| 45 | Cloud-Native, Agentes & Harness | [`skill-creation-workflow`](skills/01-dev/cloud-native-ai/skill-creation-workflow/SKILL.md) | Owns the lifecycle of an Agent Skill (SKILL.md) and agentskills.io spec facts: capture intent and a baseline, run admission, design... |
| 46 | Cloud-Native, Agentes & Harness | [`swarm`](skills/01-dev/cloud-native-ai/swarm/SKILL.md) | Fan out N parallel workers, drain them, and return one report. Use when asked for /swarm, 'swarm this', or parallel coverage, races,... |
| 47 | Cloud-Native, Agentes & Harness | [`unslop`](skills/01-dev/cloud-native-ai/unslop/SKILL.md) | Cut AI tells from any writing while preserving meaning and intended tone. Not for stripping code comments (`no-comments`) or structu... |
| 48 | Documentação & Ensino | [`canvas-design`](skills/01-dev/documentation/canvas-design/SKILL.md) | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to crea... |
| 49 | Documentação & Ensino | [`diagramming-systems`](skills/01-dev/documentation/diagramming-systems/SKILL.md) | Author, lay out, and validate standalone editable system diagrams (.drawio mxGraph XML and explorable single-file HTML architecture/... |
| 50 | Documentação & Ensino | [`docx`](skills/01-dev/documentation/docx/SKILL.md) | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templates (.dotx fi... |
| 51 | Documentação & Ensino | [`frontend-design`](skills/01-dev/documentation/frontend-design/SKILL.md) | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic directio... |
| 52 | Documentação & Ensino | [`gsap-core`](skills/01-dev/documentation/gsap-core/SKILL.md) | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsi... |
| 53 | Documentação & Ensino | [`gsap-performance`](skills/01-dev/documentation/gsap-performance/SKILL.md) | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP ani... |
| 54 | Documentação & Ensino | [`gsap-plugins`](skills/01-dev/documentation/gsap-plugins/SKILL.md) | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText,... |
| 55 | Documentação & Ensino | [`gsap-timeline`](skills/01-dev/documentation/gsap-timeline/SKILL.md) | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreogr... |
| 56 | Documentação & Ensino | [`mermaid-diagram`](skills/01-dev/documentation/mermaid-diagram/SKILL.md) | Decides whether a Mermaid diagram earns its place beside prose, then drafts, validates, repairs and edits syntax-correct diagrams (f... |
| 57 | Documentação & Ensino | [`official-docs-research`](skills/01-dev/documentation/official-docs-research/SKILL.md) | Discover, fetch, verify, and cite current official documentation for any library, framework, CLI, SaaS API, or standard instead of g... |
| 58 | Documentação & Ensino | [`pdf`](skills/01-dev/documentation/pdf/SKILL.md) | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, com... |
| 59 | Documentação & Ensino | [`pptx`](skills/01-dev/documentation/pptx/SKILL.md) | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide deck... |
| 60 | Documentação & Ensino | [`teach`](skills/01-dev/documentation/teach/SKILL.md) | Explain a body of work plainly so a person actually understands it. Runs the `how` and `why` skills and weaves what they find into o... |
| 61 | Documentação & Ensino | [`technical-writing`](skills/01-dev/documentation/technical-writing/SKILL.md) | Layered technical-writing and library-docs standard: Diátaxis 4 forms, Google developer style, STE, Global English, explore/exploit... |
| 62 | Documentação & Ensino | [`theme-factory`](skills/01-dev/documentation/theme-factory/SKILL.md) | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 p... |
| 63 | Documentação & Ensino | [`ui-design-system`](skills/01-dev/documentation/ui-design-system/SKILL.md) | Build systematic UI design systems: generate primary/secondary/neutral/semantic design tokens from a brand hex color, calculate 8pt... |
| 64 | Documentação & Ensino | [`xlsx`](skills/01-dev/documentation/xlsx/SKILL.md) | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read,... |
| 65 | Workflow & Modos de Pensamento | [`bro`](skills/01-dev/workflow-mattpocock/bro/SKILL.md) | Restate the last message in plain human language, with no jargon: context first, short literal sentences, the project's glossary ter... |
| 66 | Workflow & Modos de Pensamento | [`figure-it-out`](skills/01-dev/workflow-mattpocock/figure-it-out/SKILL.md) | Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews a... |
| 67 | Workflow & Modos de Pensamento | [`git-branch-and-pull-requests`](skills/01-dev/workflow-mattpocock/git-branch-and-pull-requests/SKILL.md) | Deliver clean Git commits, pull request metadata, stacked PRs, and finished branches safely: write Conventional Commits from staged... |
| 68 | Workflow & Modos de Pensamento | [`how`](skills/01-dev/workflow-mattpocock/how/SKILL.md) | Explain subsystem architecture, runtime flow, onboarding mental models, and placement/ownership/layering questions ("where should th... |
| 69 | Workflow & Modos de Pensamento | [`in-your-own-words`](skills/01-dev/workflow-mattpocock/in-your-own-words/SKILL.md) | Restate in your own words what you think the user's goals are and what problem they're trying to solve. Use when asked for /in-your-... |
| 70 | Workflow & Modos de Pensamento | [`poteto-mode`](skills/01-dev/workflow-mattpocock/poteto-mode/SKILL.md) | poteto's rigorous execution mode (`pstack` 22 playbooks including behavior-preserving refactoring + smell-to-treatment catalog, Matt... |
| 71 | Workflow & Modos de Pensamento | [`reframe`](skills/01-dev/workflow-mattpocock/reframe/SKILL.md) | Teach the expert words for what the operator is building, borrow words from neighboring fields that solved the same problem, then re... |
| 72 | Workflow & Modos de Pensamento | [`sharpen`](skills/01-dev/workflow-mattpocock/sharpen/SKILL.md) | Make a task deeper and resolve design-tree decisions through relentless frontier grilling (including human-in-the-loop workflow loop... |
| 73 | Workflow & Modos de Pensamento | [`show-me-your-work`](skills/01-dev/workflow-mattpocock/show-me-your-work/SKILL.md) | Keep a reviewable decision trail for long-running or unattended work: a TSV log with one row per decision (what, why, evidence, resu... |
| 74 | Workflow & Modos de Pensamento | [`why`](skills/01-dev/workflow-mattpocock/why/SKILL.md) | Investigate design rationale, regressions, postmortems, hard bugs or primary-source technical questions (commit/PR archaeology, prim... |
| 75 | Verificação, TDD & Segurança | [`benchmark-checklist`](skills/01-dev/engineering-security/benchmark-checklist/SKILL.md) | Vet a perf measurement (limiter, tuning, limits, errors, repeatability, relevance, and whether the work happened) before you report... |
| 76 | Verificação, TDD & Segurança | [`create-formal-verification-skill`](skills/01-dev/engineering-security/create-formal-verification-skill/SKILL.md) | Generate a project-local skill that formally verifies the code where a bug costs the most and tests reach the least, in any language... |
| 77 | Verificação, TDD & Segurança | [`create-verification-skill`](skills/01-dev/engineering-security/create-verification-skill/SKILL.md) | Generate a project-local verification skill that drives your app the way a user does — any language, framework, or platform. Use whe... |
| 78 | Verificação, TDD & Segurança | [`database-audit`](skills/01-dev/engineering-security/database-audit/SKILL.md) | Read-only audit and router for an app database across seven areas: exposure, backups/restore, usage cost, transactions/races, schema... |
| 79 | Verificação, TDD & Segurança | [`database-diagnostics`](skills/01-dev/engineering-security/database-diagnostics/SKILL.md) | Read-only health check of one database engine with ready SELECT scripts: PostgreSQL 16 to 18 (31 scripts: locks, bloat, wraparound,... |
| 80 | Verificação, TDD & Segurança | [`dotnet-csharp-patterns`](skills/01-dev/engineering-security/dotnet-csharp-patterns/SKILL.md) | Author and review .NET/C# and CommunityToolkit.Mvvm 8.x code cleanly: constructor DI with ArgumentNullException checks, primary cons... |
| 81 | Verificação, TDD & Segurança | [`github-actions-security-and-ci`](skills/01-dev/engineering-security/github-actions-security-and-ci/SKILL.md) | Author, audit, and harden GitHub Actions workflows (.github/workflows/*.yml): eliminate ${{ }} shell/script injection via env vars,... |
| 82 | Verificação, TDD & Segurança | [`interrogate`](skills/01-dev/engineering-security/interrogate/SKILL.md) | Adversarial code review of a diff or PR (including a two-axis standards and spec review), a one-shot whole-repo quality audit, plus... |
| 83 | Verificação, TDD & Segurança | [`maintain-formal-verification-skill`](skills/01-dev/engineering-security/maintain-formal-verification-skill/SKILL.md) | Bring a project's formal verification back in line with the code after the code changes: find the commits that touched verified code... |
| 84 | Verificação, TDD & Segurança | [`maintain-verification-skill`](skills/01-dev/engineering-security/maintain-verification-skill/SKILL.md) | Periodic pass that keeps a project's verification skill and feature map honest: parallel source readers per feature, one live sessio... |
| 85 | Verificação, TDD & Segurança | [`no-comments`](skills/01-dev/engineering-security/no-comments/SKILL.md) | Strip workaround/excuse comments with Comment Sicko, ban inline justification comments (SpaceXSI), encode claimed constraints as lin... |
| 86 | Verificação, TDD & Segurança | [`no-prose`](skills/01-dev/engineering-security/no-prose/SKILL.md) | Audit unstructured agent-facing prose, replace enforceable rules with code, types, lints, and tests, and prune remaining text by bli... |
| 87 | Verificação, TDD & Segurança | [`react-nextjs-performance`](skills/01-dev/engineering-security/react-nextjs-performance/SKILL.md) | Optimize React and Next.js applications in priority order: eliminate async request waterfalls, trim client bundle size (direct impor... |
| 88 | Verificação, TDD & Segurança | [`rust-best-practices`](skills/01-dev/engineering-security/rust-best-practices/SKILL.md) | Idiomatic Safe Rust engineering: ownership vs borrowing (&T, &str, &[T], Cow), avoiding redundant .clone() and intermediate .collect... |
| 89 | Verificação, TDD & Segurança | [`spring-boot-java`](skills/01-dev/engineering-security/spring-boot-java/SKILL.md) | Write and review Spring Boot 3/4 Java code safely: inspect pom.xml/build.gradle first (Boot 3 spring-boot-starter-web + Jackson 2 co... |
| 90 | Verificação, TDD & Segurança | [`statechart`](skills/01-dev/engineering-security/statechart/SKILL.md) | Check a TLA+ model with TLC or a Lean 4 proof and draw it as Mermaid. Report shortest bug paths for TLA+, and plain-English lemma gr... |
| 91 | Verificação, TDD & Segurança | [`tdd`](skills/01-dev/engineering-security/tdd/SKILL.md) | Test-driven bug fixing and vertical-slice integration tests: write one failing behavioral test first against a real non-production d... |
| 92 | Verificação, TDD & Segurança | [`typescript-best-practices`](skills/01-dev/engineering-security/typescript-best-practices/SKILL.md) | TypeScript best practices, plus deep-module package boundaries enforced with dependency-cruiser (entry-point imports only, tests thr... |
| 93 | 02-media-and-video | [`ffmpeg`](skills/02-media-and-video/ffmpeg/SKILL.md) | Process, transcode, resize, trim, sync, extract audio from, or concatenate video and audio files reliably with FFmpeg: apply web/Rem... |
| 94 | 02-media-and-video | [`motion-graphics`](skills/02-media-and-video/motion-graphics/SKILL.md) | Plan and build short, design-led, non-narrated motion graphics where motion carries the message (kinetic typography, hero stat count... |
| 95 | 02-media-and-video | [`raster-image-workflows`](skills/02-media-and-video/raster-image-workflows/SKILL.md) | Decide when to generate or edit raster bitmap images vs code/SVG assets, craft specific photographic or illustrative prompts, enforc... |
| 96 | 02-media-and-video | [`svg-character-animation`](skills/02-media-and-video/svg-character-animation/SKILL.md) | Animate layered SVG character rigs cleanly in browsers, GSAP timelines, CSS transforms, or frame-driven video engines (Remotion): pr... |
| 97 | 03-game-dev | [`phaser-animations`](skills/03-game-dev/phaser-animations/SKILL.md) | Implement and debug frame animations in Phaser 4: register global animations safely in this.anims (guarding duplicates across Scene... |
| 98 | 04-cad-and-3d | [`freecad-python-scripting`](skills/04-cad-and-3d/freecad-python-scripting/SKILL.md) | Write parametric FreeCAD Python scripts, macros, FeaturePython objects, and headless geometry pipelines cleanly: separate headless A... |
| 99 | 05-product-and-ops | [`brain-dump-capture`](skills/05-product-and-ops/brain-dump-capture/SKILL.md) | Transform a messy, unstructured brain dump of mixed ideas, tasks, plans, and fragments into a structured actionable view with zero i... |
| 100 | 05-product-and-ops | [`meeting-minutes`](skills/05-product-and-ops/meeting-minutes/SKILL.md) | Transform meeting transcripts, recordings, or rough notes from short internal meetings (<= 60 min) into concise, actionable minutes:... |
| 101 | 05-product-and-ops | [`product-launch-and-store-notes`](skills/05-product-and-ops/product-launch-and-store-notes/SKILL.md) | Plan product launches, verify computed business-plan viability, and write user-facing App Store (<= 4,000 chars) and Google Play (<=... |

## Validação e Testes

Execute antes de abrir *pull requests* ou após sincronizar atualizações:

```bash
# 1. Validar frontmatter YAML, links relativos e referências cruzadas das skills e o MANIFEST.sha256 (após editar qualquer arquivo em skills/: python check_skills.py --write-manifest)
python check_skills.py skills

# 2. Redundância: parágrafos repetidos entre skills (cópia quase literal falha; o resto vai para revisão)
python check_skills.py --redundancy

# 3. Executar a suíte de testes do servidor MCP (handshake, tools, resources, prompts, SHA-256, stdio)
node --test test/mcp-server.test.mjs
```

> Em Windows PowerShell com política restrita para scripts `.ps1`, use `node --test test/mcp-server.test.mjs`, `npm.cmd test` ou `npx.cmd -y github:Kitsune-27295/Dev.-DBs-Skills`.

---

## Estrutura do Repositório

```text
Dev.-DBs-Skills/
├── README.md               # Documentação principal, catálogo e guia MCP/CLI
├── NOTICE.md               # Créditos, licenças upstream e notas sobre fontes
├── MANIFEST.sha256         # Checksums SHA-256 de todos os arquivos em skills/
├── package.json            # Metadados npm/MCP e scripts
├── bin/
│   ├── mcp-runner.mjs               # Núcleo CLI compartilhado dos servidores MCP
│   ├── mcp-server.mjs               # Entrada completa (--scope <NN-scope|all>)
│   ├── mcp-01-dev.mjs               # Sub-MCP escopo 01-dev
│   ├── mcp-02-media-and-video.mjs   # Sub-MCP escopo 02-media-and-video
│   ├── mcp-03-game-dev.mjs          # Sub-MCP escopo 03-game-dev
│   ├── mcp-04-cad-and-3d.mjs        # Sub-MCP escopo 04-cad-and-3d
│   └── mcp-05-product-and-ops.mjs   # Sub-MCP escopo 05-product-and-ops
├── src/mcp-core.mjs                 # Implementação MCP parametrizada por escopo
├── install_skills.py                # Instalador CLI Python (--scope, --agent)
├── check_skills.py                  # Validador estático, redundância e manifesto
├── scripts/                         # Sync e checagem de drift dos espelhos MIT
├── upstream/                        # Espelhos MIT (pstack, ponytail, mattpocock-skills)
├── test/                            # Suíte de testes MCP e parity de alvos
└── skills/                          # Escopos numerados (01-dev + NN-*)
    ├── 01-dev/ (92 skills em 7 subcategorias)
    ├── 02-media-and-video/ (4 skills)
    ├── 03-game-dev/ (1 skill)
    ├── 04-cad-and-3d/ (1 skill)
    └── 05-product-and-ops/ (3 skills)
```

---

## Ajuda, Manutenção e Contribuição

- **Ajuda e problemas:** consulte [NOTICE.md](NOTICE.md) e o arquivo `references/sources.md` dentro de cada skill para fontes primárias, ou abra um registro em [GitHub Issues](https://github.com/Kitsune-27295/Dev.-DBs-Skills/issues).
- **Manutenção e licença:** mantido por [@Kitsune-27295](https://github.com/Kitsune-27295), distribuído sob licença MIT ([package.json](package.json)) e com atribuições detalhadas em [NOTICE.md](NOTICE.md).
- **Como contribuir:** skills de desenvolvimento ficam em `skills/01-dev/<categoria>/<nome>/` e demais domínios em `skills/NN-<escopo>/<nome>/` (nome único em todo o pacote; categoria/escopo novo exige entrada e plugin `dev-dbs-<escopo>` em [.claude-plugin/marketplace.json](.claude-plugin/marketplace.json)); ao adicionar ou alterar qualquer arquivo em `skills/`, rode `python check_skills.py --write-manifest` e `--write-readme` para atualizar [MANIFEST.sha256](MANIFEST.sha256) e o catálogo acima, validando tudo com `python check_skills.py skills` e `node --test test/*.test.mjs`.
