# Trigger Evals

Last verified 2026-11-27. Starting points for a description check, not a measured result.

## Should trigger (this skill)
1. "Split the migration across five parallel agents with one lead; they keep colliding on the same files."
2. "My agent team went quiet for ten minutes: everyone is waiting and nothing is done. What do I do?"
3. "Should I spin up a swarm to review this PR from security, performance and test angles, and how do I cap the cost?"
4. "Mark which lanes of this migration can run in parallel, which are sequential and which gated, and how we merge them safely."
5. "I want an unattended loop that keeps fixing test failures overnight; what must exist before I start it?"
6. "Set up a generator agent and a strict evaluator that tests the running app against a rubric for a big feature."

## Near-misses (other skill)
1. "Which model and effort level should the helper use for this log-search subtask?" -> `model-effort-routing`
2. "Should our support assistant be standard RAG, an agent with search tools, or several agents?" -> `agentic-rag-architecture`
3. "Write the end-of-session handoff row so tomorrow's session can continue." -> `agent-memory`

Added 2026-12-02 (folded `chief-of-staff`; not run against a host):
- Should trigger: "Act as my chief of staff: hand every task to fresh background subagents and keep a dated wiki so the next session picks up the thread."
- Near miss: "Write tomorrow's single-use handoff note and update the lessons channel." -> `agent-memory`
