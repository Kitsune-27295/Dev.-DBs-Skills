# Trigger Evals

Last verified 2026-11-27. Starting points for a description check, not a measured result.

## Should trigger (this skill)
1. "Our support bot answers from one FAQ index. Do we need an agent with retrieval tools or is plain RAG enough?"
2. "Review this design: the agent calls 40 REST endpoints as tools and loops until it likes its answer."
3. "How do I keep users from seeing documents they lack access to in our RAG search, and how do I evaluate retrieval quality?"
4. "Our research subagent starts with no context and its first search misses; how should it iterate before giving up?"

## Near-misses (other skill)
1. "Which model tier and effort should each subagent use, and how do I write the delegation brief?" -> `model-effort-routing`
2. "Split this refactor across four parallel agents with a coordinator and a stall monitor." -> `multi-agent-coordination`
3. "Record the lesson we learned so the next session does not repeat it." -> `agent-memory`

---

## Merged from `regex-vs-llm-structured-text` (2026-12-03)

# Trigger Evals: regex-vs-llm-structured-text

Last verified 2026-12-01. Check the description against these before editing it. Held-out near-misses are marked.

## Should trigger

1. "Extract line items from thousands of supplier invoices, cheaply." -> `regex-vs-llm-structured-text`
2. "Regex or LLM for parsing this exam questions file?" -> `regex-vs-llm-structured-text`
3. "My receipt parser fails on about 5% of files; what now?" -> `regex-vs-llm-structured-text`
4. "How do I decide which extracted items need a model to double-check them?" -> `regex-vs-llm-structured-text`

## Near misses (another skill owns it)

1. "Validate this signup payload and return all errors at once." -> `validator-input-parser`
2. "Should this support bot be plain RAG or an agent?" -> `agentic-rag-architecture`
3. "Which model tier should the extraction step use?" -> `model-effort-routing`
4. (held out) "Write a regex that validates an email address safely." -> `validator-input-parser`
5. (held out) "Chunk and embed these PDFs for search." -> `agentic-rag-architecture`
