# Dev.-DBs-Skills

Catálogo unificado de **131 Agent Skills** portáteis ([`agentskills.io`](https://agentskills.io)) para **Claude Code**, **Antigravity IDE**, **Codex CLI**, **Cursor**, **VS Code** e **Windsurf**, utilizáveis e instaláveis via **servidor MCP (*stdio*)** ou **CLI Python / `npx skills`**.

---

## O que este projeto faz

Reúne num único pacote verificável **131 skills autocontidas** cobrindo todo o ciclo de engenharia de software e dados:

- **Skills pilares (2):** `skill-orchestrator` + `model-effort-routing` formam o protocolo de início de tarefa: a primeira decide quais instruções e skills se aplicam e em que ordem (incluindo regras comportamentais estilo Karpathy para `CLAUDE.md`/`AGENTS.md`), a segunda decide modelo, esforço e delegação, sempre pela solução mais econômica e eficaz.
- **Arquitetura & Design de Software (23 skills):** estilos arquiteturais (Hexagonal, Clean, Layered, Modular Monolith, Microservices, EDA, CQRS, Event Sourcing, Vertical Slice, BFF, Micro-Frontends, Microkernel, Actor Model/Space-Based), DDD estratégico, SSOT/SOLID pragmático, modelagem defensiva e módulos profundos.
- **Componentes de Software (14 skills):** Router/Front Controller, API Gateway/Reverse Proxy, Middleware, Cache, Background Worker, Rate Limiter, AuthN/AuthZ, Repository/Unit of Work, DTO/Mapper/ACL, Validator, Feature Flags, State Machine, E-mail transacional.
- **Princípios & Conceitos Fundamentais (4 skills):** aprofundamentos de SSOT/DRY, OCP, SRP, DIP/Composition Root, KISS/YAGNI/AHA, Value Objects e Problem Details/Result.
- **Cloud-Native, Resiliência, Evolução & IA (23 skills):** coordenação multiagente, MCP Apps, memória de sessão e higiene de memória, portão de qualidade de texto, relatório de custo de agentes, migração de configuração e diagnóstico Zabbix, orquestração de instruções e skills (CLAUDE.md/AGENTS.md, roteamento), roteamento de modelo e esforço (a opção mais econômica e eficaz), pesquisa profunda na web com citações verificadas, 12/15-Factor, Circuit Breaker/Retry/OpenTelemetry, Expand–Contract zero-downtime, YAGNI evolutivo, pirâmides/troféus de testes, Agentic RAG e Context/Harness Engineering, criação de skills.
- **Documentação, Diagramas & Contratos (5 skills):** ADRs, arc42 + OpenAPI/AsyncAPI, C4 Model, Diátaxis e Mermaid.
- **Workflow de Engenharia — Matt Pocock Pack (29 skills):** triagem, *wayfinder*, retrospectiva, *handoff*, protótipo, modelagem de domínio, guardrails de git, *wizard*, módulos profundos em TS, pre-commit e questionários (12 skills adicionadas do upstream MIT, mais `ask-matt`, `grill-with-docs`, `implement-spec`, `improve-codebase-architecture`, `software-factory`, `teach`, `migrate-to-shoehorn` e `scaffold-exercises` na segunda passada de 2026-12-02; `pr`, `claude-handoff`, `research`, `writing-for-agents`, `chief-of-staff`, `loop-me` e `perfect-docs` foram fundidos em skills vizinhas), fluxo ponta a ponta (`setup-matt-pocock-skills` → `grill-me` / `grilling` → `to-spec` → `to-tickets` → `implement` + `tdd` → `code-review`), com invocação autônoma pelo modelo liberada para execuções completas de ponta a ponta.
- **Fundamentos de Engenharia & Segurança (27 skills):** revisão e descrição de PRs, desempenho de aplicações, auditorias de simplificação, acessibilidade (WCAG), testes confiáveis no CI, ameaças e triagem de vulnerabilidades, verificação em ciclo fechado, segurança operacional e pós-mortem sem culpa, auditoria geral, diagnóstico de bugs por loop de feedback (`diagnosing-bugs`), automação de QA com Playwright (ciclo completo com guardrails anti-batota), padrões de escrita de código limpo para agentes, auditoria somente leitura de repositórios open-source externos, commits atômicos e higiene Git, proteção anti-client-trust, *race conditions*, idempotência, refatoração incremental em camadas, testes de integração com DB real e auditoria de segurança, gestão de dependências e cadeia de suprimentos, estudo *clean-room* de artefactos compilados com auditoria de exposição de releases.
- **Bancos de Dados & Governança (2 skills):** auditoria de SQL Server, auditoria em 7 frentes, exposição e RLS, *backup & restore drill*, controle de custos, transações ACID, *constraints* de esquema, *migrations* e performance (`EXPLAIN ANALYZE`).
- **Diagnósticos de Motores SQL em Produção (3 skills):** 80 scripts só de leitura para PostgreSQL (16–18), SQL Server (2019–2025) e SQLite (3.49–3.53).

## Por que usar este repositório

- **Zero dependências externas em runtime:** tanto o servidor MCP em Node.js ESM ([bin/mcp-server.mjs](bin/mcp-server.mjs)) como os scripts CLI ([install_skills.py](install_skills.py) e [check_skills.py](check_skills.py)) usam exclusivamente bibliotecas padrão.
- **Dupla via de consumo (MCP + instalação local):** carregue instruções sob demanda via *progressive disclosure* (`skill://index.json`, `get_skill`) sem poluir o contexto com as 131 skills de uma vez, ou instale uma seleção exata no workspace/máquina.
- **Integridade verificada por SHA-256 e validação estática:** cada arquivo em `skills/` possui hash registrado em [MANIFEST.sha256](MANIFEST.sha256) e passa por validação de frontmatter, links relativos e referências cruzadas.
- **Portabilidade multi-agente:** o instalador (`install_skills`, `--agent` no Python) conhece `claude`, `antigravity`, `agents`, `codex` (lê `.agents/skills` e `~/.agents/skills`, confirmado na doc do fornecedor), `cursor`, `copilot`, `devin`, `dsh`, `gemini`, `grok`, `hermes`, `kiro`, `opencode`, `qoder`, `rovodev` e `vibe`; um agente desconhecido agora é erro (antes instalava em silêncio em `.claude/skills`). Matriz com o que foi verificado e o que não foi: `skills/cloud-native-ai/agent-config-migration/references/harness-install-matrix.md`.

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
- *"Lista ou pesquisa skills de arquitetura/SQL neste MCP e aplica `hexagonal-architecture`."*
- *"Usa `install_skills` para instalar `grill-me`, `to-spec` e `tdd` neste projeto para o Antigravity/Claude."*

### 2. Instalar via CLI sem servidor MCP

**Script Python incluído ([install_skills.py](install_skills.py)):**

```bash
# Instalar todas as 131 skills no projeto atual (./.claude/skills)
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
npx skills add Kitsune-27295/Dev.-DBs-Skills -g -a claude,antigravity -s 'hexagonal-architecture' --copy -y
```

---

### 3. Instalar como plugin do Claude Code (por categoria)

O repositório é também um *marketplace* do Claude Code ([.claude-plugin/marketplace.json](.claude-plugin/marketplace.json)): cada categoria de `skills/` é um plugin, e `dev-dbs-all` traz todas. As skills de plugin são invocadas com prefixo (`/dev-dbs-architecture:hexagonal-architecture`).

```text
/plugin marketplace add Kitsune-27295/Dev.-DBs-Skills
/plugin install dev-dbs-architecture@dev-dbs-skills
/plugin install dev-dbs-all@dev-dbs-skills
```

## Como o Servidor MCP Funciona

Implementado em [src/mcp-core.mjs](src/mcp-core.mjs) e exposto em [bin/mcp-server.mjs](bin/mcp-server.mjs) (compatível com MCP `2024-11-05`, `2025-03-26` e `2025-06-18`):

| Superfície MCP | Identificadores | O que faz |
|---|---|---|
| **Tools — Descoberta & Uso** | `list_skills`, `search_skills`, `get_skill`, `read_skill_file` | Lista/pesquisa as 131 skills, lê `SKILL.md` sob demanda (com `include_references` opcional) e acede a `references/sources.md`, templates e scripts `.sql` com proteção contra *path traversal*. |
| **Tools — Instalação & Auditoria** | `install_skills`, `check_installed_skills` | Copia 1, várias ou todas (`["*"]`) as skills para `claude`, `antigravity`, `agents`, `codex`, `cursor` ou `target_dir`, verifica hashes SHA-256 em [MANIFEST.sha256](MANIFEST.sha256) e valida links/frontmatter. |
| **Resources** | `skill://index.json`, `skill://{name}/{+path}` | Expõe o catálogo JSON completo e qualquer arquivo interno via URI `skill://`. |
| **Prompts** | Todas as 131 skills em `prompts/list` / `prompts/get` | Permite invocar qualquer skill como *prompt*/*slash* do cliente MCP com argumento opcional `context`. |

---

## Catálogo Completo (131 Skills)

Use o menu **Outline** do GitHub para pular diretamente entre seções, ou pesquise pelo nome exato abaixo.

| # | Categoria | Skill | Descrição (1 linha) |
|---|---|---|---|
| 1 | Arquitetura & Design de Software | [`actor-model-space-based-architecture`](skills/architecture/actor-model-space-based-architecture/SKILL.md) | Sistemas concorrentes/distribuídos stateful com Actor Model (Akka, Orleans, Erlang/OTP) e Space-Based Architecture (In-Memory Data Grids). |
| 2 | Arquitetura & Design de Software | [`architecture-decision-trees-tradeoffs`](skills/architecture/architecture-decision-trees-tradeoffs/SKILL.md) | Árvores de decisão e trade-offs entre estilos arquiteturais (`-ilities`, Architecture Quantum, Katas) e modelos cloud IaaS/PaaS/FaaS. |
| 3 | Arquitetura & Design de Software | [`bff-pattern`](skills/architecture/bff-pattern/SKILL.md) | Edge Backend dedicado por experiência de cliente (Web, Mobile, IoT) alinhado à equipe de frontend e agregando chamadas downstream. |
| 4 | Arquitetura & Design de Software | [`clean-architecture`](skills/architecture/clean-architecture/SKILL.md) | Quatro círculos concêntricos (*Entities*, *Use Cases*, *Interface Adapters*, *Frameworks*) sob a *Dependency Rule* apontando para dentro. |
| 5 | Arquitetura & Design de Software | [`codebase-design`](skills/architecture/codebase-design/SKILL.md) | Vocabulário partilhado de módulos profundos (*Deep Modules*, *Seam*, *Leverage*, *Deletion Test*) e padrão *Design It Twice* para desenho de interfaces. |
| 6 | Arquitetura & Design de Software | [`cqrs-pattern`](skills/architecture/cqrs-pattern/SKILL.md) | Separação entre modelos de escrita (*Commands*) e leitura (*Queries*) com projeções síncronas ou eventuais num *Bounded Context*. |
| 7 | Arquitetura & Design de Software | [`ddd-domain-heuristics-debiasing`](skills/architecture/ddd-domain-heuristics-debiasing/SKILL.md) | Separação entre DDD estratégico e padrões táticos (Khononov), *Core Domain Charts* e checklist de 5 passos contra vieses cognitivos. |
| 8 | Arquitetura & Design de Software | [`defensive-domain-modeling`](skills/architecture/defensive-domain-modeling/SKILL.md) | Modelagem defensiva: *parse, don't validate*, estados ilegais irrepresentáveis, *value objects* e invariantes de tipo (dinheiro, e-mail, estados). |
| 9 | Arquitetura & Design de Software | [`event-driven-architecture`](skills/architecture/event-driven-architecture/SKILL.md) | Produtores, brokers e consumidores via *Pub/Sub* ou *Event Streaming*, distinguindo *Event Notification*, *ECST*, *Event Sourcing* e *CQRS*. |
| 10 | Arquitetura & Design de Software | [`event-sourcing-pattern`](skills/architecture/event-sourcing-pattern/SKILL.md) | Persistência *append-only* de eventos de domínio, *fold* (`decide`/`apply`), concorrência otimista, *snapshots*, *upcasting* e GDPR. |
| 11 | Arquitetura & Design de Software | [`hexagonal-architecture`](skills/architecture/hexagonal-architecture/SKILL.md) | *Ports & Adapters* isolando domínio e casos de uso com *driver/driven ports*, adaptadores substituíveis e *composition root* único. |
| 12 | Arquitetura & Design de Software | [`layered-n-tier-architecture`](skills/architecture/layered-n-tier-architecture/SKILL.md) | Separação de camadas lógicas (*Layers*) e físicas (*Tiers*), comunicação estrita vs. relaxada e prevenção de *layer sinkholes*. |
| 13 | Arquitetura & Design de Software | [`micro-frontends-architecture`](skills/architecture/micro-frontends-architecture/SKILL.md) | Fatias verticais de UI com deploy independente em *runtime* (Module Federation, Web Components, SSI) e isolamento de CSS/estado. |
| 14 | Arquitetura & Design de Software | [`microkernel-plugin-architecture`](skills/architecture/microkernel-plugin-architecture/SKILL.md) | Núcleo mínimo (*Core System*) extensível por plug-ins independentes via contratos versionados, registro e isolamento/sandbox. |
| 15 | Arquitetura & Design de Software | [`microservices-architecture`](skills/architecture/microservices-architecture/SKILL.md) | Microsserviços e comparação SOA/ESB: serviços por capacidade de negócio, dados por serviço, comunicação, migração SOA → microsserviços. |
| 16 | Arquitetura & Design de Software | [`monolith-architecture`](skills/architecture/monolith-architecture/SKILL.md) | Um único *deployable*: monólito simples vs. monólito modular (módulos, fronteiras, schema por módulo), quando manter e quando extrair serviços. |
| 17 | Arquitetura & Design de Software | [`mvc-architecture`](skills/architecture/mvc-architecture/SKILL.md) | *Separated Presentation* e *Humble View*, mantendo regras no *Model*, coordenação fina no *Controller* e projeção passiva na *View*. |
| 18 | Arquitetura & Design de Software | [`package-by-feature-component`](skills/architecture/package-by-feature-component/SKILL.md) | Organização por funcionalidade (*package-by-feature/component*) e arquitetura que "grita" o domínio (*screaming architecture*), com auditoria da estrutura de pastas. |
| 19 | Arquitetura & Design de Software | [`pipes-and-filters-pattern`](skills/architecture/pipes-and-filters-pattern/SKILL.md) | Workflows sequenciais em filtros *stateless* reutilizáveis conectados por *pipes*, com *backpressure*, idempotência e *poison-message routing*. |
| 20 | Arquitetura & Design de Software | [`repository-root-monorepo-architecture`](skills/architecture/repository-root-monorepo-architecture/SKILL.md) | Layout raiz de repositórios, escolha *Monorepo vs. Polyrepo*, convenções Go/TS (`cmd/`, `internal/`, `apps/`, `packages/`) e `CODEOWNERS`. |
| 21 | Arquitetura & Design de Software | [`saga-transactional-outbox-pattern`](skills/architecture/saga-transactional-outbox-pattern/SKILL.md) | Transações distribuídas via *Sagas* (Coreografia vs. Orquestração, *Pivot*, compensação) e *Transactional Outbox* + *Inbox* idempotente. |
| 22 | Arquitetura & Design de Software | [`serverless-architecture`](skills/architecture/serverless-architecture/SKILL.md) | Funções *stateless* (*FaaS*) + serviços geridos (*BaaS*) controlando *cold starts*, *pooling*, idempotência, DLQs e IAM mínimo. |
| 23 | Arquitetura & Design de Software | [`vertical-slice-architecture`](skills/architecture/vertical-slice-architecture/SKILL.md) | Código organizado por fatia de requisição/funcionalidade (*REPR*/MediatR), eliminando camadas pass-through e respeitando o eixo de acoplamento. |
| 24 | Cloud-Native, Resiliência, Evolução & IA | [`agent-config-migration`](skills/cloud-native-ai/agent-config-migration/SKILL.md) | Migra configuração entre agentes de código com plano confirmado, pacote reversível, fontes intocadas e verificação. |
| 25 | Cloud-Native, Resiliência, Evolução & IA | [`agent-cost-report`](skills/cloud-native-ai/agent-cost-report/SKILL.md) | Método mínimo para estimar o custo de sessões de agentes a partir de transcrições, com deduplicação, contabilidade de cache e rótulo ESTIMATED. |
| 26 | Cloud-Native, Resiliência, Evolução & IA | [`agent-memory`](skills/cloud-native-ai/agent-memory/SKILL.md) | Memória durável de agentes: canais com tetos, encerramento de sessão, *handoff* e registro, reancoragem pós-compactação e varredura periódica de notas obsoletas. |
| 27 | Cloud-Native, Resiliência, Evolução & IA | [`agentic-rag-architecture`](skills/cloud-native-ai/agentic-rag-architecture/SKILL.md) | Escolha do nível mínimo de complexidade em sistemas de IA (Direct Call, Workflow, Single/Multi-Agent), *tool contracts* (ACI), RAG híbrido e avaliação. |
| 28 | Cloud-Native, Resiliência, Evolução & IA | [`circuit-breaker-retry-telemetry`](skills/cloud-native-ai/circuit-breaker-retry-telemetry/SKILL.md) | *Circuit Breaker* (*Closed/Open/Half-Open*), *exponential backoff* com *jitter*, *Bulkhead*, *Fallback* e observabilidade unificada OpenTelemetry. |
| 29 | Cloud-Native, Resiliência, Evolução & IA | [`codebase-automation-recommender`](skills/cloud-native-ai/codebase-automation-recommender/SKILL.md) | Lê um repositório (somente leitura) e recomenda hooks, skills, servidores MCP, subagentes e regras de instrução, no máximo 2 por tipo, com evidência, custo em tokens e linha de rejeição; prefere hooks e permissões a prosa; nunca instala nada. |
| 30 | Cloud-Native, Resiliência, Evolução & IA | [`context-and-harness-engineering`](skills/cloud-native-ai/context-and-harness-engineering/SKILL.md) | Engenharia de contexto e *harness*: contexto mínimo de alto sinal por turno, estratégias de longo prazo, cache seguro, economia de definições de ferramenta, guias e sensores. |
| 31 | Cloud-Native, Resiliência, Evolução & IA | [`council`](skills/cloud-native-ai/council/SKILL.md) | Decisão sob ambiguidade testada por vozes independentes: posição própria primeiro, três subagentes (cético, pragmático, crítico) com contexto mínimo e síntese que preserva acordo e desacordo. |
| 32 | Cloud-Native, Resiliência, Evolução & IA | [`deep-web-research`](skills/cloud-native-ai/deep-web-research/SKILL.md) | Pesquisa profunda na web em ondas, com orçamento por modo de profundidade, subagentes paralelos, registro de afirmações, validação de citações, níveis de confiança e contrato de ferramentas com *fallback* (Firecrawl → WebSearch/WebFetch → curl). |
| 33 | Cloud-Native, Resiliência, Evolução & IA | [`mcp-apps`](skills/cloud-native-ai/mcp-apps/SKILL.md) | Constrói MCP Apps (UI interativa para ferramentas MCP) só pela especificação pública: recurso `ui://`, iframe com sandbox e CSP, ponte postMessage, segurança, empacotamento, fallback e status do spec. |
| 34 | Cloud-Native, Resiliência, Evolução & IA | [`model-effort-routing`](skills/pillars/model-effort-routing/SKILL.md) | **Skill-chave de custo/eficácia:** escolhe o tier de modelo e o esforço de raciocínio certos por tarefa (sem modelo caro para tarefa simples nem esforço curto para tarefa crítica), delega a subagentes, escala/faz *fallback* com verificação e busca a solução mais econômica em tokens que resolve o problema (Claude Code, Antigravity e outros). |
| 35 | Cloud-Native, Resiliência, Evolução & IA | [`multi-agent-coordination`](skills/cloud-native-ai/multi-agent-coordination/SKILL.md) | Coordena vários agentes numa tarefa paralelizável: coordenador que só delega e julga, quadro compartilhado, propriedade de arquivos, monitor de travamento, revisão cruzada, regras de merge e limites de custo. |
| 36 | Cloud-Native, Resiliência, Evolução & IA | [`parallel-change-expand-contract`](skills/cloud-native-ai/parallel-change-expand-contract/SKILL.md) | Migrações de esquema e contratos sem *downtime* em produção por meio das três fases discretas: *Expand*, *Transition* e *Contract*. |
| 37 | Cloud-Native, Resiliência, Evolução & IA | [`prompt-caching-strategy`](skills/cloud-native-ai/prompt-caching-strategy/SKILL.md) | Reduzir custo e latência de chamadas LLM repetidas com prefixo estável e reutilizável, lendo a documentação atual do provedor e medindo o ganho em vez de o presumir. |
| 38 | Cloud-Native, Resiliência, Evolução & IA | [`regex-vs-llm-structured-text`](skills/cloud-native-ai/regex-vs-llm-structured-text/SKILL.md) | Pipeline híbrido para extrair estrutura de texto: regras determinísticas primeiro, LLM só para os casos duvidosos, com baseline medido e limiar de confiança. |
| 39 | Cloud-Native, Resiliência, Evolução & IA | [`skill-creation-workflow`](skills/cloud-native-ai/skill-creation-workflow/SKILL.md) | Criar, testar e publicar Agent Skills pelo padrão aberto agentskills.io: spec e limites, *baseline*, descrição e *trigger evals*, validação, empacotamento por host e segurança de skills de terceiros. |
| 40 | Cloud-Native, Resiliência, Evolução & IA | [`skill-orchestrator`](skills/pillars/skill-orchestrator/SKILL.md) | **Pilar (com `model-effort-routing`):** governa arquivos de instrução (`CLAUDE.md`/`AGENTS.md`, regras estilo Karpathy), decide quais skills se aplicam e em que ordem (descoberta barata, processo antes de implementação) e separa o que é conselho do que exige *hooks*/permissões. |
| 41 | Cloud-Native, Resiliência, Evolução & IA | [`testing-pyramid-and-shapes`](skills/cloud-native-ai/testing-pyramid-and-shapes/SKILL.md) | Estratégia de testes automatizados comparando *Test Pyramid*, *Testing Trophy* e *Testing Honeycomb* com rácios, contratos e anti-padrões. |
| 42 | Cloud-Native, Resiliência, Evolução & IA | [`text-quality-gate`](skills/cloud-native-ai/text-quality-gate/SKILL.md) | Desenha um gate determinístico de qualidade para texto gerado (sinais inequívocos × sinais contados, código de saída, hooks). |
| 43 | Cloud-Native, Resiliência, Evolução & IA | [`twelve-factor-cloud-native`](skills/cloud-native-ai/twelve-factor-cloud-native/SKILL.md) | Metodologia 12-Factor e extensões modernas 15-Factor (API-first, telemetria, zero-trust) para cargas portáteis e *stateless* em nuvem/containers. |
| 44 | Cloud-Native, Resiliência, Evolução & IA | [`yagni-evolutionary-architecture`](skills/cloud-native-ai/yagni-evolutionary-architecture/SKILL.md) | Prevenção de *overengineering*: modelo dos 4 custos do YAGNI, *Is Design Dead?*, *Design Stamina Hypothesis* e *Sacrificial Architecture*. |
| 45 | Cloud-Native, Resiliência, Evolução & IA | [`zabbix-diagnostics`](skills/cloud-native-ai/zabbix-diagnostics/SKILL.md) | Diagnóstico somente leitura de um Zabbix pela API JSON-RPC, agrupado por causa, com catálogo de métodos e regras de uso seguro. |
| 46 | Documentação, Diagramas & Contratos | [`adr-architecture`](skills/documentation/adr-architecture/SKILL.md) | Registro imutável de decisões arquiteturais significativas (Nygard, MADR, Y-Statements) com alternativas, trade-offs e *superseding* em Git. |
| 47 | Documentação, Diagramas & Contratos | [`arc42-api-contracts-architecture`](skills/documentation/arc42-api-contracts-architecture/SKILL.md) | Documentação arquitetural nas 12 seções do template *arc42* integrada com contratos *contract-first* em OpenAPI 3.x e AsyncAPI 3.x. |
| 48 | Documentação, Diagramas & Contratos | [`c4-model-architecture`](skills/documentation/c4-model-architecture/SKILL.md) | Diagramação hierárquica C4 (*System Context*, *Container*, *Component*, *Code* + *Deployment/Dynamic*) com checklist de notação e Mermaid/Structurizr. |
| 49 | Documentação, Diagramas & Contratos | [`diataxis-documentation-architecture`](skills/documentation/diataxis-documentation-architecture/SKILL.md) | Organização de documentação técnica nos 4 quadrantes *Diátaxis* (*Tutorials*, *How-to Guides*, *Reference*, *Explanation*) sem contaminação cruzada. |
| 50 | Documentação, Diagramas & Contratos | [`mermaid`](skills/documentation/mermaid/SKILL.md) | Engenharia de diagramas Mermaid como código (*flowchart*, *sequence*, *ER*, *state*, *class*, C4, `architecture-beta`), portabilidade GitHub/ELK e validação via `mmdc`. |
| 51 | Workflow de Engenharia (Matt Pocock) | [`code-review`](skills/workflow-mattpocock/code-review/SKILL.md) | Revisão em sub-agentes frescos em paralelo por dois eixos separados (*Standards* + 12 smells de Fowler + guardrails do pack vs. *Spec*). |
| 52 | Workflow de Engenharia (Matt Pocock) | [`domain-modeling`](skills/workflow-mattpocock/domain-modeling/SKILL.md) | Constrói o modelo de domínio: glossário, terminologia e ADRs no momento da discussão (MIT, Matt Pocock). |
| 53 | Workflow de Engenharia (Matt Pocock) | [`git-guardrails-claude-code`](skills/workflow-mattpocock/git-guardrails-claude-code/SKILL.md) | Hook do Claude Code que bloqueia comandos git perigosos (push, reset --hard, clean), endurecido e com falha fechada (MIT, Matt Pocock). |
| 54 | Workflow de Engenharia (Matt Pocock) | [`grill-me`](skills/workflow-mattpocock/grill-me/SKILL.md) | Ponto de entrada (usuário ou agente) para iniciar uma entrevista exaustiva de árvore de decisão via `grilling`. |
| 55 | Workflow de Engenharia (Matt Pocock) | [`grilling`](skills/workflow-mattpocock/grilling/SKILL.md) | Entrevista implacável por rodadas na fronteira da árvore de decisão (fatos investigados pelo agente em contexto fresco; decisões do usuário). |
| 56 | Workflow de Engenharia (Matt Pocock) | [`handoff`](skills/workflow-mattpocock/handoff/SKILL.md) | Compacta a conversa num documento de passagem para outro agente, com variante opcional para a CLI do Claude Code (MIT, Matt Pocock). |
| 57 | Workflow de Engenharia (Matt Pocock) | [`implement`](skills/workflow-mattpocock/implement/SKILL.md) | Execução guiada de *spec* ou *tickets* aplicando `tdd` em *seams* acordados, modelagem defensiva/segurança e `code-review` antes do commit. |
| 58 | Workflow de Engenharia (Matt Pocock) | [`prototype`](skills/workflow-mattpocock/prototype/SKILL.md) | Cria um protótipo descartável para responder a uma dúvida de lógica ou de UI (MIT, Matt Pocock). |
| 59 | Workflow de Engenharia (Matt Pocock) | [`retro`](skills/workflow-mattpocock/retro/SKILL.md) | Retrospectiva de uma sessão de código com propostas de melhoria do ambiente do agente (MIT, Matt Pocock). |
| 60 | Workflow de Engenharia (Matt Pocock) | [`setup-matt-pocock-skills`](skills/workflow-mattpocock/setup-matt-pocock-skills/SKILL.md) | Configuração inicial por repositório de *issue tracker* (GitHub, GitLab, `.scratch/`), vocabulário de triagem e layout `GLOSSARY.md` / `docs/adr/`. |
| 61 | Workflow de Engenharia (Matt Pocock) | [`setup-pre-commit`](skills/workflow-mattpocock/setup-pre-commit/SKILL.md) | Configura Husky, lint-staged e Prettier com typecheck e testes no pre-commit (MIT, Matt Pocock). |
| 62 | Workflow de Engenharia (Matt Pocock) | [`setup-ts-deep-modules`](skills/workflow-mattpocock/setup-ts-deep-modules/SKILL.md) | Impõe pacotes TypeScript como módulos profundos via dependency-cruiser (MIT, Matt Pocock). |
| 63 | Workflow de Engenharia (Matt Pocock) | [`tdd`](skills/workflow-mattpocock/tdd/SKILL.md) | Ciclo *Red → Green* por fatias verticais em *seams* pré-acordados, anti-padrões (*mocking* interno, testes tautológicos) e vocabulário de `codebase-design`. |
| 64 | Workflow de Engenharia (Matt Pocock) | [`to-questionnaire`](skills/workflow-mattpocock/to-questionnaire/SKILL.md) | Transforma uma decisão que você não resolve sozinho num questionário em Markdown para outra pessoa (MIT, Matt Pocock). |
| 65 | Workflow de Engenharia (Matt Pocock) | [`to-spec`](skills/workflow-mattpocock/to-spec/SKILL.md) | Síntese da conversa atual em especificação estruturada (*Problem*, *Stories*, *Implementation Decisions*, *Testing Seams*, *Out of Scope*) sem re-entrevistar. |
| 66 | Workflow de Engenharia (Matt Pocock) | [`to-tickets`](skills/workflow-mattpocock/to-tickets/SKILL.md) | Decomposição em *tracer-bullet* slices verticais com arestas `Blocked by` explícitas e exceção *expand–contract* para refactors transversais. |
| 67 | Workflow de Engenharia (Matt Pocock) | [`triage`](skills/workflow-mattpocock/triage/SKILL.md) | Move issues e PRs por uma máquina de estados de triagem, verifica, questiona e escreve briefs prontos para agentes (MIT, Matt Pocock). |
| 68 | Workflow de Engenharia (Matt Pocock) | [`wait-what`](skills/workflow-mattpocock/wait-what/SKILL.md) | Pede a re-explicação da última mensagem em linguagem simples e com o glossário do projeto (MIT, Matt Pocock). |
| 69 | Workflow de Engenharia (Matt Pocock) | [`wayfinder`](skills/workflow-mattpocock/wayfinder/SKILL.md) | Planeja trabalho grande como mapa de tickets de decisão no tracker e os resolve um a um (MIT, Matt Pocock). |
| 70 | Workflow de Engenharia (Matt Pocock) | [`wizard`](skills/workflow-mattpocock/wizard/SKILL.md) | Gera um script bash interativo que guia o humano por passos manuais (credenciais, segredos de CI), com confirmações e sem expor valores (MIT, Matt Pocock). |
| 71 | Fundamentos de Engenharia & Segurança | [`application-performance`](skills/engineering-security/application-performance/SKILL.md) | Torna uma aplicação mais rápida com evidência: define a jornada, mede antes, acha o custo dominante, corrige em passos pequenos e mede de novo (backend, navegador e CI). |
| 72 | Fundamentos de Engenharia & Segurança | [`artifact-clean-room-playbook`](skills/engineering-security/artifact-clean-room-playbook/SKILL.md) | Estuda um artefacto obtido legalmente (binário, bundle, APK, firmware, captura): portão de autorização e limites de uso, escada de efeitos (estático primeiro), especificação de comportamento com proveniência por valor, reconstrução clean-room sem cópia e prova de paridade com verificações mensuráveis; inclui auditoria de exposição da própria release e scripts só de leitura. |
| 73 | Fundamentos de Engenharia & Segurança | [`benchmark-optimization-loop`](skills/engineering-security/benchmark-optimization-loop/SKILL.md) | Ciclo de otimização limitado e reprodutível contra uma métrica medida, sem o agente se auto-avaliar: pré-condições fixas, amostras com respostas conhecidas e critérios de paragem. |
| 74 | Fundamentos de Engenharia & Segurança | [`change-impact`](skills/engineering-security/change-impact/SKILL.md) | Provar a superfície de impacto de uma mudança antes de editar e reconciliá-la com o diff real; só leitura, com evidência de dependências reais. |
| 75 | Fundamentos de Engenharia & Segurança | [`ci-test-reliability`](skills/engineering-security/ci-test-reliability/SKILL.md) | Testes confiáveis no CI: topologia de execução, alocação atômica de portas e diretórios, estado global, tempo e rede, esperas por estado, teardown, diferenças Windows/POSIX, retries como diagnóstico, quarentena e correções que só mascaram flakiness. |
| 76 | Fundamentos de Engenharia & Segurança | [`clean-code-for-agents`](skills/engineering-security/clean-code-for-agents/SKILL.md) | Regras de escrita e autorrevisão de código para agentes (simplicidade, nomes, funções, comentários estritamente necessários, código morto), com registro canônico de regras e contramedidas aos vieses dos LLMs. |
| 77 | Fundamentos de Engenharia & Segurança | [`cross-layer-value-trace`](skills/engineering-security/cross-layer-value-trace/SKILL.md) | Rastreia um valor errado, ausente ou desatualizado da fonte de verdade até a tela, salto a salto, com quatro perguntas por salto (valor, ausência, frescor, falha), e entrega o conserto à skill certa. |
| 78 | Fundamentos de Engenharia & Segurança | [`dependency-supply-chain`](skills/engineering-security/dependency-supply-chain/SKILL.md) | Dependências ponta a ponta: SemVer, *lockfiles*, instalação determinística, conflitos e cadeia de suprimentos (SBOM, SLSA, OSV, CI endurecido, licenças). |
| 79 | Fundamentos de Engenharia & Segurança | [`diagnosing-bugs`](skills/engineering-security/diagnosing-bugs/SKILL.md) | Diagnóstico de bugs difíceis e regressões de desempenho: loop de feedback vermelho primeiro, reprodução mínima, hipóteses falsificáveis, instrumentação marcada e teste de regressão no *seam* correto (MIT, Matt Pocock). |
| 80 | Fundamentos de Engenharia & Segurança | [`fundamentals-audit`](skills/engineering-security/fundamentals-audit/SKILL.md) | Auditoria só de leitura dos 5 fundamentos (testes de integração, confiança no cliente, race conditions, idempotência, separação), gerando `AUDIT.md`. |
| 81 | Fundamentos de Engenharia & Segurança | [`git-commits-and-prs`](skills/engineering-security/git-commits-and-prs/SKILL.md) | Commits atômicos (Conventional Commits, histórico seguro, PRs empilhados) e descrição de *pull request* revisável (evidência, risco, rollback, guia ao revisor). |
| 82 | Fundamentos de Engenharia & Segurança | [`incident-handling`](skills/engineering-security/incident-handling/SKILL.md) | Incidente de ponta a ponta: briefing do analista, correção pela liderança e *postmortem* sem culpa com linha do tempo, causa conhecida vs. assumida e ações com dono. |
| 83 | Fundamentos de Engenharia & Segurança | [`integration-tests`](skills/engineering-security/integration-tests/SKILL.md) | Testes de integração de rota contra banco real a partir de frases de comportamento aprovadas e regra de ouro de nunca enfraquecer testes. |
| 84 | Fundamentos de Engenharia & Segurança | [`layered-refactor`](skills/engineering-security/layered-refactor/SKILL.md) | Decomposição incremental de arquivos monolíticos (UI + regras + dados) em camadas separadas com testes de caracterização a cada passo. |
| 85 | Fundamentos de Engenharia & Segurança | [`module-regression`](skills/engineering-security/module-regression/SKILL.md) | Registo de regressão por módulo: consumidores, evidência da dependência e um comando de aceitação executável, com regra de propagação para os módulos a jusante. |
| 86 | Fundamentos de Engenharia & Segurança | [`never-trust-the-client`](skills/engineering-security/never-trust-the-client/SKILL.md) | Migração de regras de negócio, preços, permissões e segredos do cliente para o servidor e revisão de políticas de acesso (RLS). |
| 87 | Fundamentos de Engenharia & Segurança | [`ops-safety`](skills/engineering-security/ops-safety/SKILL.md) | Portão antes de ações destrutivas (cartão de recuperabilidade e "sim" explícito, lembrando que convenção não é *enforcement*) e "meça antes de corrigir" para alertas de lentidão ou travamento. |
| 88 | Fundamentos de Engenharia & Segurança | [`oss-deep-audit`](skills/engineering-security/oss-deep-audit/SKILL.md) | Auditoria *read-only* de repositórios open-source externos antes de adotar/integrar: reconhecimento e saúde, arquitetura e fluxo, dependências e cadeia de suprimentos, separando Observações, Inferências e Lacunas (disciplina REA), com veredito baseado em evidência. |
| 89 | Fundamentos de Engenharia & Segurança | [`playwright-qa-orchestrator`](skills/engineering-security/playwright-qa-orchestrator/SKILL.md) | Ciclo contínuo de QA com Playwright (descoberta, plano, implementação, execução direcionada, análise de falhas e recuperação controlada), com modos Plan/Test/Test & Fix, guardrails anti-batota e adaptadores por stack. |
| 90 | Fundamentos de Engenharia & Segurança | [`receiving-code-review`](skills/engineering-security/receiving-code-review/SKILL.md) | Receber code review como autor: verificar cada comentário no código, sem concordância performática, separar bloqueante de opcional, recusar com evidência, agrupar correções e responder a todas as threads. |
| 91 | Fundamentos de Engenharia & Segurança | [`security-audit`](skills/engineering-security/security-audit/SKILL.md) | Auditoria de segurança só de leitura: isolamento de tenant, autorização client-side, IDOR, segredos no histórico git e XSS. |
| 92 | Fundamentos de Engenharia & Segurança | [`simplification-audit`](skills/engineering-security/simplification-audit/SKILL.md) | Audita o que pode ser removido ou colapsado (APIs, flags, estados, configuração e testes mortos), exigindo prova de que não há consumidores. |
| 93 | Fundamentos de Engenharia & Segurança | [`test-collaboration`](skills/engineering-security/test-collaboration/SKILL.md) | Registo de testes que liga requisitos, regras, riscos e bugs a ids de teste estáveis e evidência executável, com estado por teste e bugs fechados só por teste. |
| 94 | Fundamentos de Engenharia & Segurança | [`threat-modeling`](skills/engineering-security/threat-modeling/SKILL.md) | Modelo de ameaças leve: DFD, fronteiras de confiança, STRIDE/LINDDUN, mitigação, validação e manutenção contínua. |
| 95 | Fundamentos de Engenharia & Segurança | [`ui-audit`](skills/engineering-security/ui-audit/SKILL.md) | Auditoria de tela só-leitura em dois modos: acessibilidade WCAG 2.2 A/AA e dados extremos (strings longas, vazios, RTL, 320 px, zoom 200%), com evidência e cobertura. |
| 96 | Fundamentos de Engenharia & Segurança | [`verification-loop`](skills/engineering-security/verification-loop/SKILL.md) | Verificação em ciclo fechado: critérios `AC-n` falsificáveis, registro de evidência por comando, verificador independente, vias por risco, tetos de tentativas e estados finais (Implemented, Validated, Partially validated, Blocked). |
| 97 | Fundamentos de Engenharia & Segurança | [`vulnerability-triage`](skills/engineering-security/vulnerability-triage/SKILL.md) | Triagem de achados de segurança: reproduzir ou rejeitar, alcançabilidade, CVSS × SSVC × matriz de risco, veredito, roteamento e noções de divulgação. |
| 98 | Bancos de Dados & Governança | [`database-audit`](skills/databases/database-audit/SKILL.md) | Auditoria de BD em 7 áreas, em ordem: exposição, backups, custo, schema e constraints, migrações e ambientes, queries lentas e escolha de engine; gera um DB-AUDIT.md. |
| 99 | Bancos de Dados & Governança | [`write-integrity-fix`](skills/databases/write-integrity-fix/SKILL.md) | Corrige escritas que corrompem dados: transação única, condições de corrida (constraint única, UPDATE atômico, lock de linha) e idempotência (eventos já processados, chaves, assinatura de webhook). |
| 100 | Diagnósticos de Motores SQL | [`postgres-diagnostics`](skills/database-diagnostics/postgres-diagnostics/SKILL.md) | 31 scripts só de leitura para PostgreSQL 16, 17 e 18 (bloat, wraparound, locks, `pg_stat_statements`, WAL, replicação, índices). |
| 101 | Diagnósticos de Motores SQL | [`sql-server-diagnostics`](skills/database-diagnostics/sql-server-diagnostics/SKILL.md) | SQL Server só-leitura: modo A (scripts SELECT por versão 2019/2022/2025) e modo B (auditoria assinada com evidência, severidade e confiança). |
| 102 | Diagnósticos de Motores SQL | [`sqlite-diagnostics`](skills/database-diagnostics/sqlite-diagnostics/SKILL.md) | 19 scripts só de leitura para SQLite 3.49 e 3.53 (`integrity_check`, `foreign_key_check`, tamanho, FKs sem índice, `AUTOINCREMENT`). |
| 103 | Componentes de Software | [`api-design`](skills/components/api-design/SKILL.md) | Desenho e revisão de APIs HTTP REST em produção: nomes de recursos, semântica de métodos, código de estado certo, contrato de paginação/filtros e checklist de revisão com correções. |
| 104 | Componentes de Software | [`api-gateway-reverse-proxy`](skills/components/api-gateway-reverse-proxy/SKILL.md) | Ponto de entrada de borda com semântica de intermediários HTTP (RFC 9110), *offloading* e *aggregation*, e fronteira com o BFF. |
| 105 | Componentes de Software | [`authn-authz-guard`](skills/components/authn-authz-guard/SKILL.md) | Autenticação, sessões, OAuth 2.0 (RFC 6749) e Security BCP (RFC 9700), RBAC/ABAC e decisões de autorização (OWASP). |
| 106 | Componentes de Software | [`background-worker-job-scheduler`](skills/components/background-worker-job-scheduler/SKILL.md) | Jobs em segundo plano, *Competing Consumers*, *Leader Election*, agendamento e execução idempotente. |
| 107 | Componentes de Software | [`caching-strategies`](skills/components/caching-strategies/SKILL.md) | *Cache-Aside*, *write-through/behind*, invalidação, TTL, *cache stampede* e semântica de cache HTTP (RFC 9111/5861). |
| 108 | Componentes de Software | [`dto-mapper-anti-corruption-layer`](skills/components/dto-mapper-anti-corruption-layer/SKILL.md) | *DTO*, *Mapper* e *Anti-Corruption Layer* para formas de dados em fronteiras e tradução entre modelos/contextos. |
| 109 | Componentes de Software | [`feature-flag-toggle-engine`](skills/components/feature-flag-toggle-engine/SKILL.md) | Taxonomia de *feature toggles*, ciclo de vida e dívida, pontos de decisão e API OpenFeature. |
| 110 | Componentes de Software | [`middleware-interceptor-chain`](skills/components/middleware-interceptor-chain/SKILL.md) | *Chain of Responsibility*, filtros de mensagem e ordem do *pipeline* de middleware para preocupações transversais. |
| 111 | Componentes de Software | [`rate-limiter-throttler`](skills/components/rate-limiter-throttler/SKILL.md) | *Throttling* e *rate limiting* (token bucket, janelas, *load shedding*) segundo Azure e Stripe. |
| 112 | Componentes de Software | [`repository-unit-of-work`](skills/components/repository-unit-of-work/SKILL.md) | *Repository* e *Unit of Work*: abstração de persistência, agregados e escopo transacional. |
| 113 | Componentes de Software | [`router-front-controller-routing`](skills/components/router-front-controller-routing/SKILL.md) | Roteamento HTTP, de mensagens e de UI: *Front Controller*, *Content-Based Router*, *Gateway Routing* e History API, separando decisão de destino de preocupações transversais. |
| 114 | Componentes de Software | [`state-machine-workflow-engine`](skills/components/state-machine-workflow-engine/SKILL.md) | Padrão *State*, máquinas de estados finitos e *statecharts* (hierarquia, guardas, ações) com modelagem Stately/XState. |
| 115 | Componentes de Software | [`transactional-email-engineering`](skills/components/transactional-email-engineering/SKILL.md) | Engenharia do módulo de e-mail de saída: SPF/DKIM/DMARC, requisitos dos provedores, supressão de bounces, fila idempotente, HTML acessível com lint e segurança, sem prometer entregabilidade. |
| 116 | Componentes de Software | [`validator-input-parser`](skills/components/validator-input-parser/SKILL.md) | Validação/*parsing* de entrada em fronteiras de confiança (OWASP), *allowlist* e *Notification Pattern* para coletar erros. |
| 117 | Princípios & Conceitos Fundamentais | [`error-handling-problem-details`](skills/principles/error-handling-problem-details/SKILL.md) | Taxonomia de erros, contrato HTTP RFC 9457 (*Problem Details*), *Result*/ROP e tratamento seguro de erros (OWASP). |
| 118 | Princípios & Conceitos Fundamentais | [`kiss-yagni-aha`](skills/principles/kiss-yagni-aha/SKILL.md) | Aprofundamento: KISS, YAGNI, *Rule of Three*, *Wrong Abstraction* e AHA como procedimento de decisão no código. |
| 119 | Princípios & Conceitos Fundamentais | [`solid-principles`](skills/principles/solid-principles/SKILL.md) | SOLID pragmático num só lugar: SRP/coesão, aberto-fechado (Strategy), inversão de dependência e composition root, com visão geral e quando NÃO aplicar. |
| 120 | Princípios & Conceitos Fundamentais | [`ssot-and-dry`](skills/principles/ssot-and-dry/SKILL.md) | Aprofundamento: DRY como conhecimento único (SSOT), duplicação inadvertida/imposta e limites por *Bounded Context*. |
| 121 | Fundamentos de Engenharia & Segurança | [`frontend-design-craft`](skills/engineering-security/frontend-design-craft/SKILL.md) | Método para construir ou refinar UI que não parece gerada: modo (Persuade/Operate/Read/Experience), brief manda, piso de 24 regras verificáveis, direção antes do código, varredura com evidência e critique/polish. Síntese original de Hallmark e Impeccable. |
| 122 | Documentação, Diagramas & Contratos | [`obsidian-vault-cli`](skills/documentation/obsidian-vault-cli/SKILL.md) | Operar um vault Obsidian com segurança: CLI vs edição direta vs Headless, pré-checagem (app aberto, vault, arquivo explícito), níveis de risco, verificação pós-escrita e disciplina multiagente. |
| 123 | Workflow de Engenharia (Matt Pocock) | [`ask-matt`](skills/workflow-mattpocock/ask-matt/SKILL.md) | Roteador só do usuário: qual skill ou fluxo do pack Matt Pocock serve a situação, com as fronteiras entre fases. |
| 124 | Workflow de Engenharia (Matt Pocock) | [`grill-with-docs`](skills/workflow-mattpocock/grill-with-docs/SKILL.md) | Entrevista implacável (`grilling`) que também grava glossário e ADRs à medida que decide. |
| 125 | Workflow de Engenharia (Matt Pocock) | [`implement-spec`](skills/workflow-mattpocock/implement-spec/SKILL.md) | Implementa em código o resultado de `to-spec` e `to-tickets`, ticket a ticket. |
| 126 | Workflow de Engenharia (Matt Pocock) | [`improve-codebase-architecture`](skills/workflow-mattpocock/improve-codebase-architecture/SKILL.md) | Varre o código atrás de oportunidades de aprofundar módulos, apresenta relatório HTML e conduz uma entrevista sobre a escolhida. |
| 127 | Workflow de Engenharia (Matt Pocock) | [`migrate-to-shoehorn`](skills/workflow-mattpocock/migrate-to-shoehorn/SKILL.md) | Migra testes de asserções `as` para `@total-typescript/shoehorn`. |
| 128 | Workflow de Engenharia (Matt Pocock) | [`scaffold-exercises`](skills/workflow-mattpocock/scaffold-exercises/SKILL.md) | Cria estrutura de exercícios (seções, problemas, soluções, explicações) que passa no lint. |
| 129 | Workflow de Engenharia (Matt Pocock) | [`software-factory`](skills/workflow-mattpocock/software-factory/SKILL.md) | Linguagem comum para projetar uma fábrica de software: tarefas que ela roda e serviços em que se pluga. |
| 130 | Workflow de Engenharia (Matt Pocock) | [`teach`](skills/workflow-mattpocock/teach/SKILL.md) | Ensina uma habilidade ou conceito ao longo de várias sessões, com missão, glossário, recursos e registro de aprendizagem. |
| 131 | Documentação, Diagramas & Contratos | [`writing-workflow`](skills/documentation/writing-workflow/SKILL.md) | Escrever um artigo em dois movimentos (explorar, depois explorar a fundo): fragmentos, forma por parágrafo e jornada de batidas. |

---

> **Referências aprofundadas:** cada skill traz, além de `references/sources.md`, arquivos `references/*.md` com análise detalhada das fontes (lidas em 2026-11-23); páginas não lidas estão sinalizadas nos próprios arquivos.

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
# 1. Validar frontmatter YAML, links relativos e referências cruzadas das 131 skills e o MANIFEST.sha256 (após editar qualquer arquivo em skills/: python check_skills.py --write-manifest)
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
└── skills/                 # As 131 skills, em skills/<categoria>/<nome>/ (instaladas sempre planas: <nome>/)
    ├── pillars/ (2)
    │   ├── model-effort-routing/
    │   └── skill-orchestrator/
    ├── architecture/ (23)
    │   ├── actor-model-space-based-architecture/
    │   ├── architecture-decision-trees-tradeoffs/
    │   ├── bff-pattern/
    │   ├── clean-architecture/
    │   ├── codebase-design/
    │   ├── cqrs-pattern/
    │   ├── ddd-domain-heuristics-debiasing/
    │   ├── defensive-domain-modeling/
    │   ├── event-driven-architecture/
    │   ├── event-sourcing-pattern/
    │   ├── hexagonal-architecture/
    │   ├── layered-n-tier-architecture/
    │   ├── micro-frontends-architecture/
    │   ├── microkernel-plugin-architecture/
    │   ├── microservices-architecture/
    │   ├── monolith-architecture/
    │   ├── mvc-architecture/
    │   ├── package-by-feature-component/
    │   ├── pipes-and-filters-pattern/
    │   ├── repository-root-monorepo-architecture/
    │   ├── saga-transactional-outbox-pattern/
    │   ├── serverless-architecture/
    │   └── vertical-slice-architecture/
    ├── components/ (14)
    │   ├── api-design/
    │   ├── api-gateway-reverse-proxy/
    │   ├── authn-authz-guard/
    │   ├── background-worker-job-scheduler/
    │   ├── caching-strategies/
    │   ├── dto-mapper-anti-corruption-layer/
    │   ├── feature-flag-toggle-engine/
    │   ├── middleware-interceptor-chain/
    │   ├── rate-limiter-throttler/
    │   ├── repository-unit-of-work/
    │   ├── router-front-controller-routing/
    │   ├── state-machine-workflow-engine/
    │   ├── transactional-email-engineering/
    │   └── validator-input-parser/
    ├── principles/ (4)
    │   ├── error-handling-problem-details/
    │   ├── kiss-yagni-aha/
    │   ├── solid-principles/
    │   └── ssot-and-dry/
    ├── cloud-native-ai/ (20)
    │   ├── agent-config-migration/
    │   ├── agent-cost-report/
    │   ├── agent-memory/
    │   ├── agentic-rag-architecture/
    │   ├── circuit-breaker-retry-telemetry/
    │   ├── codebase-automation-recommender/
    │   ├── context-and-harness-engineering/
    │   ├── council/
    │   ├── deep-web-research/
    │   ├── mcp-apps/
    │   ├── multi-agent-coordination/
    │   ├── parallel-change-expand-contract/
    │   ├── prompt-caching-strategy/
    │   ├── regex-vs-llm-structured-text/
    │   ├── skill-creation-workflow/
    │   ├── testing-pyramid-and-shapes/
    │   ├── text-quality-gate/
    │   ├── twelve-factor-cloud-native/
    │   ├── yagni-evolutionary-architecture/
    │   └── zabbix-diagnostics/
    ├── documentation/ (5)
    │   ├── adr-architecture/
    │   ├── arc42-api-contracts-architecture/
    │   ├── c4-model-architecture/
    │   ├── diataxis-documentation-architecture/
    │   └── mermaid/
    ├── workflow-mattpocock/ (20)
    │   ├── code-review/
    │   ├── domain-modeling/
    │   ├── git-guardrails-claude-code/
    │   ├── grill-me/
    │   ├── grilling/
    │   ├── handoff/
    │   ├── implement/
    │   ├── prototype/
    │   ├── retro/
    │   ├── setup-matt-pocock-skills/
    │   ├── setup-pre-commit/
    │   ├── setup-ts-deep-modules/
    │   ├── tdd/
    │   ├── to-questionnaire/
    │   ├── to-spec/
    │   ├── to-tickets/
    │   ├── triage/
    │   ├── wait-what/
    │   ├── wayfinder/
    │   └── wizard/
    ├── engineering-security/ (27)
    │   ├── application-performance/
    │   ├── artifact-clean-room-playbook/
    │   ├── benchmark-optimization-loop/
    │   ├── change-impact/
    │   ├── ci-test-reliability/
    │   ├── clean-code-for-agents/
    │   ├── cross-layer-value-trace/
    │   ├── dependency-supply-chain/
    │   ├── diagnosing-bugs/
    │   ├── fundamentals-audit/
    │   ├── git-commits-and-prs/
    │   ├── incident-handling/
    │   ├── integration-tests/
    │   ├── layered-refactor/
    │   ├── module-regression/
    │   ├── never-trust-the-client/
    │   ├── ops-safety/
    │   ├── oss-deep-audit/
    │   ├── playwright-qa-orchestrator/
    │   ├── receiving-code-review/
    │   ├── security-audit/
    │   ├── simplification-audit/
    │   ├── test-collaboration/
    │   ├── threat-modeling/
    │   ├── ui-audit/
    │   ├── verification-loop/
    │   └── vulnerability-triage/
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
