# Decision records, shared contracts, acceptance criteria

Read when writing the design and it holds a decision worth recording, a boundary that two sides build against, or a change to security, data, money or a public interface.

## When a decision earns a record

Record it when it is hard to reverse or cross-cutting (datastore, service or framework, architecture pattern, API style or versioning, auth, schema, deployment shape, a process rule), or when it reverses a recorded one. Skip what a linter or a one-line rule settles.

Fields, readable in about two minutes:

- number and title, date, status, who decided;
- context: the forces and constraints that forced a choice;
- decision: one to three sentences, present tense, naming the concrete thing;
- alternatives: each with its benefit, its cost and the specific reason it lost;
- consequences: what gets easier and harder, risks and how each is watched;
- for a structural boundary, the targets it must hold (scale, consistency, latency, security).

Use the project's existing decision folder and index; ask before creating one. Statuses: proposed, accepted, deprecated, superseded by a linked record. Never rewrite an accepted record to change the decision: write a new one. Prevents: losing why the old choice was made, and reopening it blind. A record written after the fact says so and carries the original decision date.

## A boundary with two sides

When frontend and backend, or two services, build against one boundary, name **one authoritative, machine-checkable artifact** (OpenAPI, AsyncAPI, Protocol Buffers, JSON Schema; a shared type only when both ship from one build). One module changed in one commit needs none of this.

- Start from what each consumer must show or do, not from storage columns.
- State required or optional, the meaning of missing, empty and null, enum values and unknown ones, error shapes, compatibility rule.
- Ids above 2^53 travel as strings, and the database driver must already return them unrounded.
- **Change the artifact first,** review that diff with both sides, then regenerate types and fixtures, then change code. Prevents: each side silently redefining the shape.
- Both sides verify against that artifact: consumer mocks must satisfy it, and real serialized responses are validated, error and empty paths included. A static cast proves nothing.

## Acceptance criteria

Each criterion names: starting condition, one trigger, expected observable result, **the forbidden side effect** (what must not happen), and how it is verified.

> Signed-in user exports the filtered list: the file holds those rows with these columns. Must not include other users' rows or internal fields. Verified by an integration test with two users.

- "Works correctly", "secure" and "fast" are not criteria: give the evidence or mark it as human judgment.
- Cover only the boundaries that apply: invalid input leaves no write, denied access discloses nothing, a repeat makes no duplicate, a failure leaves no partial state.
- Business rules, pricing, retention, compliance and priorities cannot be read from code: they come from the user or a product document, otherwise they are listed as assumptions.
- A criterion that turns out impossible is revised visibly with the reason, never dropped or worked around in silence.
