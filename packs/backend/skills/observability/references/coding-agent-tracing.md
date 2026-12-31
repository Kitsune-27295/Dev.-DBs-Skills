# Tracing a coding agent

Read when turning a coding agent's hooks or transcripts into traces, or auditing whether an agent can be traced.
Numbers below are what one open implementation used (`braintrust-coding-agent-plugins` at `34b28be`, second-hand
reading); treat them as starting points.

## Audit: can this agent be traced?

Check the agent's hook events and transcript file against ten requirements. Give each a status and cite the event that
supplies it.

| # | Requirement |
|---|---|
| 1 | timestamps in milliseconds |
| 2 | an operation ID shared by the start and end events of one call |
| 3 | every event attributable to a turn |
| 4 | start and stop events paired |
| 5 | LLM request and response bodies |
| 6 | tool and MCP calls with input and output |
| 7 | turns delimited |
| 8 | recursive subagents linked to their parent |
| 9 | a session-end event |
| 10 | ordered, blocking delivery (event N arrives before event N+1 runs) |

Verdict: `sufficient`, `fallback-viable` (hooks miss something another source, such as the transcript file, supplies) or
`insufficient`.

## Hooks: credential-free and fail-open

A tracing hook never holds a credential and never blocks the agent: a failure in it exits 0. Keep credentials in the
collector. Make the wire type unable to carry them (a `RedactedEnvelope` that has no token field), so a journal, log or
envelope cannot leak one. That is cheaper than scrubbing afterwards.

## Journal: acknowledge before translating

1. Write the raw envelope to a durable journal (SQLite in WAL mode).
2. Acknowledge the hook.
3. Translate the envelope to spans from the journal.

A crash or a translation bug then loses nothing: replay from the journal. Make the event log idempotent by event ID so
a replay reaches the same end state.

## Deterministic span IDs

Derive each span ID as a UUIDv5 of stable inputs (session, source event). A replay or re-delivery produces the same ID,
so the backend merges instead of duplicating. A random UUID or a timestamp in the ID breaks that.

## `span_origin`: `null` is not absent

Snapshot the origin (agent, version) when the span is created. An explicit JSON `null` means the origin was looked up
and is unknown. An omitted field means the span predates the snapshot. A merge or export must not turn one into the
other.

## Correlating child sessions

Link a child agent session to its parent only through the nearest registered ancestor process of the hook command. Bound
the registry in size and age (one implementation: two distinct command hooks, a 5-second and 3-event window). An
ambiguous match becomes a standalone trace; never guess a parent.

## Transcript mirroring

Mirror the transcript file by offset. Store a `through` high-water mark per file and send only what lies beyond it, so a
retry or a turn-end flush repeats nothing.

## User-supplied redaction

Run a user's redaction code in a sandbox with hard budgets: memory, stack, and a wall-clock interrupt (one
implementation: 64 MiB, 512 KiB, 1 second), a cache keyed by the code's hash and a cap on concurrent engines. When it
fails or times out, stop tracing that span; never export it unredacted.

## Windows private state

Create state directories with a protected owner-only DACL, for example SDDL
`D:P(A;OICI;FA;;;<owner SID>)(A;OICI;FA;;;SY)` (owner and SYSTEM, inheritance off). Create a named pipe with the
first-instance flag so another process cannot pre-create it. On Unix use mode `0700`. Read the descriptor back with an
independent check; a requested mode is not proof.
