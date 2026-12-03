# Trigger Evals — `flow-engineering`

Added 2026-12-03 (not yet run against a host). Expected skill in brackets.

## Should trigger
1. "Should we build this order-refund AI workflow with LangGraph, Temporal durable execution, or a simple `SKILL.md` procedure?" [`flow-engineering`]
2. "Design a Planner-Executor flow using Gemini Thinking levels so a reasoning model plans once and a fast model executes the batch." [`flow-engineering`]
3. "When should our platform expose `llms.txt` versus an MCP server versus an A2A Agent Card?" [`flow-engineering`]
4. "Audit our agentic workflow for OWASP Excessive Agency, NIST AI RMF gates, and OpenTelemetry `gen_ai.*` trace propagation." [`flow-engineering`]
5. "We need a multi-day human-approval AI workflow with Saga compensations if payment capture fails—how should we architect it with Temporal or CNCF Open Workflow?" [`flow-engineering`]
6. "Where are the official `llms.txt` indices and docs for Google ADK, LangGraph, Temporal AI, MCP, and A2A?" [`flow-engineering`]
7. "Compare Anthropic's Evaluator-Optimizer and Orchestrator-Workers patterns against Antigravity Dynamic Workflows (`parallel()`, `pipeline()`) for our code-migration pipeline." [`flow-engineering`]

## Near misses (belong to neighbors)
1. "Coordinate four parallel coding subagents with disjoint file ownership, an append-only board, and a stall monitor." [`multi-agent-coordination`]
2. "Scaffold a new Agent Skill `SKILL.md`, check frontmatter limits, and run trigger evals." [`skill-creation-workflow`]
3. "Create a `.agents/rules/ts-style.md` glob rule in Antigravity and fix our `Deny > Ask > Allow` permissions." [`agent-rules-authoring`]
4. "Pick which model tier (`flash_lite`, `flash`, `pro`) and reasoning effort to assign to each subagent in this task." [`model-effort-routing`]
5. "Our agent's context window is filling up mid-session and prompt cache hit rates dropped—design compaction and prefix layout." [`context-and-harness-engineering`]
6. "Decide whether our document Q&A feature needs standard hybrid RAG, agentic RAG, or regex extraction." [`agentic-rag-architecture`]
