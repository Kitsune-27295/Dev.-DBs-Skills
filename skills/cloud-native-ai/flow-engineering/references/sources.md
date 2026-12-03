# Sources — `flow-engineering`

Recorded 2026-12-03.

| Source | Retrieved status | What it contributed |
|---|---|---|
| Google Antigravity `llms.txt` & Dynamic Workflows (`parallel()`, `pipeline()`) | User-provided canonical reference (not directly fetched during authoring) | Antigravity documentation index and code-driven dynamic workflow primitives |
| Google ADK (`https://adk.dev/llms.txt`, `https://adk.dev/llms-full.txt`, `https://github.com/google/adk-docs/blob/main/llms.txt`) | User-provided canonical reference (not directly fetched during authoring) | ADK LLM-ready documentation indices and stateful agent framework classification |
| LangChain / LangGraph (`https://docs.langchain.com/`, `/llms.txt`, `https://docs.langchain.com/use-these-docs`, `https://docs.langchain.com/oss/python/langgraph/overview`) | User-provided canonical reference (not directly fetched during authoring) | LangGraph stateful graph, checkpointing, HITL overview, and LLM doc navigation index |
| Agent Skills `llms.txt` | User-provided canonical reference (not directly fetched during authoring) | Procedural `SKILL.md` flow boundary reference |
| Anthropic *Building Effective AI Agents* & AWS Prescriptive Guidance LLM Workflows | User-provided canonical reference (not directly fetched during authoring) | Composable workflow patterns (Prompt Chaining, Routing, Parallelization, Orchestrator-Workers, Evaluator-Optimizer) and enterprise workflow framing |
| Gemini Thinking levels (`minimal`–`xhigh`) & Thinking Prompting Guide; OpenAI Planner-Executor pattern | User-provided canonical reference (not directly fetched during authoring) | Thinking flow calibration and reasoning-planner vs fast-executor separation |
| Temporal Durable Execution (`https://docs.temporal.io/ai`, `https://docs.temporal.io/durable-execution`, `https://docs.temporal.io/workflow-execution`) | User-provided canonical reference (not directly fetched during authoring) | Durable execution, long-running HITL waits, fault tolerance, and Saga compensation pattern |
| CNCF Open Workflow Specification (`https://github.com/open-workflow-specification/specification`) | User-provided canonical reference (not directly fetched during authoring) | Vendor-neutral declarative workflow specification reference |
| Model Context Protocol (`https://github.com/modelcontextprotocol`, `https://modelcontextprotocol.io/specification/2026-07-28`) | User-provided canonical reference (not directly fetched during authoring) | Model↔Tools/Data protocol boundary and contrast with static `llms.txt` |
| A2A Protocol (`https://a2a-protocol.org/latest/`, `https://agent2agent.info/docs/`, Google Cloud Agent Registry A2A) | User-provided canonical reference (not directly fetched during authoring) | Agent↔Agent interoperability, Agent Cards, and task lifecycle boundary |
| OpenTelemetry GenAI Agentic Semantic Conventions (`https://github.com/open-telemetry/semantic-conventions-genai/issues/35`, `https://opentelemetry.io/blog/2026/agent-harness-genai-instrumentation/`) | User-provided canonical reference (not directly fetched during authoring) | `gen_ai.*` spans, agent harness instrumentation, and trace propagation |
| NIST AI RMF (GenAI Profile) & OWASP Top 10 for LLM & Agentic Applications | User-provided canonical reference (not directly fetched during authoring) | Lifecycle risk governance (`Govern`/`Map`/`Measure`/`Manage`) and security controls (Excessive Agency, output validation, authorization, execution bounds) |
| Pack neighbors (`skill-creation-workflow`, `agent-rules-authoring`, `multi-agent-coordination`, `model-effort-routing`, `context-and-harness-engineering`, `agentic-rag-architecture`) | Cross-referenced locally 2026-12-03 | Exact scope boundaries and non-overlapping ownership across the pack |

## Reading limits & claims not adopted
- External URLs listed above were supplied as canonical references and were **not** fetched live during authoring; verify version-specific API signatures, schema fields, and `gen_ai.*` attribute names directly against the linked official docs before writing production code.
- Detailed `SKILL.md` spec limits, model-tier cost tables, and swarm board rules are intentionally omitted here and delegated to their owning pack skills to preserve single-source-of-truth boundaries.
