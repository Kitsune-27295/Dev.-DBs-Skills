# Reconnaissance and coverage units (full-audit phase 1)

Last verified 2026-12-02. Condensed from the MIT-licensed Cloudflare security-audit skill (RECONNAISSANCE.md and the setup part of its SKILL.md); attribution in [sources.md](sources.md). Read only in a full audit, after [full-audit-protocol.md](full-audit-protocol.md), which already holds the ledger states, profiles, budget gate and terminal states. This file adds the recon briefs, prior-run rules, architecture summary and the exact ledger-unit shape that `scripts/validate-coverage-ledger.cjs` checks.

## 1. Order of work

1. Write `run-metadata.json` (below) and apply the budget gate of the protocol (section 7) before any recon agent. Gate fails: record `run_status: "incomplete"` and launch nothing.
2. Create agent scratch roots and the shared ledger before hunting.
3. Recon reads the target and local build state only. No deployed endpoint, identity provider, registry, broker or cloud API.
4. Run the four recon briefs in parallel; they return structured facts and write no files.

`run-metadata.json` holds at least: `run_id`, `repo`, `target`, `source_ref` (commit, dirty or not), `profile`, `scope_paths`, `budget` (null if unset), `execution_policy: "sandboxed-source-and-local-only"`, selected companion files, prior-run paths, shared-file owners, `run_status`. Update it only when those facts change; candidate state belongs in the ledger and in `findings.json`.

Shared files, written only by the coordinating agent: `run-metadata.json`, `architecture.md`, `coverage-ledger.json`, `findings.json`, `REPORT.md`, `FINDINGS-DETAIL.md`, `NEEDS-VALIDATION.md`. Each hunter or verifier gets `agents/<agent-id>/scratch/` (the only place it and target code write) and a coordinator-owned `agents/<agent-id>/artifacts/` that no sandbox sees. Agent id: `^[a-z0-9][a-z0-9_-]{0,63}$`, never a Windows device name (`con`, `prn`, `aux`, `nul`, `com1`-`com9`, `lpt1`-`lpt9`); lowercase avoids case-fold collisions. No `/tmp` or home directory as a fallback.

## 2. The four recon briefs

Each returns only source facts with repository-relative `file:line`; none runs anything.

| Brief | Returns |
|---|---|
| 1a Product, stack, local operation | product type, users, operators, trust-sensitive actions; languages, frameworks, build system, runtimes, visible deploy models; entry points and subsystem boundaries; offline build and test commands with their write locations and target-controlled inputs (listed, not run); a source-grounded comparable product or protocol (say so if none); missing toolchains that limit bounded execution |
| 1b Principals, authority, controls | each lower-trust principal and its by-design actions; authentication or peer identity per entry surface; per-resource authorization and tenant or owner scope; process, browser, workload, CI, plugin, model-tool, device or local-IPC authority; privilege change, confirmation, revocation, recovery and fallback paths; which controls are source-visible and which depend on an unobserved deployment fact. No live-reachability guesses |
| 1c Entry surfaces, copies, sinks | every place lower-trust input enters (HTTP and browser, RPC and message, file and archive, CLI, env and config, plugins, dependencies and CI, cloud events and IAM selectors, model context and tool arguments, mobile deep links and webviews, local IPC); major transformations, stored or derived copies, security-relevant sinks, parallel paths to the same effect |
| 1d Local execution and deployment visibility | small offline tests or fixtures that could check a boundary with dummy data; processes usable in an isolated loopback; commands that fetch dependencies, publish, hit paid or provider APIs or touch shared state (prohibited this run); deployed controls source cannot establish (decisive ones become `needs_validation`); the active source path per deployment mode when the repo selects it deterministically; whether the platform enforces the sandbox controls and the scratch-promotion controls (missing ones block executing target code or using scratch files as evidence) |

Add a focused recon agent for a materially distinct deployment mode or subsystem the four do not map. If the budget gate refuses it, launch nothing, seed the area as a `deferred` unit (reason `budget_cannot_reserve_critics_and_validation`) and disclose the gap.

## 3. Prior-run input

Read every available prior `coverage-ledger.json` and `findings.json` for the same repo first. Compare current source and conditions with each prior record; a source ref alone proves nothing.

| Prior record | Current treatment |
|---|---|
| `confirmed`, source and conditions unchanged, evidence still qualifies | Carry into the candidate set with the same fingerprint. Link to a current `planned` unit with `prior_status: "prior_confirmed_same_source"`; put only that root cause on the hunter exclusion list. The verifier that re-checks it becomes the unit's owner and moves it to `candidate` |
| `confirmed`, relevant source or condition changed | Planned revalidation unit (`prior_confirmed_changed_source`). Not excluded from hunting; stays confirmed only if current independent validation re-establishes path and result |
| `needs_validation` | Carry only after the current source trace is checked; `prior_needs_validation`; keeps its blocker; goes through final verification |
| `deferred`, `blocked`, `out_of_scope`, changed-source units | Current work. Never suppress a unit |
| Same-source `covered` | Stays visible; informs priority; the critic decides on a second pass |
| `rejected` | Suppresses only the exact unchanged claim, never coverage of its unit |
| Missing or incompatible ledger | Record it; never read it as empty coverage. Read the prior profile and scope: a prior quick or scoped ledger contributes only its recorded evidence and gaps |

State the paths and refs used in `run-metadata.json`; put only coverage consequences in `architecture.md`. With no prior ledger, say so in the coverage statement and never imply one run exhausts the target.

## 4. Architecture summary (`architecture.md`, about 1,000 words max)

1. Product, principals, normal authority, protected resources.
2. The comparable-software baseline from 1a, if source-grounded: which trade-offs the comparable accepts. It calibrates effort and severity, never dismisses a demonstrated finding; a shared defect pattern that mattered in practice strengthens the finding. Omit when none.
3. Stack, source-visible deployment paths, offline build and test limits.
4. Entry surfaces and the important source-to-sink or lifecycle paths.
5. Trust boundaries and the strongest source-visible control on each.
6. Repository-relative starting paths.
7. Prior gaps, changed-source and blocked revalidation targets, same-source confirmed exclusions.
8. Short companion-selection summary (which domain files and which boundary requires each).

Per-unit block maps (ordinary block, selected companion blocks, excluded blocks with reasons) live in the ledger, not here, so the word cap holds on large runs.

**Companion selection rule.** Pick a domain file because recon found the boundary named in its "read when" line, not because a language or dependency name appears. Do not exclude a visible boundary because another agent reviews a related class. The routing table is in [attack-classes-catalog.md](attack-classes-catalog.md).

## 5. Ledger unit shape

The ledger is a top-level JSON array, sorted lexicographically by `coverage_id`. One unit per material combination of entry surface, trust boundary, subsystem and applicable attack class (ordinary or companion), at the granularity of the profile (quick uses the fixed subsystem value `profile/quick/all-in-scope-subsystems`; deep adds `lifecycle`). Scoped run: seed in-scope surfaces; keep discovered excluded surfaces as `out_of_scope`.

```json
{
  "coverage_id": "...",
  "canonical_refs": {
    "surface": "src/router.ts#POST /users/:id",
    "boundary": "src/authz.ts#requireOwner",
    "subsystem": "packages/api",
    "attack_class": "attack-classes-catalog.md#Access control"
  },
  "surface": "...", "boundary": "...", "subsystem": "...", "attack_class": "...",
  "starting_paths": ["repo/relative/path"],
  "ordinary_attack_class_block": "attack-classes-catalog.md#Access control",
  "selected_companion_blocks": ["domain-web-protocol-and-auth.md#Core discipline"],
  "excluded_blocks": [{"block": "domain-client-side.md#Core discipline", "reason": "no browser code in scope"}],
  "prior_status": "new",
  "attempts": [], "wave": 1, "status": "planned", "agent_id": null,
  "reviewed_paths": [], "local_checks": [], "result_fingerprints": [], "unresolved": []
}
```

- `prior_status`: `new`, `prior_confirmed_same_source`, `prior_confirmed_changed_source`, `prior_needs_validation`, `prior_deferred`, `prior_blocked`, `prior_out_of_scope`, `prior_covered_same_source`, `prior_covered_changed_source`, `prior_rejected_claim_changed`, `none`. `new` marks a surface first seen when compatible prior ledgers exist; `none` marks a unit seeded when none exists.
- Add `canonical_refs.lifecycle` and a human `lifecycle` together, or neither.
- `ordinary_attack_class_block` is null only when no ordinary block applies. The selected list includes each applicable class plus its companion Core discipline, Universal moves and Validation rules; `excluded_blocks` records every considered but unselected block with the source fact that excludes it, and a block cannot be both.
- A block reference is the file name plus `#` plus the exact class name as written in the file (for companion sections, the heading text before any parenthetical). It is matched against file text, never a rendered anchor or slug.
- Extra bookkeeping fields are allowed; keep the semantic fields stable.

### Canonical reference and `coverage_id`

Canonical refs are stable, source-derived values: a repository-relative entry path plus exported scope, a route or message identity defined in source, the source control that defines a boundary, a package path, an exact block reference. Same source object, same ref across runs, even if the label changes.

1. Each ref must be Unicode NFC with valid scalar values, visible content, no control, format, line or paragraph separator or default-ignorable code point, and no surrounding whitespace.
2. Percent-encode the UTF-8 bytes (RFC 3986): leave only `A-Z a-z 0-9 - . _ ~`, uppercase `%HH` for every other byte.
3. Join encoded `surface`, `boundary`, `subsystem`, `attack_class` with `::`, then encoded `lifecycle` if present.

No wave, agent, verdict, severity or line number in a ref or id. Duplicate ids fail; a duplicate id with different semantic fields is a canonical identity collision (never merge); one semantic tuple under different refs is rejected too. The validator exports `canonicalCoverageId` and `encodeCanonicalRef`.

### State invariants (what the validator enforces)

| Status | Unit `agent_id` | `reviewed_paths` and `local_checks` | `result_fingerprints` | `unresolved` |
|---|---|---|---|---|
| `planned` | null | empty | empty | empty |
| `not_applicable`, `out_of_scope`, `deferred` | null | empty | empty | reason required |
| `in_progress` | owner | empty | empty | empty |
| `blocked` | owner | both nonempty (partial) | empty | blocker required |
| `covered` | owner | both nonempty | empty | empty |
| `candidate` | owner | both nonempty | nonempty | optional |

Each check carries its own `agent_id` and nonempty `reviewed_paths`; the unit-level `reviewed_paths` is exactly their union. A source check has `artifact: null`. A local check names a regular file promoted by trusted code under exactly `agents/<check.agent_id>/artifacts/`; scratch paths, output-root files, symlinks, special files and another owner's artifacts are not evidence. Hunter and verifier checks can coexist in one unit.

### `attempts` archive (critic reassignment)

Before reassigning a `blocked`, `covered` or `candidate` unit, append its exact `wave`, `status`, `agent_id`, `reviewed_paths`, `local_checks`, `result_fingerprints`, `unresolved` plus the critic's source-backed `reassignment_reason`. Archived waves strictly increase and stay below the current wave; archived owners and artifacts are never reused. The next assignment increments `wave`, uses a fresh owner and starts with empty live evidence. If profile or budget forbids another assignment, increment `wave` and set live `deferred` with null owner, empty evidence and the stop reason.

## 6. Validating the ledger

`node scripts/validate-coverage-ledger.cjs <ledger.json>` after seeding, after every coordinator update and before the report. Limits: 5 MiB input, 64 nesting levels, 10,000 units, 1,000 entries per nested collection, 500,000 traversed values, 100 reported errors (the byte limit binds first, around 2,000 to 5,000 realistic units). The CLI opens input no-follow and non-blocking and refuses to read where the OS lacks those flags (plain Windows); see [validation-and-reporting-contract.md](validation-and-reporting-contract.md). A passing check proves format and ledger consistency, never that coverage is real.
