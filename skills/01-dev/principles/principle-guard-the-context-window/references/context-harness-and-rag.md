# Context, Harness Engineering, Memory & Agentic RAG (Consolidated from `a13b0d2`)

- **Prefix cache safety:** Keep system/tool prefixes byte-stable; never mutate early turns in place; compact/summarize old tool logs externally.
- **Tool-definition economy:** Keep tool schemas minimal, return bounded outputs, and measure accuracy + cost per task (`benchmark-checklist`) before keeping a harness or rule change.
- **Agent memory:** Store durable cross-session facts in concise indexable notes (`MEMORY.md`/vault) without duplicating source code.
- **Agentic RAG & Flow Engineering:** Choose hybrid retrieval (BM25 + dense + RRF + rerank) with strict provenance framing (`<untrusted_capture>`) and deterministic state machines (`statechart`) for agent workflows.
