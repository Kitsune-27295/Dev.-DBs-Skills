# Flow Selection, Patterns & Governance Checklists

Use this reference when comparing candidate flow architectures, designing stateful/durable topologies, or auditing observability and security controls.

## 1. Climbing the Flow Complexity Ladder

Default to the lowest rung that meets your requirements. Move up only when a concrete constraint fails:

1. **Procedural Flow (`SKILL.md`):** single agent, short-lived, human-supervised, idempotent steps. No external state machine needed.
2. **Thinking Flow (Gemini Thinking / Planner-Executor):** problem has high ambiguity or complex trade-offs, but execution steps are straightforward once planned.
   - **Planner:** uses higher thinking budget (`high`/`xhigh` or dedicated reasoning model) to produce a typed plan, acceptance criteria, and edge-case checks.
   - **Executor:** uses a fast model (`minimal`/`low` thinking) to run bounded steps against the plan; escalates back to the planner only on unexpected errors.
3. **Agentic / Stateful Graph Flow (Anthropic Patterns, LangGraph, Google ADK, AWS LLM Workflows):**
   - **Prompt Chaining:** fixed sequence of steps with programmatic gates between calls.
   - **Routing:** classify input and dispatch to specialized prompts/models/tools.
   - **Parallelization:** independent subtasks (sectioning) or multiple perspectives (voting) merged downstream.
   - **Orchestrator-Workers:** dynamic task decomposition when subtasks cannot be predicted statically.
   - **Evaluator-Optimizer:** iterative generate → critique → refine loop with an explicit exit score and max-iteration cap.
   - **Stateful Graph (LangGraph / Google ADK):** add when you need explicit state schemas, cyclical retries, thread checkpoints, and HITL interrupt/resume nodes.
4. **Dynamic Subagent Flow (Antigravity Dynamic Workflows):** use `parallel()` and `pipeline()` when orchestration logic itself is code—fanning out across N independent files, modules, or review lenses and aggregating structured outputs.
5. **Durable / Saga Flow (Temporal / CNCF Open Workflow):** add when execution spans minutes to weeks, must survive process crashes or deploys, waits on external webhooks or human approvals, or spans multiple services requiring compensating actions.
6. **Integration & Mesh Flow (`llms.txt` + MCP + A2A):** add when separating static doc consumption, dynamic tool/data servers, and independent remote agents.

## 2. Durable Execution, Saga & HITL Design Checklist

Apply when building with Temporal, CNCF Open Workflow, or long-running LangGraph checkpoints:

- [ ] **Deterministic workflow boundary:** keep workflow orchestration code deterministic (no direct random/clock/network calls inside workflow replay logic); isolate all I/O and LLM calls inside activities/tasks.
- [ ] **Idempotent activities:** every side-effecting tool or API call carries an idempotency key so retries after network/worker failures never duplicate writes or charges.
- [ ] **Saga compensations:** for multi-step mutations across services, register an explicit compensating action for each committed step and test rollback on mid-flow failure.
- [ ] **Bounded HITL waits:** human-approval interrupts specify an explicit timeout, escalation path, and expiration state (never wait indefinitely without a deadline).
- [ ] **Retry & backoff policy:** distinguish retryable transient errors (429, 503, timeouts) from non-retryable domain/validation errors (400, 403, schema violation).
- [ ] **Declarative portability:** when workflows must run across multiple engines or teams, evaluate CNCF Open Workflow Specification rather than coupling domain flows to one vendor SDK.

## 3. Protocol Boundary Matrix (`llms.txt` vs MCP vs A2A)

| Dimension | `llms.txt` / `llms-full.txt` | MCP (Model Context Protocol) | A2A (Agent2Agent Protocol) |
|---|---|---|---|
| **Direction** | Docs → Model (read-only) | Model ↔ Tools / Data / Prompts | Agent ↔ Agent |
| **Execution** | Static text fetch | Dynamic tool invocation & resource access | Async task delegation, status updates, artifacts |
| **State** | Stateless | Per-call or session-scoped tool server | Task lifecycle (`submitted`, `working`, `input-required`, `completed`, `failed`) |
| **Discovery** | Well-known `/llms.txt` index | Server capability & tool schema listing | Agent Card & registry (e.g., Google Cloud Agent Registry A2A) |
| **Common Mistake** | Building an MCP server just to serve static markdown docs | Using MCP tools to wrap opaque multi-turn peer agents | Exposing raw internal DB queries as an A2A agent instead of an MCP tool |

## 4. Observability Checklist (OpenTelemetry GenAI)

Apply to every non-trivial AI or multi-step flow:

- [ ] **Standard semantic conventions:** emit `gen_ai.*` spans and attributes (provider, model, operation, input/output token counts, finish reason, latency, error type) following OpenTelemetry GenAI Agentic Semantic Conventions.
- [ ] **End-to-end trace propagation:** pass W3C `traceparent` across workflow steps, Temporal activities, MCP tool calls, and A2A remote agent requests.
- [ ] **Step-level attribution:** tag spans with flow name, node/activity ID, agent role, and retry attempt so loops and bottlenecks are immediately visible.
- [ ] **Privacy-safe telemetry:** redact secrets, PII, and raw prompt payloads by default unless explicitly opted in under retention controls.

## 5. Security & Governance Checklist (OWASP & NIST AI RMF)

Apply before shipping any flow with tool access, external inputs, or production side effects:

- [ ] **Least privilege (OWASP Excessive Agency):** grant each node/agent only the minimum read/write tools required for its step; split read-only research agents from write-capable executors.
- [ ] **Server-side authorization:** enforce authn/authz and tenant scoping inside the tool/service boundary on every call—never rely on prompt instructions or model-supplied user IDs.
- [ ] **Strict output validation:** validate model outputs against typed schemas (JSON Schema, Pydantic, Zod) and allowlists before passing them to SQL, shell, HTTP, or workflow branches.
- [ ] **Hard execution bounds:** enforce max turns, max tool calls per run, per-step and total wall-clock timeouts, and token/cost budgets at the runtime/harness level.
- [ ] **Human approval gates:** require explicit HITL approval before irreversible, financial, or externally visible actions.
- [ ] **NIST AI RMF alignment:** document flow scope, known failure modes, offline/online eval thresholds (`Measure`), and incident kill-switches (`Manage`) under the NIST AI RMF GenAI Profile.
