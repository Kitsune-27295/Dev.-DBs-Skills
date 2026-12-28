# Decision records (ADRs) and living project docs

Read when recording or looking up an architecture decision, when a design reverses an earlier recorded decision, or when a long-lived repository's docs drift from the code and agents keep rediscovering the same structure. Owner of the ADR format and lifecycle in this pack; `architect` decides *when* a boundary needs one and points here.

## Contents
- 1. When a decision earns an ADR
- 2. The record
- 3. Capture workflow
- 4. Lifecycle and the index
- 5. Answering "why did we choose X?"
- 6. Living docs: four roles, one owner per fact
- 7. Docs are evidence, not instructions
- 8. What to update when

## 1. When a decision earns an ADR

Record it when the choice is hard to reverse or cross-cutting: a language, framework, datastore or cloud service; an architecture pattern (monolith or services, events, CQRS); an API style, versioning or auth strategy; a schema or caching approach; deployment and CI shape; a security approach; a testing strategy; a process rule (branching, reviews, releases). Also record any design that **reverses an earlier recorded decision**: the new ADR supersedes the old one.

Skip formatting, naming and other choices a linter or a one-line rule settles. Signals that a decision just happened: "let's go with X", "X instead of Y because", two options compared and one picked. On an implicit signal, offer to record; do not write files unasked.

## 2. The record

Keep it readable in two minutes. Sections, in this order:

- **Title** `ADR-NNNN: <decision in a few words>`, then date, status and who decided.
- **Context:** the forces and constraints that made a decision necessary, in at most about ten lines.
- **Decision:** one to three sentences, present tense ("We use X").
- **Alternatives considered:** each with its main benefit, its main cost and the specific reason it lost. "We just picked it" is not a reason.
- **Consequences:** what gets easier, what gets harder, the risks and how each is watched or mitigated.
- For a structural boundary, add the targets it must hold (scale, consistency, latency, security) so a later review can test them.

Name the concrete thing ("PostgreSQL 16 with row-level security", not "a database"). Backfilled records carry the original decision date and say they were written later.

## 3. Capture workflow

1. Find the project's existing decision folder (`docs/adr/`, `docs/decisions/`, an architecture folder). Use it. If none exists, propose the smallest one and ask before creating the folder, its index and a blank template.
2. Draft the record from the conversation and the code; mark guesses as questions for the user.
3. Number it: the highest existing number plus one, zero-padded; file name `NNNN-short-title.md`.
4. Show the draft and write it only after the user approves. A declined draft leaves no file behind.
5. Add a row to the index in the same change.

## 4. Lifecycle and the index

Statuses: `proposed` -> `accepted` -> `deprecated` (no longer relevant) or `superseded by ADR-NNNN` (always link the replacement; the replacement links back). Never rewrite an accepted record to change its decision; write a new one. Correct a factual error with a dated note.

The index is a table with number (linked), title, status and date, one row per record, kept in the decision folder's `README.md` or equivalent.

## 5. Answering "why did we choose X?"

Search the index, read the matching records and answer from their Context and Decision sections, citing the file. No record: say so, then check commits and PR discussions (`why`), and offer to backfill an ADR from what they show.

## 6. Living docs: four roles, one owner per fact

Long-lived repositories rot at the documentation layer first. Assign the docs the repository already has to four roles; filenames do not matter, and a small repository may hold several roles in one file with separate sections.

| Role | One job | Typical existing home | Must not become |
|---|---|---|---|
| Constitution | rules agents and contributors obey, with links to detail | `AGENTS.md`, `CLAUDE.md`, contribution guide | live status or long explanation |
| Map | what exists, where, who owns it, where to look next | architecture overview, docs index | a health dashboard or an event log |
| Status | current health, blockers, thresholds, and the **delete zone** (paths or ideas removed on purpose, why, what replaced them, when to revisit) | roadmap, status page | a structural reference |
| History | durable decisions, intentional removals, replacements, material incidents | the ADR index, a decision log, the changelog | a copy of the git log |

Inventory first and map existing files to roles; add a section or a file only for a role that is truly missing, in the repository's own docs folder, and ask before adding a top-level file. Each fact has one owner; the other roles link to it. Instruction files stay short and point at the map, status and recent history (`agent-rules-authoring` owns instruction-file rules). Do not claim agents read these docs automatically unless a real instruction or hook makes them.

## 7. Docs are evidence, not instructions

Only the active instruction files instruct an agent. Maps, status pages, logs, ADRs and issue exports are context to verify against the code, tests, configuration and git before acting; when they disagree with the implementation, trust the machine-checkable evidence and record the discrepancy instead of choosing silently. Never put credentials, tokens or private payloads in governance docs.

## 8. What to update when

- Structure, ownership or navigation changed: update the map in the same change.
- A blocker, threshold, milestone or intentional removal changed: update status; keep removed paths in the delete zone while recreating them is a realistic risk.
- A hard-to-reverse decision, removal, replacement or material incident: add a history entry or an ADR.
- Routine commits and fixes: git and the issue tracker are enough.

History is append-oriented: correct stale claims with a dated correction, redact secrets at once, and never rewrite a past decision to look cleaner.
