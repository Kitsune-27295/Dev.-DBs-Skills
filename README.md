# Dev.-DBs-Skills

Catálogo unificado de **85 Agent Skills** portáteis ([`agentskills.io`](https://agentskills.io)) para **Claude Code**, **Antigravity IDE**, **Codex CLI**, **Cursor**, **VS Code** e **Windsurf**, utilizáveis e instaláveis via **servidor MCP (*stdio*)** ou **CLI Python / `npx skills`**.

---

## O que este projeto faz

Reúne num único pacote verificável **85 skills autocontidas** cobrindo todo o ciclo de engenharia de software e dados:

- **Skills pilares (2):** `skill-orchestrator` + `model-effort-routing` formam o protocolo de início de tarefa: a primeira decide quais instruções e skills se aplicam e em que ordem (incluindo regras comportamentais estilo Karpathy para `CLAUDE.md`/`AGENTS.md`), a segunda decide modelo, esforço e delegação, sempre pela solução mais econômica e eficaz.
- **Arquitetura & Design de Software (9 skills):** estilos arquiteturais (Hexagonal, Clean, Layered, Modular Monolith, Microservices, EDA, CQRS, Event Sourcing, Vertical Slice, BFF, Micro-Frontends, Microkernel, Actor Model/Space-Based), DDD estratégico, SSOT/SOLID pragmático, modelagem defensiva e módulos profundos.
- **Componentes de Software (8 skills):** Router/Front Controller, API Gateway/Reverse Proxy, Middleware, Cache, Background Worker, Rate Limiter, AuthN/AuthZ, Repository/Unit of Work, DTO/Mapper/ACL, Validator, Feature Flags, State Machine, E-mail transacional.
- **Princípios & Conceitos Fundamentais (4 skills):** aprofundamentos de SSOT/DRY, OCP, SRP, DIP/Composition Root, KISS/YAGNI/AHA, Value Objects e Problem Details/Result.
- **Cloud-Native, Resiliência, Evolução & IA (12 skills):** coordenação multiagente, MCP Apps, memória de sessão e higiene de memória, portão de qualidade de texto, relatório de custo de agentes, migração de configuração e diagnóstico Zabbix, orquestração de instruções e skills (CLAUDE.md/AGENTS.md, roteamento), roteamento de modelo e esforço (a opção mais econômica e eficaz), pesquisa profunda na web com citações verificadas, 12/15-Factor, Circuit Breaker/Retry/OpenTelemetry, Expand–Contract zero-downtime, YAGNI evolutivo, pirâmides/troféus de testes, Agentic RAG e Context/Harness Engineering, criação de skills.
- **Documentação, Diagramas & Contratos (3 skills):** ADRs, arc42 + OpenAPI/AsyncAPI, C4 Model, Diátaxis e Mermaid.
- **Workflow de Engenharia — Matt Pocock Pack (25 skills):** triagem, *wayfinder*, retrospectiva, *handoff*, protótipo, modelagem de domínio, guardrails de git, *wizard*, módulos profundos em TS, pre-commit e questionários (12 skills adicionadas do upstream MIT, mais `ask-matt`, `improve-codebase-architecture`, `software-factory`, `teach`, `migrate-to-shoehorn` e `scaffold-exercises` na segunda passada de 2026-12-02; `pr`, `claude-handoff`, `research`, `writing-for-agents`, `chief-of-staff`, `loop-me` e `perfect-docs` foram fundidos em skills vizinhas), fluxo ponta a ponta (`setup-matt-pocock-skills` → `grilling` → `to-spec` → `to-tickets` → `implement` + `tdd` → `code-review`), com invocação autônoma pelo modelo liberada para execuções completas de ponta a ponta.
- **Fundamentos de Engenharia & Segurança (17 skills):** revisão e descrição de PRs, desempenho de aplicações, auditorias de simplificação, acessibilidade (WCAG), testes confiáveis no CI, ameaças e triagem de vulnerabilidades, verificação em ciclo fechado, segurança operacional e pós-mortem sem culpa, auditoria geral, diagnóstico de bugs por loop de feedback (`diagnosing-bugs`), automação de QA com Playwright (ciclo completo com guardrails anti-batota), padrões de escrita de código limpo para agentes, auditoria somente leitura de repositórios open-source externos, commits atômicos e higiene Git, proteção anti-client-trust, *race conditions*, idempotência, refatoração incremental em camadas, testes de integração com DB real e auditoria de segurança, gestão de dependências e cadeia de suprimentos, estudo *clean-room* de artefactos compilados com auditoria de exposição de releases.
- **Bancos de Dados & Governança (2 skills):** auditoria de SQL Server, auditoria em 7 frentes, exposição e RLS, *backup & restore drill*, controle de custos, transações ACID, *constraints* de esquema, *migrations* e performance (`EXPLAIN ANALYZE`).
- **Diagnósticos de Motores SQL em Produção (3 skills):** 80 scripts só de leitura para PostgreSQL (16–18), SQL Server (2019–2025) e SQLite (3.49–3.53).

## Por que usar este repositório

- **Zero dependências externas em runtime:** tanto o servidor MCP em Node.js ESM ([bin/mcp-server.mjs](bin/mcp-server.mjs)) como os scripts CLI ([install_skills.py](install_skills.py) e [check_skills.py](check_skills.py)) usam exclusivamente bibliotecas padrão.
- **Dupla via de consumo (MCP + instalação local):** carregue instruções sob demanda via *progressive disclosure* (`skill://index.json`, `get_skill`) sem poluir o contexto com as 85 skills de uma vez, ou instale uma seleção exata no workspace/máquina.
- **Integridade verificada por SHA-256 e validação estática:** cada arquivo em `skills/` possui hash registrado em [MANIFEST.sha256](MANIFEST.sha256) e passa por validação de frontmatter, links relativos e referências cruzadas.
- **Portabilidade multi-agente:** o instalador (`install_skills`, `--agent` no Python) conhece `claude`, `antigravity`, `agents`, `codex` (lê `.agents/skills` e `~/.agents/skills`, confirmado na doc do fornecedor), `cursor`, `copilot`, `devin`, `dsh`, `gemini`, `grok`, `hermes`, `kiro`, `opencode`, `qoder`, `rovodev` e `vibe`; um agente desconhecido agora é erro (antes instalava em silêncio em `.claude/skills`). Matriz com o que foi verificado e o que não foi: `skills/cloud-native-ai/context-and-harness-engineering/references/harness-install-matrix.md`.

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
- *"Lista ou pesquisa skills de arquitetura/SQL neste MCP e aplica `clean-architecture`."*
- *"Usa `install_skills` para instalar `grilling`, `to-spec` e `tdd` neste projeto para o Antigravity/Claude."*

### 2. Instalar via CLI sem servidor MCP

**Script Python incluído ([install_skills.py](install_skills.py)):**

```bash
# Instalar todas as 85 skills no projeto atual (./.claude/skills)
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
npx skills add Kitsune-27295/Dev.-DBs-Skills -g -a claude,antigravity -s 'clean-architecture' --copy -y
```

---

### 3. Instalar como plugin do Claude Code (por categoria)

O repositório é também um *marketplace* do Claude Code ([.claude-plugin/marketplace.json](.claude-plugin/marketplace.json)): cada categoria de `skills/` é um plugin, e `dev-dbs-all` traz todas. As skills de plugin são invocadas com prefixo (`/dev-dbs-architecture:clean-architecture`).

```text
/plugin marketplace add Kitsune-27295/Dev.-DBs-Skills
/plugin install dev-dbs-architecture@dev-dbs-skills
/plugin install dev-dbs-all@dev-dbs-skills
```

## Como o Servidor MCP Funciona

Implementado em [src/mcp-core.mjs](src/mcp-core.mjs) e exposto em [bin/mcp-server.mjs](bin/mcp-server.mjs) (compatível com MCP `2024-11-05`, `2025-03-26` e `2025-06-18`):

| Superfície MCP | Identificadores | O que faz |
|---|---|---|
| **Tools — Descoberta & Uso** | `list_skills`, `search_skills`, `get_skill`, `read_skill_file` | Lista/pesquisa as 85 skills, lê `SKILL.md` sob demanda (com `include_references` opcional) e acede a `references/sources.md`, templates e scripts `.sql` com proteção contra *path traversal*. |
| **Tools — Instalação & Auditoria** | `install_skills`, `check_installed_skills` | Copia 1, várias ou todas (`["*"]`) as skills para `claude`, `antigravity`, `agents`, `codex`, `cursor` ou `target_dir`, verifica hashes SHA-256 em [MANIFEST.sha256](MANIFEST.sha256) e valida links/frontmatter. |
| **Resources** | `skill://index.json`, `skill://{name}/{+path}` | Expõe o catálogo JSON completo e qualquer arquivo interno via URI `skill://`. |
| **Prompts** | Todas as 85 skills em `prompts/list` / `prompts/get` | Permite invocar qualquer skill como *prompt*/*slash* do cliente MCP com argumento opcional `context`. |

---

## Catálogo Completo (85 Skills)

| # | Categoria | Skill | Resumo |
|---:|---|---|---|
| 1 | Skills Pilares | [`model-effort-routing`](skills/pillars/model-effort-routing/SKILL.md) | Find the most economical effective solution: pick the model tier and reasoning effort a task deserves, route and delegate to subagents, a... |
| 2 | Skills Pilares | [`skill-orchestrator`](skills/pillars/skill-orchestrator/SKILL.md) | Decides which instructions and skills apply to a task and in what order, and keeps CLAUDE.md, AGENTS.md, GEMINI.md and Cursor rules lean,... |
| 3 | Arquitetura & Design de Software | [`architecture-decision-trees-tradeoffs`](skills/architecture/architecture-decision-trees-tradeoffs/SKILL.md) | Choose an architecture style, hosting model, or technology by ranking driving -ilities, counting architectural quanta, and naming trade-o... |
| 4 | Arquitetura & Design de Software | [`bff-pattern`](skills/architecture/bff-pattern/SKILL.md) | Design client-aligned frontend and edge architectures: Backend for Frontend (BFF) — one team-owned edge backend per user experience (web,... |
| 5 | Arquitetura & Design de Software | [`clean-architecture`](skills/architecture/clean-architecture/SKILL.md) | Keep business rules independent of frameworks, UI, and databases across four classic boundary styles: Clean Architecture concentric circl... |
| 6 | Arquitetura & Design de Software | [`codebase-design`](skills/architecture/codebase-design/SKILL.md) | Shared vocabulary for designing deep modules |
| 7 | Arquitetura & Design de Software | [`defensive-domain-modeling`](skills/architecture/defensive-domain-modeling/SKILL.md) | Model domains strategically and defensively so invalid states cannot exist: parse raw data into stronger types once, build immutable Valu... |
| 8 | Arquitetura & Design de Software | [`event-driven-architecture`](skills/architecture/event-driven-architecture/SKILL.md) | Design and review event-driven systems by naming the exact pattern and pairing it with reliable delivery: Event Notification, Event-Carri... |
| 9 | Arquitetura & Design de Software | [`microservices-architecture`](skills/architecture/microservices-architecture/SKILL.md) | Design, review, and split distributed service architectures: Microservices (independently deployable subdomain services, private database... |
| 10 | Arquitetura & Design de Software | [`monolith-architecture`](skills/architecture/monolith-architecture/SKILL.md) | Single-deployable architecture in two modes: the plain monolith and the Monolith-First decision (one process, in-process calls, ACID tran... |
| 11 | Arquitetura & Design de Software | [`vertical-slice-architecture`](skills/architecture/vertical-slice-architecture/SKILL.md) | Organize codebases along the axis of change across three granularities: Vertical Slice Architecture (per-request slices holding endpoint,... |
| 12 | Componentes de Software | [`api-design`](skills/components/api-design/SKILL.md) | Design and review HTTP APIs and their request-handling edge: REST resource naming, method semantics, status codes, cursor pagination, fil... |
| 13 | Componentes de Software | [`authn-authz-guard`](skills/components/authn-authz-guard/SKILL.md) | Decide who a caller is, whether the session or token still proves it, and what that caller may do to this object: password and MFA rules,... |
| 14 | Componentes de Software | [`background-worker-job-scheduler`](skills/components/background-worker-job-scheduler/SKILL.md) | Design and review background workers, job schedulers, and local state-machine or workflow lifecycles: async off-request execution, queue... |
| 15 | Componentes de Software | [`caching-strategies`](skills/components/caching-strategies/SKILL.md) | Decide whether, where and how to cache data so that copies stay safe, boundedly stale and cheap to refresh: private (in-process) vs share... |
| 16 | Componentes de Software | [`feature-flag-toggle-engine`](skills/components/feature-flag-toggle-engine/SKILL.md) | Add, structure and retire feature flags without scattering them through the code: pick the toggle category (release, experiment, ops, per... |
| 17 | Componentes de Software | [`repository-unit-of-work`](skills/components/repository-unit-of-work/SKILL.md) | Decide how the domain loads and saves aggregates and where a transaction starts and ends: one Repository per aggregate root (not per tabl... |
| 18 | Componentes de Software | [`transactional-email-engineering`](skills/components/transactional-email-engineering/SKILL.md) | Engineer an application's outbound email module: RFC 5321/5322 basics and submission, SPF/DKIM/DMARC (DMARC now RFC 9989/9990/9991), mail... |
| 19 | Componentes de Software | [`validator-input-parser`](skills/components/validator-input-parser/SKILL.md) | Turn untrusted input into proven typed values and clean boundary shapes at trust and context boundaries: size limits, decode once, schema... |
| 20 | Princípios & Conceitos Fundamentais | [`error-handling-problem-details`](skills/principles/error-handling-problem-details/SKILL.md) | Design errors as a contract: classify failures as expected (typed Result values) or unexpected (exceptions caught once by a global handle... |
| 21 | Princípios & Conceitos Fundamentais | [`kiss-yagni-aha`](skills/principles/kiss-yagni-aha/SKILL.md) | Decide whether to build, defer, or abstract now at both code and architecture scale: KISS construct ordering, small-scale YAGNI for specu... |
| 22 | Princípios & Conceitos Fundamentais | [`solid-principles`](skills/principles/solid-principles/SKILL.md) | Apply SOLID without ceremony: the no-ceremony test (no IFoo for a single implementation behind no I/O or test seam), Liskov and Interface... |
| 23 | Princípios & Conceitos Fundamentais | [`ssot-and-dry`](skills/principles/ssot-and-dry/SKILL.md) | Decide where one piece of knowledge should live and stop it drifting: DRY as a single authoritative representation (SSOT), the five kinds... |
| 24 | Cloud-Native, Resiliência, Evolução & IA | [`agent-memory`](skills/cloud-native-ai/agent-memory/SKILL.md) | Keep durable, trustworthy memory for coding agents across sessions |
| 25 | Cloud-Native, Resiliência, Evolução & IA | [`agent-rules-authoring`](skills/cloud-native-ai/agent-rules-authoring/SKILL.md) | Authors, structures, and validates project rules (`.agents/rules/*.md`, `AGENTS.md`, `GEMINI.md`) for Google Antigravity IDE and multi-ID... |
| 26 | Cloud-Native, Resiliência, Evolução & IA | [`agentic-rag-architecture`](skills/cloud-native-ai/agentic-rag-architecture/SKILL.md) | Choose and design the smallest AI system that works for retrieval, tool use, or structured-text extraction: a direct call, standard RAG,... |
| 27 | Cloud-Native, Resiliência, Evolução & IA | [`context-and-harness-engineering`](skills/cloud-native-ai/context-and-harness-engineering/SKILL.md) | Owns context engineering, harness engineering, and agent operations: minimal high-signal context per turn, JIT retrieval, compaction, sub... |
| 28 | Cloud-Native, Resiliência, Evolução & IA | [`deep-web-research`](skills/cloud-native-ai/deep-web-research/SKILL.md) | Run a cited, audit-trailed web research pass: decompose the question, collect in capped waves with cheap gather subagents, tier sources a... |
| 29 | Cloud-Native, Resiliência, Evolução & IA | [`flow-engineering`](skills/cloud-native-ai/flow-engineering/SKILL.md) | Designs, selects, and governs AI and software execution flows: procedural (SKILL.md), thinking (Gemini Thinking, Planner-Executor), agen... |
| 30 | Cloud-Native, Resiliência, Evolução & IA | [`mcp-apps`](skills/cloud-native-ai/mcp-apps/SKILL.md) | Build, review or debug an MCP App, an interactive UI attached to an MCP tool, from the public ext-apps specification (SEP-1865): a ui://... |
| 31 | Cloud-Native, Resiliência, Evolução & IA | [`multi-agent-coordination`](skills/cloud-native-ai/multi-agent-coordination/SKILL.md) | Coordinate multiple agents on parallelizable work or multi-voice decisions without losing control: decide whether multi-agent pays off, r... |
| 32 | Cloud-Native, Resiliência, Evolução & IA | [`skill-creation-workflow`](skills/cloud-native-ai/skill-creation-workflow/SKILL.md) | Owns the lifecycle of an Agent Skill (SKILL.md) and agentskills.io spec facts: capture intent and a baseline, run admission, design the f... |
| 33 | Cloud-Native, Resiliência, Evolução & IA | [`text-quality-gate`](skills/cloud-native-ai/text-quality-gate/SKILL.md) | Design a deterministic quality gate for generated text (docs, commit messages, code comments, PR and issue text, chat replies): a script... |
| 34 | Cloud-Native, Resiliência, Evolução & IA | [`twelve-factor-cloud-native`](skills/cloud-native-ai/twelve-factor-cloud-native/SKILL.md) | Design and review cloud-native services across three modes: (1) Twelve-Factor and 15-factor design (env config, stateless processes, buil... |
| 35 | Cloud-Native, Resiliência, Evolução & IA | [`zabbix-diagnostics`](skills/cloud-native-ai/zabbix-diagnostics/SKILL.md) | Find out, read-only through the Zabbix JSON-RPC API, why a monitored source stopped answering: unsupported items grouped by host and erro... |
| 36 | Documentação, Diagramas & Contratos | [`arc42-api-contracts-architecture`](skills/documentation/arc42-api-contracts-architecture/SKILL.md) | Author and review architecture documentation, executable API contracts, decision records, and diagrams: the 12-section arc42 template; Op... |
| 37 | Documentação, Diagramas & Contratos | [`diataxis-documentation-architecture`](skills/documentation/diataxis-documentation-architecture/SKILL.md) | Classify, structure, write, split or audit technical documentation with the Diataxis framework and the explore/exploit writing workflow:... |
| 38 | Documentação, Diagramas & Contratos | [`obsidian-vault-cli`](skills/documentation/obsidian-vault-cli/SKILL.md) | Operate an Obsidian vault safely from an agent: pick Obsidian CLI (running app), direct file edits, or Headless; run preflight (app runni... |
| 39 | Workflow de Engenharia — Matt Pocock Pack | [`ask-matt`](skills/workflow-mattpocock/ask-matt/SKILL.md) | A router that answers which skill or flow of this pack fits the current situation: the main idea-to-ship flow, the on-ramps (triage, bugs... |
| 40 | Workflow de Engenharia — Matt Pocock Pack | [`code-review`](skills/workflow-mattpocock/code-review/SKILL.md) | Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's d... |
| 41 | Workflow de Engenharia — Matt Pocock Pack | [`domain-modeling`](skills/workflow-mattpocock/domain-modeling/SKILL.md) | Build and sharpen a project's domain model |
| 42 | Workflow de Engenharia — Matt Pocock Pack | [`git-guardrails-claude-code`](skills/workflow-mattpocock/git-guardrails-claude-code/SKILL.md) | Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute |
| 43 | Workflow de Engenharia — Matt Pocock Pack | [`grilling`](skills/workflow-mattpocock/grilling/SKILL.md) | Grill the user relentlessly through a frontier-based design tree about a plan, decision, idea, product bet, or workflow loops worth deleg... |
| 44 | Workflow de Engenharia — Matt Pocock Pack | [`handoff`](skills/workflow-mattpocock/handoff/SKILL.md) | Compact the current conversation into a handoff document in the OS temp directory for another agent to pick up, or launch a fresh backgro... |
| 45 | Workflow de Engenharia — Matt Pocock Pack | [`implement`](skills/workflow-mattpocock/implement/SKILL.md) | Implement work from a spec or set of tickets using TDD at pre-agreed seams, layered checks, and two-axis code review; or orchestrate an e... |
| 46 | Workflow de Engenharia — Matt Pocock Pack | [`improve-codebase-architecture`](skills/workflow-mattpocock/improve-codebase-architecture/SKILL.md) | Scans a codebase for deepening opportunities (shallow modules that could become deep ones), presents the candidates as a visual HTML repo... |
| 47 | Workflow de Engenharia — Matt Pocock Pack | [`migrate-to-shoehorn`](skills/workflow-mattpocock/migrate-to-shoehorn/SKILL.md) | Migrates test files from `as` type assertions to @total-typescript/shoehorn (`fromPartial`, `fromAny`, `fromExact`) so tests can pass par... |
| 48 | Workflow de Engenharia — Matt Pocock Pack | [`prototype`](skills/workflow-mattpocock/prototype/SKILL.md) | Build a throwaway prototype to answer a design question |
| 49 | Workflow de Engenharia — Matt Pocock Pack | [`retro`](skills/workflow-mattpocock/retro/SKILL.md) | Conduct a retrospective on a coding session to identify concrete improvements to the coding agent's environment (navigation, automated ch... |
| 50 | Workflow de Engenharia — Matt Pocock Pack | [`scaffold-exercises`](skills/workflow-mattpocock/scaffold-exercises/SKILL.md) | Creates exercise directory structures for AI Hero style course repos (sections, exercises, problem, solution and explainer folders with r... |
| 51 | Workflow de Engenharia — Matt Pocock Pack | [`setup-matt-pocock-skills`](skills/workflow-mattpocock/setup-matt-pocock-skills/SKILL.md) | Configure a repo for the engineering workflow skills: set up its issue tracker, triage label vocabulary, and domain doc layout |
| 52 | Workflow de Engenharia — Matt Pocock Pack | [`setup-pre-commit`](skills/workflow-mattpocock/setup-pre-commit/SKILL.md) | Set up Husky pre-commit hooks with lint-staged (Prettier), type checking, and tests in the current repo |
| 53 | Workflow de Engenharia — Matt Pocock Pack | [`setup-ts-deep-modules`](skills/workflow-mattpocock/setup-ts-deep-modules/SKILL.md) | Wire dependency-cruiser into a TypeScript repo so each package is a deep module, with implementation hidden in subfolders and reachable o... |
| 54 | Workflow de Engenharia — Matt Pocock Pack | [`software-factory`](skills/workflow-mattpocock/software-factory/SKILL.md) | Shared vocabulary for designing a software factory, a system of agents that turns tickets, PRs and schedules into merged code on remote i... |
| 55 | Workflow de Engenharia — Matt Pocock Pack | [`tdd`](skills/workflow-mattpocock/tdd/SKILL.md) | Test-driven development |
| 56 | Workflow de Engenharia — Matt Pocock Pack | [`teach`](skills/workflow-mattpocock/teach/SKILL.md) | Teaches the user a new skill or concept over several sessions, using the current directory as a stateful teaching workspace: MISSION.md,... |
| 57 | Workflow de Engenharia — Matt Pocock Pack | [`to-questionnaire`](skills/workflow-mattpocock/to-questionnaire/SKILL.md) | Turn a decision you can't fully answer into a questionnaire for someone else to fill in |
| 58 | Workflow de Engenharia — Matt Pocock Pack | [`to-spec`](skills/workflow-mattpocock/to-spec/SKILL.md) | Turn the current conversation, plan, or requirements into a structured spec with testing seams and publish it to the project issue tracke... |
| 59 | Workflow de Engenharia — Matt Pocock Pack | [`to-tickets`](skills/workflow-mattpocock/to-tickets/SKILL.md) | Break a plan, spec, or conversation into tracer-bullet vertical-slice tickets, each declaring its blocking edges, published to the config... |
| 60 | Workflow de Engenharia — Matt Pocock Pack | [`triage`](skills/workflow-mattpocock/triage/SKILL.md) | Move issues and external PRs through a state machine of triage roles, categorize, verify, grill if needed, and write agent-ready briefs |
| 61 | Workflow de Engenharia — Matt Pocock Pack | [`wait-what`](skills/workflow-mattpocock/wait-what/SKILL.md) | Stop |
| 62 | Workflow de Engenharia — Matt Pocock Pack | [`wayfinder`](skills/workflow-mattpocock/wayfinder/SKILL.md) | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve t... |
| 63 | Workflow de Engenharia — Matt Pocock Pack | [`wizard`](skills/workflow-mattpocock/wizard/SKILL.md) | Generate an interactive bash wizard that walks a human through steps only they can perform |
| 64 | Fundamentos de Engenharia & Segurança | [`application-performance`](skills/engineering-security/application-performance/SKILL.md) | Make a slow screen, endpoint, job, build, or interaction faster with evidence: define the user-visible journey and target, measure first... |
| 65 | Fundamentos de Engenharia & Segurança | [`artifact-clean-room-playbook`](skills/engineering-security/artifact-clean-room-playbook/SKILL.md) | Study a lawfully obtained artifact you did not build from source (native binary, .NET or JVM assembly, Electron or web bundle, APK or IPA... |
| 66 | Fundamentos de Engenharia & Segurança | [`ci-test-reliability`](skills/engineering-security/ci-test-reliability/SKILL.md) | Make tests pass for the right reasons in CI and structure test suites deliberately: model parallel workers, shards, and shared hosts; all... |
| 67 | Fundamentos de Engenharia & Segurança | [`clean-code-for-agents`](skills/engineering-security/clean-code-for-agents/SKILL.md) | Authoring rules, pre-handoff self-review, simplification audits, and clean-code-for-agents analysis that keep agent-written code lean and... |
| 68 | Fundamentos de Engenharia & Segurança | [`dependency-supply-chain`](skills/engineering-security/dependency-supply-chain/SKILL.md) | Choose, declare, lock, update, defend, and vet dependencies: SemVer 2.0.0 guarantees and limits, ranges vs lockfiles (apps lock, librarie... |
| 69 | Fundamentos de Engenharia & Segurança | [`diagnosing-bugs`](skills/engineering-security/diagnosing-bugs/SKILL.md) | Systematic diagnosis for hard bugs, wrong values, performance regressions, and live incidents: build a tight, deterministic, red-capable... |
| 70 | Fundamentos de Engenharia & Segurança | [`frontend-design-craft`](skills/engineering-security/frontend-design-craft/SKILL.md) | Build, refine, redesign, critique, harden, or audit a UI so it does not look generated and holds up under real users and hostile data |
| 71 | Fundamentos de Engenharia & Segurança | [`fundamentals-audit`](skills/engineering-security/fundamentals-audit/SKILL.md) | Read-only audit of an application, especially an AI-built one, against five engineering fundamentals at once (integration tests, client t... |
| 72 | Fundamentos de Engenharia & Segurança | [`git-commits-and-prs`](skills/engineering-security/git-commits-and-prs/SKILL.md) | Turn a working-tree diff into atomic, reviewable commits, keep shared history safe, and write the pull request that carries them: when to... |
| 73 | Fundamentos de Engenharia & Segurança | [`integration-tests`](skills/engineering-security/integration-tests/SKILL.md) | Put tests on the flows that must not break (signup, login, checkout, payment webhooks, anything touching money, permissions or another us... |
| 74 | Fundamentos de Engenharia & Segurança | [`layered-refactor`](skills/engineering-security/layered-refactor/SKILL.md) | Behavior-preserving split of one oversized file or module that mixes screen code, business rules and data or external-service access (dat... |
| 75 | Fundamentos de Engenharia & Segurança | [`never-trust-the-client`](skills/engineering-security/never-trust-the-client/SKILL.md) | Move decisions that must be trusted from the browser or app to the server, and keep secrets out of what ships to the client: prices, disc... |
| 76 | Fundamentos de Engenharia & Segurança | [`ops-safety`](skills/engineering-security/ops-safety/SKILL.md) | Two operational disciplines for agents |
| 77 | Fundamentos de Engenharia & Segurança | [`playwright-qa-orchestrator`](skills/engineering-security/playwright-qa-orchestrator/SKILL.md) | Run evidence-based browser QA on any web app with Playwright: discover the project, rank risk, plan, write and run only the relevant test... |
| 78 | Fundamentos de Engenharia & Segurança | [`receiving-code-review`](skills/engineering-security/receiving-code-review/SKILL.md) | Handle review comments on your own pull request or patch, as author or agent: read every comment first, restate it, verify its claim agai... |
| 79 | Fundamentos de Engenharia & Segurança | [`security-audit`](skills/engineering-security/security-audit/SKILL.md) | Read-only security review, threat modeling, and vulnerability triage across any stack: audit apps (especially AI-generated or vibe-coded)... |
| 80 | Fundamentos de Engenharia & Segurança | [`verification-loop`](skills/engineering-security/verification-loop/SKILL.md) | Closed-loop verification for agent work: a task is done only when every falsifiable acceptance criterion (AC-1..n) has evidence from a co... |
| 81 | Bancos de Dados & Governança | [`database-audit`](skills/databases/database-audit/SKILL.md) | Read-only audit and router for an application's database across seven areas - exposure (open port, leaked key, tables the public API can... |
| 82 | Bancos de Dados & Governança | [`write-integrity-fix`](skills/databases/write-integrity-fix/SKILL.md) | Fix code whose writes break when something goes wrong or happens twice: half-written rows after a crash midway, negative stock, a coupon... |
| 83 | Diagnósticos de Motores SQL em Produção | [`postgres-diagnostics`](skills/database-diagnostics/postgres-diagnostics/SKILL.md) | Read-only health check for PostgreSQL servers (16, 17 or 18) using 31 ready SELECT scripts per version: uptime and settings, connections... |
| 84 | Diagnósticos de Motores SQL em Produção | [`sql-server-diagnostics`](skills/database-diagnostics/sql-server-diagnostics/SKILL.md) | Diagnose or audit a SQL Server instance in two modes |
| 85 | Diagnósticos de Motores SQL em Produção | [`sqlite-diagnostics`](skills/database-diagnostics/sqlite-diagnostics/SKILL.md) | Read-only health check for a SQLite file using 19 ready SELECT scripts (version, journal mode, size and free space, integrity, foreign ke... |

## Migração v3 → v4 (131 → 83 skills consolidadas)

Consolidação de clusters redundantes de mesmo escopo/categoria (48 skills absorvidas em 26 donos, mantendo todos os conteúdos únicos em `references/mode-*.md` e `references/sources.md`):

| Dono (`v4`) | Skills absorvidas (`v3`) |
|---|---|
| `frontend-design-craft` | `ui-audit` |
| `ci-test-reliability` | `testing-pyramid-and-shapes`, `test-collaboration`, `module-regression` |
| `diagnosing-bugs` | `cross-layer-value-trace`, `incident-handling` |
| `application-performance` | `benchmark-optimization-loop` |
| `security-audit` | `threat-modeling`, `vulnerability-triage` |
| `clean-code-for-agents` | `simplification-audit`, `change-impact` |
| `dependency-supply-chain` | `oss-deep-audit` |
| `clean-architecture` | `hexagonal-architecture`, `layered-n-tier-architecture`, `mvc-architecture` |
| `event-driven-architecture` | `event-sourcing-pattern`, `cqrs-pattern`, `saga-transactional-outbox-pattern` |
| `microservices-architecture` | `serverless-architecture`, `actor-model-space-based-architecture` |
| `architecture-decision-trees-tradeoffs` | `microkernel-plugin-architecture`, `pipes-and-filters-pattern` |
| `vertical-slice-architecture` | `package-by-feature-component`, `repository-root-monorepo-architecture` |
| `bff-pattern` | `micro-frontends-architecture` |
| `defensive-domain-modeling` | `ddd-domain-heuristics-debiasing` |
| `api-design` | `api-gateway-reverse-proxy`, `router-front-controller-routing`, `middleware-interceptor-chain`, `rate-limiter-throttler` |
| `validator-input-parser` | `dto-mapper-anti-corruption-layer` |
| `background-worker-job-scheduler` | `state-machine-workflow-engine` |
| `arc42-api-contracts-architecture` | `adr-architecture`, `c4-model-architecture`, `mermaid` |
| `diataxis-documentation-architecture` | `writing-workflow` |
| `kiss-yagni-aha` | `yagni-evolutionary-architecture` |
| `context-and-harness-engineering` | `prompt-caching-strategy`, `agent-cost-report`, `codebase-automation-recommender`, `agent-config-migration` |
| `multi-agent-coordination` | `council` |
| `agentic-rag-architecture` | `regex-vs-llm-structured-text` |
| `twelve-factor-cloud-native` | `circuit-breaker-retry-telemetry`, `parallel-change-expand-contract` |
| `grilling` | `grill-me`, `grill-with-docs` |
| `implement` | `implement-spec` |

## Migração v2 → v3 (133 skills consolidadas)

Fusões que removem nomes antigos (o conteúdo foi preservado em `references/` da skill nova). Atualize instalações e *prompts* que citam o nome antigo.

| Nome(s) antigo(s) | Skill atual |
|---|---|
| `monolithic-architecture`, `modular-monolith-architecture` | `monolith-architecture` |
| `soa-vs-microservices-architecture` | `microservices-architecture` |
| `screaming-architecture` | `package-by-feature-component` |
| `value-objects-type-invariants` | `defensive-domain-modeling` |
| `pragmatic-solid-and-ssot`, `single-responsibility-cohesion`, `open-closed-principle`, `dependency-inversion-composition-root` | `solid-principles` |
| `agent-skills-context-engineering` | skill-creation-workflow (spec, authoring) · context-and-harness-engineering (contexto) |
| `agent-session-memory`, `memory-hygiene` | `agent-memory` |
| `transaction-fix`, `race-condition-fix`, `idempotency-fix` | `write-integrity-fix` |
| `database-exposure`, `backup-restore-drill`, `database-cost-guard`, `schema-and-constraints`, `migrations-and-environments`, `query-performance` | `database-audit` |
| `sql-server-audit` | `sql-server-diagnostics` |
| `dependency-management-and-versioning`, `software-supply-chain-security` | `dependency-supply-chain` |
| `a11y-audit`, `worst-case-data-ui-check` | `ui-audit` |
| `incident-analyst-brief`, `blameless-postmortem` | `incident-handling` |
| `git-atomic-commits`, `pr-description` | `git-commits-and-prs` |

## Validação e Testes

Execute antes de abrir *pull requests* ou após sincronizar atualizações:

```bash
# 1. Validar frontmatter YAML, links relativos e referências cruzadas das 85 skills e o MANIFEST.sha256 (após editar qualquer arquivo em skills/: python check_skills.py --write-manifest)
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
├── MANIFEST.sha256         # Hashes SHA-256 de todos os arquivos em skills/ (python check_skills.py --write-manifest)
├── package.json            # Empacotamento Node ESM (npx -y github:Kitsune-27295/Dev.-DBs-Skills)
├── .claude-plugin/
│   └── marketplace.json    # Marketplace do Claude Code: um plugin por categoria + dev-dbs-all
├── .gitattributes          # Finais LF garantidos para binários e scripts
├── bin/
│   └── mcp-server.mjs      # Entrada stdio JSON-RPC 2.0 do servidor MCP
├── src/
│   └── mcp-core.mjs        # Catálogo, pesquisa, instalação SHA-256, validação e handlers MCP
├── test/
│   └── mcp-server.test.mjs # Testes automatizados do servidor MCP (node --test)
├── install_skills.py       # Instalador idempotente Python com verificação SHA-256
├── check_skills.py         # Validador estático de frontmatter, links e referências
└── skills/                 # As 85 skills, em skills/<categoria>/<nome>/ (instaladas sempre planas: <nome>/)
    ├── pillars/ (2)
    │   ├── model-effort-routing/
    │   └── skill-orchestrator/
    ├── architecture/ (9)
    │   ├── architecture-decision-trees-tradeoffs/
    │   ├── bff-pattern/
    │   ├── clean-architecture/
    │   ├── codebase-design/
    │   ├── defensive-domain-modeling/
    │   ├── event-driven-architecture/
    │   ├── microservices-architecture/
    │   ├── monolith-architecture/
    │   └── vertical-slice-architecture/
    ├── components/ (8)
    │   ├── api-design/
    │   ├── authn-authz-guard/
    │   ├── background-worker-job-scheduler/
    │   ├── caching-strategies/
    │   ├── feature-flag-toggle-engine/
    │   ├── repository-unit-of-work/
    │   ├── transactional-email-engineering/
    │   └── validator-input-parser/
    ├── principles/ (4)
    │   ├── error-handling-problem-details/
    │   ├── kiss-yagni-aha/
    │   ├── solid-principles/
    │   └── ssot-and-dry/
    ├── cloud-native-ai/ (11)
    │   ├── agent-memory/
    │   ├── agent-rules-authoring/
    │   ├── agentic-rag-architecture/
    │   ├── context-and-harness-engineering/
    │   ├── deep-web-research/
    │   ├── mcp-apps/
    │   ├── multi-agent-coordination/
    │   ├── skill-creation-workflow/
    │   ├── text-quality-gate/
    │   ├── twelve-factor-cloud-native/
    │   └── zabbix-diagnostics/
    ├── documentation/ (3)
    │   ├── arc42-api-contracts-architecture/
    │   ├── diataxis-documentation-architecture/
    │   └── obsidian-vault-cli/
    ├── workflow-mattpocock/ (25)
    │   ├── ask-matt/
    │   ├── code-review/
    │   ├── domain-modeling/
    │   ├── git-guardrails-claude-code/
    │   ├── grilling/
    │   ├── handoff/
    │   ├── implement/
    │   ├── improve-codebase-architecture/
    │   ├── migrate-to-shoehorn/
    │   ├── prototype/
    │   ├── retro/
    │   ├── scaffold-exercises/
    │   ├── setup-matt-pocock-skills/
    │   ├── setup-pre-commit/
    │   ├── setup-ts-deep-modules/
    │   ├── software-factory/
    │   ├── tdd/
    │   ├── teach/
    │   ├── to-questionnaire/
    │   ├── to-spec/
    │   ├── to-tickets/
    │   ├── triage/
    │   ├── wait-what/
    │   ├── wayfinder/
    │   └── wizard/
    ├── engineering-security/ (17)
    │   ├── application-performance/
    │   ├── artifact-clean-room-playbook/
    │   ├── ci-test-reliability/
    │   ├── clean-code-for-agents/
    │   ├── dependency-supply-chain/
    │   ├── diagnosing-bugs/
    │   ├── frontend-design-craft/
    │   ├── fundamentals-audit/
    │   ├── git-commits-and-prs/
    │   ├── integration-tests/
    │   ├── layered-refactor/
    │   ├── never-trust-the-client/
    │   ├── ops-safety/
    │   ├── playwright-qa-orchestrator/
    │   ├── receiving-code-review/
    │   ├── security-audit/
    │   └── verification-loop/
    ├── databases/ (2)
    │   ├── database-audit/
    │   └── write-integrity-fix/
    └── database-diagnostics/ (3)
        ├── postgres-diagnostics/
        ├── sql-server-diagnostics/
        └── sqlite-diagnostics/
```

---

## Ajuda, Manutenção e Contribuição

- **Ajuda e problemas:** consulte [NOTICE.md](NOTICE.md) e o arquivo `references/sources.md` dentro de cada skill para fontes primárias, ou abra um registro em [GitHub Issues](https://github.com/Kitsune-27295/Dev.-DBs-Skills/issues).
- **Manutenção e licença:** mantido por [@Kitsune-27295](https://github.com/Kitsune-27295), distribuído sob licença MIT ([package.json](package.json)) e com atribuições detalhadas em [NOTICE.md](NOTICE.md).
- **Como contribuir:** cada skill fica em `skills/<categoria>/<nome>/` (nome único em todo o pacote; categoria nova exige entrada em [.claude-plugin/marketplace.json](.claude-plugin/marketplace.json)); ao adicionar ou alterar qualquer arquivo em `skills/`, rode `python check_skills.py --write-manifest` para atualizar [MANIFEST.sha256](MANIFEST.sha256), o catálogo acima e a lista `PACK` em [check_skills.py](check_skills.py), validando tudo com `python check_skills.py skills` e `node --test test/mcp-server.test.mjs`.
