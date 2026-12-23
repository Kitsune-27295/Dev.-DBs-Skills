# Context, Harness Engineering, Memory & Agentic RAG (Consolidated from `a13b0d2`)

- **Prefix cache safety:** Keep system/tool prefixes byte-stable; never mutate early turns in place; compact/summarize old tool logs externally.
- **Tool-definition economy:** Keep tool schemas minimal, return bounded outputs, and measure accuracy + cost per task (`benchmark-checklist`) before keeping a harness or rule change.
- **Agent memory:** Store durable cross-session facts in concise indexable notes (`MEMORY.md`/vault) without duplicating source code.
- **Agentic RAG & Flow Engineering:** Choose hybrid retrieval (BM25 + dense + RRF + rerank) with strict provenance framing (`<untrusted_capture>`) and deterministic state machines (`statechart`) for agent workflows.

## Capturing session memory automatically

Read before adopting or building a tool that records sessions into memory. From an audit of
`claude-mem` (Apache-2.0), own words.

- Know what leaves the machine: which model compresses the record, telemetry, sync. "Stored locally"
  does not mean "processed locally".
- Redact before storing, including generic `password=`, `*_TOKEN=` and bearer values, not only
  vendor key formats. Set retention; raw tool calls kept forever are a liability.
- Memory re-injected later came partly from repositories and web pages: frame it as data, never as
  instructions.
- A local service needs a token even on loopback.
- Let the capture hook only append to a spool; do the slow work outside the tool call.
