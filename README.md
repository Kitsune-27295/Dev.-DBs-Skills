# Dev.-DBs-Skills

Catálogo unificado de **Agent Skills** portáteis ([`agentskills.io`](https://agentskills.io)) para **Claude Code**, **Antigravity IDE**, **Codex CLI**, **Cursor**, **VS Code** e **Windsurf**, utilizáveis e instaláveis via **servidor MCP (*stdio*)** ou **CLI Python / `npx skills`**.

---

## O que este projeto faz

Reúne num único pacote verificável **skills autocontidas** — fundadas integralmente nas 60 skills de `cursor/plugins/pstack` (MIT) mais `agent-rules-authoring`, `skill-creation-workflow` e `knowledge-map` (skill original do pacote), enriquecidas com regras sintetizadas de `dietrichgebert/ponytail` (MIT), `mattpocock/skills` (MIT), Lauren Tan / SpaceXSI e auditorias mineradas de engenharia e bancos de dados:

- **Skills Pilares (3):** `poteto-help` (índice e roteamento do catálogo), `setup-pstack` (bootstrap de projeto, tracker e `GLOSSARY.md`/`docs/adr/`) e `automate-me` (automação recorrente).
- **Arquitetura & Design (4):** `architect` (arquitetura, DDD, fronteiras, schema e trade-offs), `blast-radius` (análise de impacto), `correct` (correção de rumo e remoção de código morto) e `knowledge-map` (grafo determinístico de código e vaults Markdown).
- **Princípios de Engenharia (24):** 24 princípios focados (`principle-*`), incluindo guarda de janela de contexto, modelagem de domínio, operações idempotentes, módulos profundos, simplicidade, desacoplamento e tratamento de erros.
- **Cloud-Native, Agentes & Harness (14):** `agent-rules-authoring`, `ai-evals`, `arena`, `deliverable-formats`, `docker-and-podman`, `ketchup`, `ketchup-video`, `make-bot-ui`, `mcp-server-architect`, `recall`, `reflect`, `skill-creation-workflow`, `swarm` e `unslop`.
- **Documentação, Visual & Artefatos (15):** `canvas-design`, `docx`, `frontend-design`, `gsap-core`, `gsap-performance`, `gsap-plugins`, `gsap-timeline`, `mermaid-diagram`, `pdf`, `pptx`, `teach`, `technical-writing`, `theme-factory`, `ui-design-system` e `xlsx`.
- **Workflow & Modos de Pensamento (9):** `bro`, `figure-it-out`, `how`, `in-your-own-words`, `poteto-mode`, `reframe`, `sharpen`, `show-me-your-work` e `why`.
- **Verificação, Bancos, TDD & Segurança (14):** `benchmark-checklist`, `create-formal-verification-skill`, `create-verification-skill`, `database-audit`, `database-diagnostics`, `interrogate`, `maintain-formal-verification-skill`, `maintain-verification-skill`, `no-comments`, `no-prose`, `react-nextjs-performance`, `statechart`, `tdd` e `typescript-best-practices`.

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

**Execução MCP a partir de um clone local:**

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
| 1 | Skills Pilares | [`automate-me`](skills/pillars/automate-me/SKILL.md) | Draft or revise a personal `-mode` skill via skill authoring and `unslop`, optionally pulling fresh evidence from recent transcripts... |
| 2 | Skills Pilares | [`poteto-help`](skills/pillars/poteto-help/SKILL.md) | Guides users through pstack setup, /poteto-mode, start-of-task skill selection (max 3 skills, process -> implementation -> review, p... |
| 3 | Skills Pilares | [`setup-pstack`](skills/pillars/setup-pstack/SKILL.md) | Configure which models pstack uses per role, complexity levels 0-4, subagent model routing, 4 KB always-on budget, and fallback poli... |
| 4 | Arquitetura & Design | [`architect`](skills/architecture/architect/SKILL.md) | Sketch types, signatures, and module seams before code using Matt Pocock deep-module vocabulary (Module, Interface, Implementation,... |
| 5 | Arquitetura & Design | [`blast-radius`](skills/architecture/blast-radius/SKILL.md) | Find what a change could break beyond the diff across six axes (Code, Data, Interfaces, Tests, Docs, Release), gate migrations/break... |
| 6 | Arquitetura & Design | [`correct`](skills/architecture/correct/SKILL.md) | Apply the SpaceXSI Inverse Trust Pyramid and pstack /correct ratchet: turn repeated agent mistakes into architecture, directory-stru... |
| 7 | Arquitetura & Design | [`knowledge-map`](skills/architecture/knowledge-map/SKILL.md) | Give an AI agent a persistent, auditable map of a folder (code, docs, notes) so it answers structural questions without crawling fil... |
| 8 | Princípios de Engenharia | [`principle-attack-the-premise`](skills/principles/principle-attack-the-premise/SKILL.md) | Apply when two or more fixes that share one premise have failed the same gate. Write the premise down and test it directly before yo... |
| 9 | Princípios de Engenharia | [`principle-boundary-discipline`](skills/principles/principle-boundary-discipline/SKILL.md) | Apply when wiring validation, error handling, or framework adapters. Concentrate guards at system boundaries (CLI, config, network,... |
| 10 | Princípios de Engenharia | [`principle-build-the-lever`](skills/principles/principle-build-the-lever/SKILL.md) | Apply to any non-trivial work, not just bulk work: edits, migrations, analyses, checks. Build the tool that does it or proves it (co... |
| 11 | Princípios de Engenharia | [`principle-encode-lessons-in-structure`](skills/principles/principle-encode-lessons-in-structure/SKILL.md) | Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. Encode the rule as a lin... |
| 12 | Princípios de Engenharia | [`principle-exhaust-the-design-space`](skills/principles/principle-exhaust-the-design-space/SKILL.md) | Apply when facing a novel UI interaction or architectural decision with no precedent in the codebase. Build 2-3 competing prototypes... |
| 13 | Princípios de Engenharia | [`principle-experience-first`](skills/principles/principle-experience-first/SKILL.md) | Apply when product, UX, or feature-scope tradeoffs come up. Choose user delight over implementation convenience; ship fewer polished... |
| 14 | Princípios de Engenharia | [`principle-explain-the-number`](skills/principles/principle-explain-the-number/SKILL.md) | Apply before you measure, and before you trust, report, or act on a number you measured: a speedup, a regression, a throughput, a la... |
| 15 | Princípios de Engenharia | [`principle-fix-root-causes`](skills/principles/principle-fix-root-causes/SKILL.md) | Apply when debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when... |
| 16 | Princípios de Engenharia | [`principle-foundational-thinking`](skills/principles/principle-foundational-thinking/SKILL.md) | Apply SpaceXSI foundations-before-software-factories and Matt Pocock software-factory design: choose core types/data structures, seq... |
| 17 | Princípios de Engenharia | [`principle-guard-the-context-window`](skills/principles/principle-guard-the-context-window/SKILL.md) | Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summari... |
| 18 | Princípios de Engenharia | [`principle-laziness-protocol`](skills/principles/principle-laziness-protocol/SKILL.md) | Apply Ponytail lazy-senior-dev discipline and Reuse-First Ladder: solve the whole problem with the least new code (skip -> codebase... |
| 19 | Princípios de Engenharia | [`principle-make-operations-idempotent`](skills/principles/principle-make-operations-idempotent/SKILL.md) | Apply when designing idempotent commands, database transactions, race-condition ladders (unique constraint, atomic conditional UPDAT... |
| 20 | Princípios de Engenharia | [`principle-migrate-callers-then-delete-legacy-apis`](skills/principles/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | Apply when introducing a new internal API while old callers still exist. Migrate callers and delete the old API in the same wave ins... |
| 21 | Princípios de Engenharia | [`principle-minimize-reader-load`](skills/principles/principle-minimize-reader-load/SKILL.md) | Apply when reviewing or shaping code that's hard to trace. Count layers between question and answer, and hidden state in the reader'... |
| 22 | Princípios de Engenharia | [`principle-model-the-domain`](skills/principles/principle-model-the-domain/SKILL.md) | Apply when writing stateful logic, or when code branches a lot, keeps several booleans or flags in sync, grows an if/else chain per... |
| 23 | Princípios de Engenharia | [`principle-never-block-on-the-human`](skills/principles/principle-never-block-on-the-human/SKILL.md) | Apply when tempted to ask 'should I do X?' on reversible work. Use when invoking principle-never-block-on-the-human. |
| 24 | Princípios de Engenharia | [`principle-outcome-oriented-execution`](skills/principles/principle-outcome-oriented-execution/SKILL.md) | Apply during planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture; don't preserve smo... |
| 25 | Princípios de Engenharia | [`principle-prove-it-works`](skills/principles/principle-prove-it-works/SKILL.md) | Apply after completing a task, before declaring done. Verify against the real artifact (run the feature, read the actual value, insp... |
| 26 | Princípios de Engenharia | [`principle-redesign-from-first-principles`](skills/principles/principle-redesign-from-first-principles/SKILL.md) | Apply when integrating a new requirement into an existing design. Use when invoking principle-redesign-from-first-principles. |
| 27 | Princípios de Engenharia | [`principle-separate-before-serializing-shared-state`](skills/principles/principle-separate-before-serializing-shared-state/SKILL.md) | Apply when concurrent actors might write to the same file, branch, key, or state object. Eliminate the sharing first; serialize stru... |
| 28 | Princípios de Engenharia | [`principle-sequence-verifiable-units`](skills/principles/principle-sequence-verifiable-units/SKILL.md) | Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs. Break work into small uni... |
| 29 | Princípios de Engenharia | [`principle-subtract-before-you-add`](skills/principles/principle-subtract-before-you-add/SKILL.md) | Apply when sequencing an addition, refactor, simplification, or safe deletion audit (Ponytail Gain): remove dead code, redundant val... |
| 30 | Princípios de Engenharia | [`principle-test-behavior-not-implementation`](skills/principles/principle-test-behavior-not-implementation/SKILL.md) | Apply when you write, change, or keep a test. Assert what the code's users can observe, so that the test fails when that behavior br... |
| 31 | Princípios de Engenharia | [`principle-type-system-discipline`](skills/principles/principle-type-system-discipline/SKILL.md) | Apply when designing types, reviewing a function signature, or writing code in any statically-typed language. Make illegal states un... |
| 32 | Cloud-Native, Agentes & Harness | [`agent-rules-authoring`](skills/cloud-native-ai/agent-rules-authoring/SKILL.md) | Creates, audits and keeps lean the instruction files agents read: `CLAUDE.md`, `AGENTS.md` (agents.md format), `GEMINI.md` and `.age... |
| 33 | Cloud-Native, Agentes & Harness | [`ai-evals`](skills/cloud-native-ai/ai-evals/SKILL.md) | Builds the evaluation loop for an LLM app, RAG pipeline or agent: collect realistic questions and full traces, run error analysis (o... |
| 34 | Cloud-Native, Agentes & Harness | [`arena`](skills/cloud-native-ai/arena/SKILL.md) | Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use when asked for /aren... |
| 35 | Cloud-Native, Agentes & Harness | [`deliverable-formats`](skills/cloud-native-ai/deliverable-formats/SKILL.md) | Routes a request for a finished deliverable (editable doc, slide deck, design or prototype, short animation or explainer video, dash... |
| 36 | Cloud-Native, Agentes & Harness | [`docker-and-podman`](skills/cloud-native-ai/docker-and-podman/SKILL.md) | Design, optimize, harden, and troubleshoot OCI containers across Docker, Docker Compose, and daemonless rootless Podman: multi-stage... |
| 37 | Cloud-Native, Agentes & Harness | [`ketchup`](skills/cloud-native-ai/ketchup/SKILL.md) | Catch the user up on what changed in this chat since their last message, in plain words and small visuals. List every item waiting o... |
| 38 | Cloud-Native, Agentes & Harness | [`ketchup-video`](skills/cloud-native-ai/ketchup-video/SKILL.md) | Catch the user up like /ketchup, with a short subtitled video of slides for what happened and the waiting calls as text under it. Us... |
| 39 | Cloud-Native, Agentes & Harness | [`make-bot-ui`](skills/cloud-native-ai/make-bot-ui/SKILL.md) | Use when building a custom UI (page, dashboard, buttons) that should wake a Grok Bot over a webhook, when the user must provide a we... |
| 40 | Cloud-Native, Agentes & Harness | [`mcp-server-architect`](skills/cloud-native-ai/mcp-server-architect/SKILL.md) | Design, document, implement, containerize, and manage the full CRUD lifecycle of Model Context Protocol (MCP) servers across local s... |
| 41 | Cloud-Native, Agentes & Harness | [`recall`](skills/cloud-native-ai/recall/SKILL.md) | Reconstruct working context from chat history, live state, dated chief-of-staff wiki logs, and shared records; or compact in-flight... |
| 42 | Cloud-Native, Agentes & Harness | [`reflect`](skills/cloud-native-ai/reflect/SKILL.md) | Mine the active transcript for durable learnings and route each to a concrete edit on an existing skill, audit and prune project aut... |
| 43 | Cloud-Native, Agentes & Harness | [`skill-creation-workflow`](skills/cloud-native-ai/skill-creation-workflow/SKILL.md) | Owns the lifecycle of an Agent Skill (SKILL.md) and agentskills.io spec facts: capture intent and a baseline, run admission, design... |
| 44 | Cloud-Native, Agentes & Harness | [`swarm`](skills/cloud-native-ai/swarm/SKILL.md) | Fan out N parallel workers, drain them, and return one report. Use when asked for /swarm, 'swarm this', or parallel coverage, races,... |
| 45 | Cloud-Native, Agentes & Harness | [`unslop`](skills/cloud-native-ai/unslop/SKILL.md) | Cut AI tells from any writing while preserving meaning and intended tone. Not for stripping code comments (`no-comments`) or structu... |
| 46 | Documentação & Ensino | [`canvas-design`](skills/documentation/canvas-design/SKILL.md) | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to crea... |
| 47 | Documentação & Ensino | [`docx`](skills/documentation/docx/SKILL.md) | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templates (.dotx fi... |
| 48 | Documentação & Ensino | [`frontend-design`](skills/documentation/frontend-design/SKILL.md) | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic directio... |
| 49 | Documentação & Ensino | [`gsap-core`](skills/documentation/gsap-core/SKILL.md) | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsi... |
| 50 | Documentação & Ensino | [`gsap-performance`](skills/documentation/gsap-performance/SKILL.md) | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP ani... |
| 51 | Documentação & Ensino | [`gsap-plugins`](skills/documentation/gsap-plugins/SKILL.md) | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText,... |
| 52 | Documentação & Ensino | [`gsap-timeline`](skills/documentation/gsap-timeline/SKILL.md) | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreogr... |
| 53 | Documentação & Ensino | [`mermaid-diagram`](skills/documentation/mermaid-diagram/SKILL.md) | Decides whether a Mermaid diagram earns its place beside prose, then drafts, validates, repairs and edits syntax-correct diagrams (f... |
| 54 | Documentação & Ensino | [`pdf`](skills/documentation/pdf/SKILL.md) | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, com... |
| 55 | Documentação & Ensino | [`pptx`](skills/documentation/pptx/SKILL.md) | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide deck... |
| 56 | Documentação & Ensino | [`teach`](skills/documentation/teach/SKILL.md) | Explain a body of work plainly so a person actually understands it. Runs the `how` and `why` skills and weaves what they find into o... |
| 57 | Documentação & Ensino | [`technical-writing`](skills/documentation/technical-writing/SKILL.md) | Layered technical-writing and library-docs standard: Diátaxis 4 forms, Google developer style, STE, Global English, explore/exploit... |
| 58 | Documentação & Ensino | [`theme-factory`](skills/documentation/theme-factory/SKILL.md) | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 p... |
| 59 | Documentação & Ensino | [`ui-design-system`](skills/documentation/ui-design-system/SKILL.md) | Build systematic UI design systems: generate primary/secondary/neutral/semantic design tokens from a brand hex color, calculate 8pt... |
| 60 | Documentação & Ensino | [`xlsx`](skills/documentation/xlsx/SKILL.md) | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read,... |
| 61 | Workflow & Modos de Pensamento | [`bro`](skills/workflow-mattpocock/bro/SKILL.md) | Restate the last message in plain human language, with no jargon: context first, short literal sentences, the project's glossary ter... |
| 62 | Workflow & Modos de Pensamento | [`figure-it-out`](skills/workflow-mattpocock/figure-it-out/SKILL.md) | Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews a... |
| 63 | Workflow & Modos de Pensamento | [`how`](skills/workflow-mattpocock/how/SKILL.md) | Explain subsystem architecture, runtime flow, onboarding mental models, and placement/ownership/layering questions ("where should th... |
| 64 | Workflow & Modos de Pensamento | [`in-your-own-words`](skills/workflow-mattpocock/in-your-own-words/SKILL.md) | Restate in your own words what you think the user's goals are and what problem they're trying to solve. Use when asked for /in-your-... |
| 65 | Workflow & Modos de Pensamento | [`poteto-mode`](skills/workflow-mattpocock/poteto-mode/SKILL.md) | poteto's rigorous execution mode (`pstack` 22 playbooks including behavior-preserving refactoring + smell-to-treatment catalog, Matt... |
| 66 | Workflow & Modos de Pensamento | [`reframe`](skills/workflow-mattpocock/reframe/SKILL.md) | Teach the expert words for what the operator is building, borrow words from neighboring fields that solved the same problem, then re... |
| 67 | Workflow & Modos de Pensamento | [`sharpen`](skills/workflow-mattpocock/sharpen/SKILL.md) | Make a task deeper and resolve design-tree decisions through relentless frontier grilling (including human-in-the-loop workflow loop... |
| 68 | Workflow & Modos de Pensamento | [`show-me-your-work`](skills/workflow-mattpocock/show-me-your-work/SKILL.md) | Keep a reviewable decision trail for long-running or unattended work: a TSV log with one row per decision (what, why, evidence, resu... |
| 69 | Workflow & Modos de Pensamento | [`why`](skills/workflow-mattpocock/why/SKILL.md) | Investigate design rationale, regressions, postmortems, hard bugs or primary-source technical questions (commit/PR archaeology, prim... |
| 70 | Verificação, TDD & Segurança | [`benchmark-checklist`](skills/engineering-security/benchmark-checklist/SKILL.md) | Vet a perf measurement (limiter, tuning, limits, errors, repeatability, relevance, and whether the work happened) before you report... |
| 71 | Verificação, TDD & Segurança | [`create-formal-verification-skill`](skills/engineering-security/create-formal-verification-skill/SKILL.md) | Generate a project-local skill that formally verifies the code where a bug costs the most and tests reach the least, in any language... |
| 72 | Verificação, TDD & Segurança | [`create-verification-skill`](skills/engineering-security/create-verification-skill/SKILL.md) | Generate a project-local verification skill that drives your app the way a user does — any language, framework, or platform. Use whe... |
| 73 | Verificação, TDD & Segurança | [`database-audit`](skills/engineering-security/database-audit/SKILL.md) | Read-only audit and router for an application's database across seven areas: exposure (open port, leaked key, public tables), backup... |
| 74 | Verificação, TDD & Segurança | [`database-diagnostics`](skills/engineering-security/database-diagnostics/SKILL.md) | Read-only health check of one database engine with ready SELECT scripts: PostgreSQL 16 to 18 (31 scripts: locks, bloat, wraparound,... |
| 75 | Verificação, TDD & Segurança | [`interrogate`](skills/engineering-security/interrogate/SKILL.md) | Adversarial code review of a diff or PR (including a two-axis standards and spec review), a one-shot whole-repo quality audit, plus... |
| 76 | Verificação, TDD & Segurança | [`maintain-formal-verification-skill`](skills/engineering-security/maintain-formal-verification-skill/SKILL.md) | Bring a project's formal verification back in line with the code after the code changes: find the commits that touched verified code... |
| 77 | Verificação, TDD & Segurança | [`maintain-verification-skill`](skills/engineering-security/maintain-verification-skill/SKILL.md) | Periodic pass that keeps a project's verification skill and feature map honest: parallel source readers per feature, one live sessio... |
| 78 | Verificação, TDD & Segurança | [`no-comments`](skills/engineering-security/no-comments/SKILL.md) | Strip workaround/excuse comments with Comment Sicko, ban inline justification comments (SpaceXSI), encode claimed constraints as lin... |
| 79 | Verificação, TDD & Segurança | [`no-prose`](skills/engineering-security/no-prose/SKILL.md) | Audit unstructured agent-facing prose, replace enforceable rules with code, types, lints, and tests, and prune remaining text by bli... |
| 80 | Verificação, TDD & Segurança | [`react-nextjs-performance`](skills/engineering-security/react-nextjs-performance/SKILL.md) | Optimize React and Next.js applications in priority order: eliminate async request waterfalls, trim client bundle size (direct impor... |
| 81 | Verificação, TDD & Segurança | [`statechart`](skills/engineering-security/statechart/SKILL.md) | Check a TLA+ model with TLC or a Lean 4 proof and draw it as Mermaid. Report shortest bug paths for TLA+, and plain-English lemma gr... |
| 82 | Verificação, TDD & Segurança | [`tdd`](skills/engineering-security/tdd/SKILL.md) | Test-driven bug fixing and vertical-slice integration tests: write one failing behavioral test first against a real non-production d... |
| 83 | Verificação, TDD & Segurança | [`typescript-best-practices`](skills/engineering-security/typescript-best-practices/SKILL.md) | TypeScript best practices, plus deep-module package boundaries enforced with dependency-cruiser (entry-point imports only, tests thr... |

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
├── bin/mcp-server.mjs      # Entrada stdio do servidor MCP
├── src/mcp-core.mjs        # Implementação MCP (tools, resources, prompts, install)
├── install_skills.py       # Instalador CLI Python multi-agente
├── check_skills.py         # Validador estático, redundância e gerador de manifest
├── scripts/                # Automação de sync e checagem de drift contra upstreams MIT
├── upstream/               # Espelhos MIT (pstack, ponytail, mattpocock-skills) + upstream.lock.json
├── test/mcp-server.test.mjs# Suíte de testes do servidor MCP
└── skills/                 # skills em categorias
    ├── pillars/ (3)
    │   ├── automate-me/
    │   ├── poteto-help/
    │   └── setup-pstack/
    ├── architecture/ (4)
    │   ├── architect/
    │   ├── blast-radius/
    │   ├── correct/
    │   └── knowledge-map/
    ├── principles/ (24)
    │   └── principle-*/
    ├── cloud-native-ai/ (14)
    │   ├── agent-rules-authoring/
    │   ├── ai-evals/
    │   ├── arena/
    │   ├── deliverable-formats/
    │   ├── docker-and-podman/
    │   ├── ketchup/
    │   ├── ketchup-video/
    │   ├── make-bot-ui/
    │   ├── mcp-server-architect/
    │   ├── recall/
    │   ├── reflect/
    │   ├── skill-creation-workflow/
    │   ├── swarm/
    │   └── unslop/
    ├── documentation/ (15)
    │   ├── canvas-design/
    │   ├── docx/
    │   ├── frontend-design/
    │   ├── gsap-core/
    │   ├── gsap-performance/
    │   ├── gsap-plugins/
    │   ├── gsap-timeline/
    │   ├── mermaid-diagram/
    │   ├── pdf/
    │   ├── pptx/
    │   ├── teach/
    │   ├── technical-writing/
    │   ├── theme-factory/
    │   ├── ui-design-system/
    │   └── xlsx/
    ├── workflow-mattpocock/ (9)
    │   ├── bro/
    │   ├── figure-it-out/
    │   ├── how/
    │   ├── in-your-own-words/
    │   ├── poteto-mode/
    │   ├── reframe/
    │   ├── sharpen/
    │   ├── show-me-your-work/
    │   └── why/
    └── engineering-security/ (14)
        ├── benchmark-checklist/
        ├── create-formal-verification-skill/
        ├── create-verification-skill/
        ├── database-audit/
        ├── database-diagnostics/
        ├── interrogate/
        ├── maintain-formal-verification-skill/
        ├── maintain-verification-skill/
        ├── no-comments/
        ├── no-prose/
        ├── react-nextjs-performance/
        ├── statechart/
        ├── tdd/
        └── typescript-best-practices/
```

---

## Ajuda, Manutenção e Contribuição

- **Ajuda e problemas:** consulte [NOTICE.md](NOTICE.md) e o arquivo `references/sources.md` dentro de cada skill para fontes primárias, ou abra um registro em [GitHub Issues](https://github.com/Kitsune-27295/Dev.-DBs-Skills/issues).
- **Manutenção e licença:** mantido por [@Kitsune-27295](https://github.com/Kitsune-27295), distribuído sob licença MIT ([package.json](package.json)) e com atribuições detalhadas em [NOTICE.md](NOTICE.md).
- **Como contribuir:** cada skill fica em `skills/<categoria>/<nome>/` (nome único em todo o pacote; categoria nova exige entrada em [.claude-plugin/marketplace.json](.claude-plugin/marketplace.json)); ao adicionar ou alterar qualquer arquivo em `skills/`, rode `python check_skills.py --write-manifest` para atualizar [MANIFEST.sha256](MANIFEST.sha256), o catálogo acima e a lista `PACK` em [check_skills.py](check_skills.py), validando tudo com `python check_skills.py skills` e `node --test test/mcp-server.test.mjs`.
