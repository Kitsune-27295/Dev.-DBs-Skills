# Industry Standards & LLM-Ready Reference Directory — `flow-engineering`

Curated index of canonical specifications, `llms.txt` endpoints, and engineering guides for designing, implementing, and governing AI and software flows. Consult the relevant section before locking in an architecture or writing integration code.

## 1. Direct LLM Documentation Indices (`llms.txt` & Programmatic Docs)

Read static LLM-optimized documentation indices first when checking current SDK syntax, configuration schemas, or framework idioms without spinning up dynamic tools.

| Ecosystem | Canonical URLs | Consult When |
|---|---|---|
| **Google Antigravity** | Antigravity `llms.txt` (official docs index) | Checking Antigravity IDE/CLI workflow primitives, dynamic workflows, or platform capabilities |
| **Google ADK (Agent Development Kit)** | `https://adk.dev/llms.txt`, `https://adk.dev/llms-full.txt`, `https://github.com/google/adk-docs/blob/main/llms.txt` | Designing multi-agent or stateful workflows with Google ADK; use `llms.txt` for routing and `llms-full.txt` when deep API context is required |
| **LangChain & LangGraph** | `https://docs.langchain.com/`, `https://docs.langchain.com/llms.txt`, `https://docs.langchain.com/use-these-docs` | Checking current LangGraph graph APIs, persistence checkpointers, and programmatic doc navigation rules |
| **Agent Skills** | Agent Skills `llms.txt` (`agentskills.io`) | Verifying portable `SKILL.md` procedural flow boundaries (see `skill-creation-workflow` for spec limits) |

## 2. Agentic & Stateful Graph Flows

Consult when choosing between deterministic composable workflows, cyclical state graphs, and code-driven dynamic subagent orchestration.

| Standard / Guide | Canonical URL / Scope | Consult When |
|---|---|---|
| **Anthropic — Building Effective AI Agents** | Composable patterns: Prompt Chaining, Routing, Parallelization, Orchestrator-Workers, Evaluator-Optimizer | Deciding whether a problem needs a composable workflow vs an autonomous agent loop |
| **LangGraph** | `https://docs.langchain.com/oss/python/langgraph/overview` | Building cyclical stateful graphs, durable thread checkpoints, streaming state updates, and human-in-the-loop (HITL) interrupts |
| **Google Antigravity Dynamic Workflows** | Antigravity Dynamic Workflows (`parallel()`, `pipeline()`) | Orchestrating code-driven fan-out/fan-in and staged subagent pipelines over files, modules, or review angles |
| **AWS Prescriptive Guidance — LLM Workflows** | AWS Prescriptive Guidance for agentic & LLM workflow patterns | Designing cloud-native enterprise LLM workflows with explicit orchestration, guardrails, and AWS service integration |

## 3. Thinking Flows (Reasoning & Planning)

Consult when separating high-ambiguity planning from fast, bounded execution.

| Standard / Pattern | Scope | Consult When |
|---|---|---|
| **Gemini Thinking Levels & Prompting Guide** | Thinking levels (`minimal` to `xhigh`) and Thinking Prompting Guide | Calibrating reasoning depth per flow step—keeping simple routing/extraction at `minimal`/`low` and reserving `high`/`xhigh` for complex planning or root-cause analysis |
| **OpenAI Planner-Executor Pattern** | Reasoning model resolves ambiguity and emits a structured plan; fast model executes bounded steps | Controlling latency and token cost in multi-step flows without sacrificing plan quality |

## 4. Durable, Event & Declarative Flows

Consult when flows span minutes to weeks, survive crashes/restarts, require compensating transactions (Sagas), or need vendor-neutral workflow definitions.

| Standard / Platform | Canonical URLs | Consult When |
|---|---|---|
| **Temporal Durable Execution** | `https://docs.temporal.io/ai`, `https://docs.temporal.io/durable-execution`, `https://docs.temporal.io/workflow-execution` | Building crash-resilient AI agents, long-running HITL approval waits, retryable tool activities, and Saga compensations |
| **CNCF Open Workflow Specification** | `https://github.com/open-workflow-specification/specification` | Defining declarative, vendor-neutral, event- and state-driven workflows portable across execution engines |

## 5. Protocol Flows (Data, Tools & Multi-Agent Interoperability)

Consult when defining clean integration boundaries between static knowledge, live tools/data, and independent agents.

| Protocol | Canonical URLs | Boundary & Consult When |
|---|---|---|
| **Model Context Protocol (MCP)** | `https://github.com/modelcontextprotocol`, `https://modelcontextprotocol.io/specification/2026-07-28` | **Model ↔ Tools/Data:** dynamic tool execution, structured resources, and prompts. Contrast with `llms.txt` (static read-only docs) before building a server |
| **Agent2Agent (A2A) Protocol** | `https://a2a-protocol.org/latest/`, `https://agent2agent.info/docs/`, Google Cloud Agent Registry A2A | **Agent ↔ Agent:** capability discovery via Agent Cards, async task lifecycles, artifact exchange, and cross-team/cross-vendor agent meshes |

## 6. Governance, Observability & Security Flows

Consult before promoting any AI or agentic flow to production, and during security or compliance reviews.

| Standard / Framework | Canonical URLs / Scope | Consult When |
|---|---|---|
| **OpenTelemetry GenAI Agentic Semantic Conventions** | `https://github.com/open-telemetry/semantic-conventions-genai/issues/35`, `https://opentelemetry.io/blog/2026/agent-harness-genai-instrumentation/` | Instrumenting flows with standard `gen_ai.*` spans, attributes, token/latency metrics, and cross-agent trace propagation |
| **NIST AI RMF (GenAI Profile)** | NIST AI Risk Management Framework & Generative AI Profile (`Govern`, `Map`, `Measure`, `Manage`) | Establishing organizational risk governance, evaluation gates, human oversight, and audit trails for AI workflows |
| **OWASP Top 10 for LLM & Agentic Applications** | Excessive Agency, output validation, authorization, execution bounds | Threat-modeling agentic flows, enforcing least-privilege tool permissions, validating untrusted outputs, and bounding loops/spend |
