# Hunting waves and coverage critics (full-audit phase 2)

Last verified 2026-12-02. Condensed from the MIT-licensed Cloudflare security-audit skill (HUNTING.md); attribution in [sources.md](sources.md). Read only in a full audit, with [full-audit-protocol.md](full-audit-protocol.md) (candidate gate, verdict states, profiles, budget reserves, verification) and [recon-and-coverage-units.md](recon-and-coverage-units.md) (ledger units). This file adds the hunter prompt contract, the hunting method, the structured result and the critic loop.

## 1. Assigning units

- One hunter may own closely related units in one subsystem; never combine unrelated boundaries; never leave a unit silently unassigned (a unit the budget cannot reach is `deferred` with reason `budget_cannot_reserve_critics_and_validation`).
- Priority when capacity is capped: lowest-trust entry first; most valuable protected resource next (credentials, cross-tenant data, code execution, release authority); then prior gaps, revalidation targets and changed source before same-source re-passes; then classes that historically yield confirmed findings for this target type. Ties break lexicographically by `coverage_id` so runs are deterministic. Record the ordering rationale in the ledger.
- Before launch: set the units `in_progress`, set a canonical lowercase `agent_id`, create that agent's `scratch/` and coordinator-owned `artifacts/`. Hunters read source and supplied context and write only to their own `scratch/`; they never touch retained artifacts, target source, `architecture.md`, the ledger, `findings.json` or another agent's files.

**Agent roles** (the upstream skill's two delegated roles; platform-neutral, so use the nearest equivalent your platform offers). The coordinator is the one agent that owns shared state and the delegation mechanism is whatever sub-agent call the platform has. Domain-file headings that say `subagent_type: general` use these terms.

| Role | Does | Used for | Weight (see `model-effort-routing`) |
|---|---|---|---|
| `research` | focused source exploration and factual verification; reads, runs nothing, writes no file | the four recon briefs, every coverage critic, phase 5 record verifiers | light: cheapest tier that can read the whole trace |
| `general` | broad investigation and bounded local execution inside the approved sandbox | every hunter (all ordinary and domain classes), phase 3 candidate verifiers | standard: may run sandboxed checks, so it needs the stronger tier |

## 2. Hunter prompt, parts in this order

1. A two-sentence role preamble: find source-grounded security invariant failures in the assigned units; return exactly one JSON object matching the result contract below.
2. `architecture.md` verbatim.
3. Assigned coverage ids, subsystem, boundary, starting paths and each unit's block map from the ledger.
4. The selected blocks copied verbatim, never names alone: each ordinary attack-class block from [attack-classes-catalog.md](attack-classes-catalog.md); from each selected domain file its Core discipline, each chosen class block, Universal moves and Validation rules (ordinary blocks are self-contained and carry none of those three).
5. Excluded ordinary and companion blocks, each with a reason.
6. The core hunting method (section 3) and the scratch-promotion procedure (section 4).
7. The hunter validation rules (section 5).
8. Carried same-source prior confirmed exclusions (fingerprint, title, root cause only) plus peer-owned coverage ids not to duplicate.
9. Unique scratch and artifact paths, safe agent id, promotion allowlist and byte limits, the structured-result contract and the `confirmed` and `needs_validation` branches of `scripts/report-schema.json` verbatim.

Several companion blocks may be combined when one path crosses domains; keep their constraints together. Scope is the hunter's coverage obligation, not permission to duplicate excluded work. An unexpected different boundary is returned under `uncovered` so the coordinator can make a stable unit for the next wave.

## 3. Core hunting method (include in every hunter prompt)

- Goal: source-grounded invariant failures and the smallest fix, not wider harm. Source review and bounded local execution only; no deployed endpoint, provider API, registry, identity system, broker, shared service or other user; local dummy data only.
- **Read at depth.** Follow each assigned input through parsing, identity, authorization, normalization, state, derived copies and the final sink. Read sibling, legacy, batch, retry, cancel, migration and error paths to the same effect. Compare sibling controls for equivalence, not presence; compare what one component guarantees with what the next assumes.
- **Work from a concrete invariant:** (1) lower-trust principal and starting capability; (2) accepted value, action, transition or resource selector; (3) the control that should reject, bind, isolate, limit or revoke it; (4) the exact source path after that decision; (5) stop at the smallest affected dummy record, wrong return value, process-integrity effect or locally observable shared-resource effect; (6) a source-level change and regression case that enforce the invariant.
- **Depth bound:** trace only paths that reach the assigned boundary or whose guarantees it relies on; stop as soon as the invariant is settled either way and record covered, candidate, blocked or `uncovered`.
- **Sad paths and disagreements** where the interface accepts them: absent, empty, zero, negative, maximum, over-limit, duplicate, mixed encoding, stale, revoked, reordered, concurrent, partially migrated, failed dependency, rollback. Compare canonicalization and units at every parser or policy handoff. For multi-step issues treat each output as a prerequisite; an unestablished prerequisite is a blocker.
- **Variants:** a high or critical candidate with a reusable root cause triggers a search of the assigned units for lexical, structural and logical variants. Consolidate the root cause but prove each variant's conditions and impact on its own; never investigate peer-owned units; a variant with no unit goes to `uncovered`.
- **Narrowest local check that settles the claim**, only inside the approved OS sandbox (no external network, empty allowlisted environment, read-only target and tools, scratch-only writes, low CPU, memory, process, file-size, disk and wall-clock limits; isolated loopback only for a local fixture). Missing control: do not execute, return `needs_validation` with that exact blocker. Prefer an existing unit test, minimal function harness, dummy-tenant service call, small malformed fixture, deterministic race schedule or locally rendered policy. Install and fetch nothing.
- Record the exact input, command, limits and minimum result; for the environment only allowlisted variable names with safe values. Never capture the ambient environment, credentials, auth state or host paths. Never stress availability, call a live target, use a real credential, publish anything or continue past the minimum observed effect.
- A deployment, browser, provider, broker, OS, proxy, package, secret or identity fact outside source is not proof either way; if decisive, return `needs_validation` with the missing observation and a safe owner-observed check.

## 4. Scratch-promotion procedure (performed by trusted coordinator code, never by the agent)

Before execution the coordinator keeps non-inheritable directory descriptors for `scratch/` and `artifacts/` and records an allowlist of expected scratch-relative files with per-file and cumulative byte limits. After the sandbox and all its processes exit, for each allowlisted file:

1. Reject absolute, empty, `.`, `..` or symlinked path components.
2. Walk parents from the retained scratch descriptor with no-follow directory-relative calls; never reopen by path.
3. Open the leaf no-follow and non-blocking.
4. `fstat`: regular file, link count exactly one, within both limits; enforce limits again while reading.
5. Copy exactly the verified size, `fstat` again, reject any change of identity, type, link count or size.
6. Walk every destination parent from the artifacts descriptor, requiring real directories (create missing ones exclusively, then reopen and verify no-follow).
7. Create the leaf exclusively without following links, verify regular file with link count one, copy from the verified source descriptor.
8. Use equivalent race-safe APIs on non-POSIX systems.
9. Never recursively copy or glob scratch, extract an archive into artifacts, or promote a symlink, FIFO, socket, device, directory, hard-linked, changing or oversized file.
10. Any unavailable or failed check: discard the entry; if it was decisive evidence, keep `needs_validation` with the exact promotion blocker.

## 5. Hunter validation rules (include in every hunter prompt)

1. A candidate needs a complete repository-relative source trace and evidence for the claimed root cause, including the strongest source-visible control.
2. A proposed `confirmed` needs a bounded local observed result, meaningful impact across a stated boundary, complete conditions and no visible preventing layer.
3. Never upgrade a crash to code execution, ordinary work to shared availability, or a same-principal action to privilege gain.
4. A fact that is neither source-visible nor locally observable means `needs_validation`: name the blockers, give no severity, no speculative completion.
5. A missing best practice with no affected principal or resource is hardening or excluded; a candidate disproved by source is not `needs_validation`.
6. One source-derived fingerprint per root cause in every state, matching `^[A-Za-z0-9][A-Za-z0-9._:/@+-]*$`, with no line, wave, agent, severity or verdict.
7. Return an empty candidate array when nothing survives.

Local execution is for confirmation, not impact expansion. Allowed (sandbox only): offline builds with present dependencies, isolated-loopback processes with dummy state, unit and integration tests, small fixtures, sanitizers, bounded fuzz or regression tests, deterministic concurrency checks, local browser or emulator tests with dummy accounts, rendered manifests and policy evaluation with dummy identities, mocked external or paid calls. Disallowed: live or deployed traffic, services not started for this check, network dependency install, real accounts or credentials, production data, shared queues, cloud resources, runners, registries, signing or release services, publishing, stress or cost generation, any work after the minimum dummy-data result. Scratch output stays hostile after exit; a missing sandbox or promotion control does not erase a source-grounded candidate, it becomes `needs_validation`.

## 6. Structured hunter result (one JSON object, no prose)

```json
{
  "units": [{
    "coverage_id": "one assigned id",
    "disposition": "covered|candidate|blocked",
    "reviewed_paths": ["repo/relative/path"],
    "checks": [{
      "agent_id": "owner of this check",
      "reviewed_paths": ["paths owned by this check"],
      "invariant": "specific control checked",
      "method": "source|local",
      "result": "what source or the bounded check established",
      "artifact": "agents/<agent-id>/artifacts/file, or null for source"
    }],
    "candidate_fingerprints": [],
    "unresolved": []
  }],
  "candidates": [],
  "hardening": ["concrete non-finding note"],
  "uncovered": [{"surface": "", "boundary": "", "subsystem": "", "attack_class": "",
                 "starting_paths": [""], "reason": "why it needs its own unit"}]
}
```

- Each `candidates` entry is schema-shaped but uses `proposed_verdict` instead of `verdict`. `confirmed`: every field of the schema's confirmed branch (`root_cause`, `intended_behavior`, ordered `trace`, `evidence`, `conditions`, target-neutral `execution` describing only the check already performed, `remediation`, `severity`, `confidence`); `payloads` holds the minimum input; `observed_result` is actual local output; severity never exceeds observed impact. `needs_validation`: `claimed_root_cause`, `trace`, `evidence`, nonempty `blockers`, `validation_plan` with at least one applicable `local` or `deployment` step; no severity, execution, remediation, reason or confirmed root cause. `deployment` is an owner-observed check, never a request to probe a live target.
- Every assigned id appears exactly once in `units`. `covered`: owner, nonempty paths and checks, nothing unresolved, no candidate. `candidate`: same evidence, the only state carrying fingerprints. `blocked`: partial owned review with paths, checks and unresolved facts but no fingerprint.
- Paths are repository-relative, never absolute or traversing. A multi-entry trace starts at `entrypoint`, ends at `sink`, middle steps are `propagation`. The unit's `reviewed_paths` is exactly the union of its checks' paths. A local check uses one parent-promoted file under `agents/<check.agent_id>/artifacts/`; never scratch, an output-root file or another owner's artifact.

## 7. Coordinator consolidation

Validate each unit result, map it to exactly one assigned id, update only that unit. Reject duplicate or absent ids, unsafe agent ids, source checks with artifacts, and local artifacts the coordinator did not promote into the owner's subtree. Copy reviewed paths, checks (into `local_checks`), artifact paths, fingerprints and unresolved facts into the ledger; keep each hunter's `hardening` list in a bookkeeping field for the report. A failed, malformed or unsupported conclusion leaves the unit `planned`. Run `scripts/validate-coverage-ledger.cjs` after every update; an invalid ledger drives no further assignment. Merge candidates by fingerprint, then by root cause: one root cause with several entry paths is one candidate with the strongest trace; related but independent missing controls get separate fingerprints; duplicate fingerprints are recorded on the unit and not re-sent to validation.

## 8. Coverage-critic waves

Right after each hunter wave, spend the reserved call on a fresh read-only critic. It receives `architecture.md`, the full ledger with block maps, current candidate fingerprints and states, and the prior-gap summary; it reads source and runs nothing. It returns exactly:

```json
{
  "missing_units": [{"surface": "", "boundary": "", "subsystem": "", "attack_class": "",
    "starting_paths": [""], "selected_companion_blocks": [""],
    "excluded_blocks": [{"block": "", "reason": ""}], "reason": "source-backed gap"}],
  "reassign_ids": ["existing-id-that-did-not-close"],
  "resolved_prior_leads": ["fingerprint"],
  "stop": false
}
```

It checks for unmapped entry points, unchecked parallel paths, missing lifecycle modes, selected companion classes with no unit, unjustified exclusions, units closed without paths or checks, and prior `needs_validation` or changed-source gaps no unit addresses. It proposes coverage, never findings. `stop: true` only when it accepts no `missing_units` and no `reassign_ids`; the coordinator's loop condition, not `stop` alone, decides whether another wave runs.

Coordinator handling: reject proposed units outside the review scope or the source and local boundary; derive canonical ids; deduplicate against current units (prior deferred, blocked, out-of-scope or changed-source units become current work, never suppressors; a canonical id collision fails, never merges). For each legitimate `reassign_id` with live `blocked`, `covered` or `candidate` evidence, archive it in `attempts` (see the recon file), increment `wave`, and give the next hunter a fresh owner and empty live evidence. For each `resolved_prior_leads` fingerprint, mark the linked unit or lead resolved with the critic's reason. Sort ids and validate before assigning again.

Loop: in standard and deep, when the post-wave critic accepts no new work and no `planned` unit remains, spend the separately reserved call on a distinct final-clean critic. Complete coverage only when it too returns no accepted work; otherwise queue the work and repeat wave, post-wave critic, final-clean. An early stop marks untouched units `deferred` with the critic's reason and discloses the gap. A wave or agent cap is never evidence of completeness.

- **quick:** exactly one hunter wave and one final critic. Each accepted `missing_unit` is added as `deferred` (reason `quick_profile_final_critic`); each evidence-bearing `reassign_id` is archived, `wave` incremented and the live unit set to unassigned `deferred` with empty evidence and that reason. No second wave, no second critic.
- **scoped run:** the critic still reports out-of-scope gaps; the coordinator records them as `out_of_scope` with the critic's reason instead of assigning them.
- **budget:** before each wave compare remaining budget with its hunters, the validation reserve, the immediate post-wave critic and the retained final-clean critic; shrink the wave in priority order; if the reserves do not fit, launch no hunter and mark the planned units `deferred` (`budget_cannot_reserve_critics_and_validation`). Critic-proposed units join the same ranked queue. Surplus candidates: stop hunting, validate in fingerprint order, keep the rest as unresolved candidates (never findings).
