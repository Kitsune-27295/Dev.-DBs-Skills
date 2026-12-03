---
name: flow-engineering
description: "Designs, selects, and governs AI and software execution flows: procedural (SKILL.md), thinking (Gemini Thinking, Planner-Executor), agentic/stateful graphs (Anthropic patterns, LangGraph, Google ADK, Antigravity Dynamic Workflows, AWS LLM Workflows), durable/Saga and declarative flows (Temporal, CNCF Open Workflow), protocol flows (llms.txt, MCP, A2A), and governance/observability (OpenTelemetry gen_ai.*, NIST AI RMF, OWASP LLM/Agentic). Not for running a parallel swarm or council (use multi-agent-coordination), authoring skills (use skill-creation-workflow), writing .agents/rules files (use agent-rules-authoring), picking model tiers or delegation briefs (use model-effort-routing), or context compaction and caching (use context-and-harness-engineering). Use when selecting, designing, or auditing an AI/software workflow, stateful graph, durable Saga, HITL approval loop, MCP vs A2A vs llms.txt boundary, or agentic telemetry and security controls."
---

# Flow Engineering

One idea: **pick the simplest execution flow that satisfies your durability, branching, latency, and governance constraints, separate reasoning from execution, keep protocol boundaries clean (`llms.txt` vs MCP vs A2A), and instrument and bound every hop before shipping.**

> **Scope boundary:** Swarm/council execution protocol: `multi-agent-coordination`. Authoring and validating `SKILL.md` files: `skill-creation-workflow`. Passive `.agents/rules/*.md` files and `Deny > Ask > Allow` permissions: `agent-rules-authoring`. Model tier, reasoning effort numbers, and delegation briefs: `model-effort-routing`. Context compaction, prompt caching, and harness sensors: `context-and-harness-engineering`. Retrieval/extraction rung selection (direct call vs RAG vs agentic RAG): `agentic-rag-architecture`.

## 1. Classify the problem and pick the flow class

Start at the lowest complexity rung that meets your durability, branching, and human-in-the-loop (HITL) requirements. Climb only when a concrete failure mode demands it.

| Flow Class | Core Mechanism & Standards | Best For | Avoid When |
|---|---|---|---|
| **Procedural Flow** | `SKILL.md` on-demand procedure | Repeatable, low-risk, single-agent coding or ops checklists | Work requires durable retries, strict branching state, or side effects that must not repeat |
| **Thinking Flow** | Gemini Thinking (`minimal`–`xhigh`), OpenAI Planner-Executor | High-ambiguity reasoning, planning before fast bulk execution | Deterministic ETL or low-latency routing where extended thinking adds pure cost |
| **Stateful Graph Flow** | LangGraph, Google ADK, Anthropic patterns, AWS LLM Workflows | Cyclical tool loops, explicit state transitions, HITL interrupts/checkpoints | Simple linear prompts (overkill) or multi-day crash-resilient Sagas (use Durable Flow) |
| **Dynamic Subagent Flow** | Antigravity Dynamic Workflows (`parallel()`, `pipeline()`) | Fan-out/fan-in across independent files, modules, or review angles in code | Single delegated task (use one subagent) or cross-organization service orchestration |
| **Durable / Saga Flow** | Temporal Durable Execution, CNCF Open Workflow Spec | Long-running, fault-tolerant, human-approval, or compensating Saga workflows | Sub-second stateless request/response paths |
| **Integration & Mesh Flow** | `llms.txt` (static docs), MCP (Model↔Tools/Data), A2A (Agent↔Agent) | Connecting models to live tools/data and delegating across independent agents | Internal function calls inside one process |

Deep selection criteria, trade-offs, and pattern breakdowns: [references/flow-selection-and-patterns.md](references/flow-selection-and-patterns.md) (read when comparing candidate flow architectures or designing Saga, HITL, or Planner-Executor topologies).

## 2. Design the execution topology

1. **Prefer deterministic workflows over open-ended agent loops:** use Anthropic's five composable patterns (Prompt Chaining, Routing, Parallelization, Orchestrator-Workers, Evaluator-Optimizer) before granting unconstrained autonomy.
2. **Split Thinking from Execution:** use a reasoning model (or higher Gemini Thinking level, `minimal` to `xhigh`) to resolve ambiguity, produce a verified plan, or grade outputs; hand bounded, repetitive execution to a faster, cheaper executor model.
3. **Make state and recovery explicit:**
   - Short-lived cyclical loops with HITL pauses: use a stateful graph with checkpoints and explicit interrupt/resume nodes (e.g., LangGraph, Google ADK).
   - Long-running, crash-sensitive, or multi-service transactions: use durable execution (Temporal) with deterministic workflow code, idempotent activities, explicit timeouts, and Saga compensation handlers—or declare portable specs with CNCF Open Workflow.
4. **Use code-driven fan-out for batch agent work:** when orchestration logic itself is code (fan-out over N items, staged pipelines, aggregation), use Dynamic Workflows (`parallel()`, `pipeline()`) rather than manual prompt chaining.

## 3. Separate protocol boundaries cleanly

Never conflate static documentation, tool execution, and cross-agent delegation:

- **`llms.txt` / `llms-full.txt` (Static Read):** point agents to curated LLM-ready documentation indices (Antigravity, Google ADK, LangChain/LangGraph, Agent Skills) for zero-side-effect specification and API lookup.
- **MCP (Model ↔ Tools / Data):** use Model Context Protocol for dynamic tool invocation, structured resource reads, and prompt templates exposed to a model host.
- **A2A Protocol (Agent ↔ Agent):** use Agent2Agent (Agent Cards, task lifecycle, artifact exchange, Google Cloud Agent Registry A2A) when independent opaque agents must discover, delegate to, and collaborate with each other across trust or service boundaries.

Curated canonical URLs and consultation triggers for every standard: [references/industry-standards.md](references/industry-standards.md) (read when looking up official `llms.txt` indices, protocol specs, durable execution docs, or governance standards).

## 4. Instrument, bound, and govern every flow

A flow is not production-ready until its execution is observable and its blast radius is bounded:

1. **Observability (OpenTelemetry GenAI):** propagate trace context across every workflow step, tool call, and subagent hop using OpenTelemetry GenAI semantic conventions (`gen_ai.*` spans for agent invocations, tool execution, token usage, and latency).
2. **Risk & Lifecycle Governance (NIST AI RMF):** apply the NIST AI RMF GenAI Profile across `Govern`, `Map`, `Measure`, and `Manage`—document intended scope, failure modes, evaluation gates, and human oversight checkpoints before rollout.
3. **Security Controls (OWASP LLM & Agentic Top 10):** enforce least-privilege tool scopes against **Excessive Agency**, validate and sanitize all model outputs before downstream execution, authorize every side effect on the server side (never trust model-supplied arguments), and set hard execution bounds (max turns, max tool calls, timeouts, spend/token caps).

Detailed OTel, NIST, and OWASP verification checklists: [references/flow-selection-and-patterns.md](references/flow-selection-and-patterns.md) (read before promoting a flow to production or during an architecture/security audit).

## Gotchas

- **Using an agent loop where a deterministic flow suffices:** open-ended loops multiply latency, token burn, and non-determinism; default to Prompt Chaining, Routing, or pure code first.
- **Conflating `llms.txt`, MCP, and A2A:** wrapping static docs as an MCP write tool wastes context and invites misuse; using MCP to orchestrate peer autonomous agents breaks task lifecycle and capability discovery (use A2A).
- **Running multi-hour or approval-gated flows in-memory:** process restarts drop state and duplicate non-idempotent side effects; move long-running or compensating flows to durable execution (Temporal) with idempotent activities.
- **One expensive reasoning model for everything:** running `xhigh` thinking on every extraction or formatting step destroys latency and budget; apply Planner-Executor separation.
- **Unbounded agency and blind trust in model outputs:** omitting max-step caps, schema/output validation, or server-side authorization turns prompt injection into direct production impact (OWASP Excessive Agency).
- **Broken telemetry across async or A2A boundaries:** failing to propagate W3C trace context and `gen_ai.*` attributes across workflow activities or remote agents leaves blind spots during incident triage.

## Quick Decision Checklist

- [ ] Is the selected flow class the simplest rung that satisfies durability, branching, and HITL needs?
- [ ] Are high-ambiguity planning/reasoning steps separated from fast, bounded execution steps?
- [ ] Are long-running, crash-sensitive, or multi-service flows backed by durable execution, idempotent activities, and Saga compensations?
- [ ] Are `llms.txt` (static docs), MCP (Model↔Tools/Data), and A2A (Agent↔Agent) boundaries kept cleanly separated?
- [ ] Does every hop emit OpenTelemetry `gen_ai.*` spans with propagated trace context?
- [ ] Are OWASP Excessive Agency controls (least-privilege tools, output validation, server-side authz, step/timeout/budget caps) and NIST AI RMF gates enforced?

## Deep references

- [references/industry-standards.md](references/industry-standards.md) — read when looking up canonical `llms.txt` indices, framework docs, Temporal/CNCF specs, MCP/A2A URLs, or OTel/NIST/OWASP standards and when to consult each.
- [references/flow-selection-and-patterns.md](references/flow-selection-and-patterns.md) — read when comparing flow patterns, designing Planner-Executor or LangGraph HITL topologies, implementing Temporal Sagas, or running OTel/NIST/OWASP governance checklists.
- [references/trigger-evals.md](references/trigger-evals.md) — read when tuning or testing this skill's trigger description against neighbor skills.
- [references/sources.md](references/sources.md) — read when checking provenance, retrieval statuses, and pack cross-references.
