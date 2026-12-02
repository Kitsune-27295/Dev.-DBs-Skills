# Domain: AI, LLM and agent targets

Last verified 2026-12-02. Condensed from the MIT-licensed Cloudflare security-audit skill (AI-AND-LLM.md); attribution in [sources.md](sources.md). Companion to [attack-classes-catalog.md](attack-classes-catalog.md); the candidate gate and verdict states are in [full-audit-protocol.md](full-audit-protocol.md). For the cheap review of an agent's hooks, tool servers and permission files, see [agent-surfaces-and-code-level-validation.md](agent-surfaces-and-code-level-validation.md).

#### When to read this file

A language model takes part in a trust-sensitive decision: chatbots and assistants, RAG, persistent agent memory, agent or tool-calling loops, MCP servers and clients, code that builds prompts from untrusted input, or code that consumes model output and acts on it. The data flow that matters is untrusted content, to model or memory, to capability, authority or sink. Transport, access control, query construction, filesystem use and rendering stay ordinary boundaries; this file covers the model-specific delegation layer. Split large targets by retrieval, memory, tool dispatch, MCP and output handling.

## Core discipline (put in every agent prompt for this domain)

- Prompt injection alone is not a finding. Require a code-level boundary failure: content reaches another principal's context, invokes authority the requester lacks, discloses data they cannot read, or drives a sink they cannot reach directly.
- Model output, memory, tool descriptions and MCP responses are untrusted input. Point to the code that grants authority, trusts output, writes durable state or feeds a sink.
- A guardrail prompt is not a security boundary. Count only deterministic checks, resource-scoped authorization, isolation, binding and constrained credentials.
- State attacker, affected principal, effective execution identity, resource, exact action, authority used and observable impact. An intentional direct request to use the requester's own authority is not a delegation defect because a model executes it.
- Authorization and action binding are separate controls. Attacker-controlled content that causes an action under an affected principal's valid authority is an action-binding failure when that principal did not intentionally request or approve the exact action.
- `confirmed` only after source plus bounded local validation establish boundary and result; `needs_validation` when a provider, deployment, model, renderer or identity behavior cannot be observed locally.

## Context, retrieval and memory classes

**Indirect injection through retrieved or ingested content**
An attacker writes a RAG document, indexed page, file, email, issue body, tool response or metadata that enters a different principal's context. Trace who can write each source, how retrieval scopes it, whose session consumes it and what capability is enabled there. Check isolation, resource authorization and binding to the consumer's intent separately. The defect is a missing deterministic control, not persuasive text.

**Cross-session or cross-tenant context bleed**
History, embeddings, retrieval results or prompt caches keyed too broadly. Verify tenant and ACL filters in the query itself and in every cache key; a tenant field on an object is not enforcement if an alternate query, shared cache or batch path omits it.

**Persistent memory poisoning**
Attacker content or model summaries written into memory that later shapes another task, user or privileged session. Review who may create, update, merge and delete memory, its provenance and tenant scope, whether low-trust observations become durable instructions or facts, and whether retrieval separates user preferences from tool policy. Memory a user saved intentionally and uses only for that user's allowed requests is not cross-boundary.

**Prompt role and provenance confusion**
Prompt assembly lets untrusted text impersonate a system message, prior turn, tool result, policy or memory record. Look for string concatenation, untyped history, caller-controlled role fields and serialization round trips that lose source labels. Confirm the forged provenance changes a deterministic trust decision or reaches a real capability.

## Tool and action classes

**Tool-argument injection into a downstream sink**
Model-produced arguments reach SQL, shell, file, URL fetch or privileged APIs without handler-side validation. Treat the tool schema as input parsing and follow each field from decoded call to sink; structured output narrows shape but proves no authorization, safe path, safe URL or query semantics.

**Excessive agency and confused-deputy authority**
The agent uses a service identity or broad credential and the tool handler does not re-check the requesting principal on the named resource. Verify the effective identity and whether the caller could do that exact operation through the normal product interface. A shared credential with enforced per-user query scope is not a defect.

**Action-confirmation and approval binding**
A user approves one described action but execution can use changed arguments, another resource, another principal or a later model turn. Review whether intent or confirmation binds the normalized tool name, the complete argument object, requester, target, amount, expiry and batch membership. Check retries and resumed sessions: an approval must not authorize a mutated or duplicate side effect.

**Tool-schema and dispatcher disagreement**
The schema accepts aliases, extra fields, duplicate keys, coercions, nested free-form objects or out-of-range values that the dispatcher or handler reads differently. Compare schema validation, canonicalization, generated bindings and handler defaults; validate again where values become resource selectors or security-relevant options.

**Unbounded delegated action loops**
A bounded request can enqueue repeated spend, send, mutation or external API work with no per-request budget, per-action authorization, cancellation or idempotency control. Confirm impact on shared cost, quotas, other users or durable state. Use code-level accounting and a locally bounded loop, never exhaustion of a service.

## MCP and sub-agent trust classes

**Sub-agent and MCP trust inheritance**
A delegated task receives the full session, credentials, memory or capabilities rather than least authority. Check the principal and tenant carried into each call, capability narrowing, credential audience, and whether results returning from delegation are treated as untrusted.

**MCP server and tool identity confusion**
Calls or results routed by attacker-influenceable server names, tool names, request ids, resource URIs or model-selected aliases instead of the authenticated connection and outstanding request. Check whether two servers can claim one tool or resource identity, whether reconnect changes binding, and whether one server's response can satisfy another's pending call.

**MCP metadata and schema as policy**
Tool descriptions, resource metadata, prompts, completion hints or schemas from an MCP peer trusted as policy or authorization. They can guide the model, never grant capability. Find the deterministic allowlist, server identity check and handler authorization that stay authoritative when metadata conflicts.

## Output and disclosure classes

**Insecure output rendering**
Model output reaches an executing HTML, Markdown, template, URL or command sink without the sink's encoding and policy. For browser rendering verify auto-loaded resources and CSP or sanitization via [domain-client-side.md](domain-client-side.md); renderer behavior outside the repository makes it `needs_validation`.

**Sensitive context extraction**
Assembled context holds credentials, another user's data, private source or policy values that themselves grant access, and user-influenced output exposes them. Read prompt assembly and data-fetch code. Disclosure of generic instructions or behavior that crosses no data boundary is not a finding.

## Universal moves

- Draw four maps first: each execution identity, each capability, every writable context or memory source, each output destination; then connect the principal at the start to the authority at the end.
- Start at side-effecting tools and work backward through dispatcher, schema, confirmation, model context, retrieval and ingestion; start at durable memory reads and trace every writer.
- Compare direct, queued, retry, resume, batch and delegated paths for the same action. The strongest gate must apply after arguments are final and before every side effect.

## Validation rules (before reporting any finding here)

1. Name the crossed boundary and observable result: attacker, affected principal or shared resource, execution identity, target, and unauthorized or unrequested action or disclosure.
2. Confused-deputy claim: prove the tool lacks requester-and-resource authorization and the attacker cannot do the same thing normally. Action-binding claim: instead prove attacker content caused an action under the affected principal's authority that they did not intentionally request or approve; valid generic authorization does not establish that intent.
3. Memory or retrieval claim: cite both the attacker-controlled write and the later cross-principal read or privileged decision; a shared record with no reachable consumer is not enough.
4. Action binding: establish the intentional request or normalized approved object and compare it with the object the handler uses; confirm a locally observable unrequested action, mutation, duplicate or authority change without extending into harmful execution. Schema disagreement: compare the normalized validated object with the handler's object.
5. MCP identity claim: verify authenticated connection, request correlation, tool namespace and effective credential; `needs_validation` if external server identity or deployment routing is required.
6. `confirmed` only with a complete source trace and meaningful result; `needs_validation` for a specific unresolved boundary fact with the bounded local or owner-observed check.
