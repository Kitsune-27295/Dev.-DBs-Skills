# Validation, structured output and reporting contract (full-audit phases 3 to 6)

Last verified 2026-12-02. Condensed from the MIT-licensed Cloudflare security-audit skill (VALIDATION-AND-REPORTING.md, report-schema.json and the two validators); attribution in [sources.md](sources.md). Read only in a full audit, after [full-audit-protocol.md](full-audit-protocol.md) (verdict states, severity anchors, independent verification, terminal states). This file adds the verifier brief, the exact record contract the schema enforces, the two validators and the three report files.

## 1. Phase 3: candidate verification

After the clean critic pass or a recorded early stop, merge candidates and carried same-source confirmations by fingerprint and root cause. Each unique proposed `confirmed` or `needs_validation` candidate goes to a fresh verifier that did not hunt it; a carried prior confirmation follows the same path even though hunters exclude it. The verifier may read hunter and prior artifacts but re-reads every cited current location and re-runs any decisive check it can run safely.

Give it a unique lowercase id and its own `scratch/` plus coordinator-owned `artifacts/` (writes only to scratch, never to retained artifacts). It receives only: the candidate, its linked unit's checks and artifact paths, the architecture facts needed to read the path, the relevant companion validation blocks, the promotion procedure ([hunting-waves-and-critics.md](hunting-waves-and-critics.md) section 4), the source and local execution boundary, the three verdict branches of `scripts/report-schema.json` verbatim, and prior records with the same fingerprint. Never another verifier's conclusion.

Verifier brief (restated): you did not write this; try to refute it from source and bounded local evidence; no deployed or shared service; run target code only in the approved sandbox, and if any control is missing do not execute and keep the exact missing capability as a `needs_validation` blocker; treat scratch as hostile after execution and use only coordinator-promoted files as evidence. Then:

1. Verify every trace and evidence file, positive line, scope and description; the first entry is a real lower-trust entrypoint, the last the claimed sink or boundary effect.
2. Rebuild the strongest source-visible validation, identity, authorization, normalization, lifecycle, framework and containment controls on the path. A comparable baseline in the architecture note calibrates, never dismisses.
3. For a proposed `confirmed`, reproduce the minimum observed result independently when possible; verify inputs, interface shape, conditions and affected dummy principal or resource; infer nothing stronger.
4. Check that likelihood, impact, confidence and the proposed fix match only what the evidence establishes.
5. For a proposed `needs_validation`, decide whether the blocker is truly outside source and local observation: source refutes the trace, reject; the fact stays decisive, keep it and make the local and owner-observed plans exact and non-destructive.
6. Keep the fingerprint for the same root cause in every state.

Output: exactly `{"decision": "confirmed|needs_validation|rejected", "record": {...}}`, the record matching that verdict's schema branch; a corrected record replaces the hunter's wording.

Outcomes: promote `needs_validation` to `confirmed` only after independently establishing the full path and a bounded observed result; demote a proposed confirmation to `needs_validation` when a specific deployment or runtime fact stays unknown; `rejected` when source, local behavior, a visible control, no meaningful impact or an impossible precondition refutes it. `needs_validation` is never a parking place for a speculative idea.

Coordinator duties: check the verifier returned the same fingerprint unless it found a genuinely different root cause; merge corrections; record the decision in every linked unit; keep one final record per fingerprint. Discard a malformed or prose-wrapped result without repairing it and re-run with a fresh verifier if budget allows, otherwise the candidate stays an unvalidated ledger entry (incomplete run; it never enters `findings.json`). When verifier evidence updates a check, set that check's `agent_id` to the verifier and keep the unit-level `reviewed_paths` equal to the union; source checks use `artifact: null`, local checks a file promoted under `agents/<check.agent_id>/artifacts/`. A carried record's seeded `planned` unit has no prior owner: the verifier becomes its owner and its re-check is the unit's first check, moving it to `candidate`.

## 2. Phase 4: `findings.json`

Sorted by fingerprint, one record per root cause, three verdicts. Read `scripts/report-schema.json` immediately before writing; it uses `additionalProperties: false`, so no hunter wrapper fields (for example `proposed_verdict`) may remain.

| Field | confirmed | needs_validation | rejected |
|---|---|---|---|
| `verdict`, `fingerprint`, `title`, `description` | yes | yes | yes |
| `trace`, `evidence` | yes | yes | yes |
| `root_cause`, `intended_behavior` | yes | no | no |
| `claimed_root_cause` | no | yes | yes |
| `conditions`, `execution`, `remediation`, `severity`, `confidence` | yes | no | no |
| `blockers`, `validation_plan` | no | yes (at least one visible `local` or `deployment` step) | no |
| `reason` | no | no | yes |

- Fingerprint: `^[A-Za-z0-9][A-Za-z0-9._:/@+-]*$`, stable and source-derived. Prose fields need visible content (not blank, control or format characters).
- `trace` entries: `kind` (`entrypoint`, `propagation`, `sink`), repository-relative `file`, positive integer `line`, `scope`, `description`. A multi-step trace starts with `entrypoint`, ends with `sink` and uses `propagation` only between; a one-entry trace is `entrypoint` or `sink`. `evidence` entries: `file`, `line`, `description`. Both arrays are non-empty and unique.
- `conditions` kinds: `authentication_level`, `authorization_role`, `user_interaction`, `system_configuration`, `network_routing`, `environmental_dependency`, `data_state`, `timing_dependency`, `third_party_dependency`.
- `execution` (target-neutral, in the target's native interface: HTTP input, CLI call, library call, message, file fixture, browser action, rendered policy, local harness): `attacker_perspective`, non-empty `payloads`, non-empty `instructions`, non-empty factual `observed_result`.
- `remediation`: `strategy` plus optional `code_changes` (`file_name`, `fixed_code`). `severity`: `likelihood` and `impact` (each `score` of informational, low, medium, high, critical plus `reason`) and `overall_severity`, which may not exceed `impact`. `confidence`: `score` of low, medium, high plus `reason`.
- Paths are safe repository-relative source paths (no absolute, traversal, control or format characters, Windows reserved names).

Compact `needs_validation` example (valid against the schema):

```json
{"verdict": "needs_validation",
 "fingerprint": "orders:get-by-id:no-owner-filter",
 "title": "Order lookup may skip owner scope",
 "description": "Order lookup selects by id only; an edge policy may add the scope.",
 "claimed_root_cause": "No owner predicate in getOrder",
 "trace": [
   {"kind": "entrypoint", "file": "src/routes/orders.ts", "line": 12, "scope": "GET /orders/:id", "description": "Handler reads the id from the path"},
   {"kind": "sink", "file": "src/db/orders.ts", "line": 40, "scope": "getOrder", "description": "Query has no owner filter"}],
 "evidence": [{"file": "src/db/orders.ts", "line": 40, "description": "SELECT by id only"}],
 "blockers": ["Whether a gateway rule injects the owner filter is not in the repository"],
 "validation_plan": {"local": "Call getOrder with two dummy tenants in the unit-test database",
                     "deployment": "Owner confirms whether the gateway policy rewrites the query"}}
```

## 3. The two validators (`scripts/`)

- `node scripts/validate-findings.cjs <findings.json>` interprets the schema with its own dependency-free checker, then applies: no duplicate fingerprints, records sorted by fingerprint, safe source paths, trace-kind order, per-verdict forbidden fields (for example no `severity` on `needs_validation`), non-empty `observed_result` and remediation, and `overall_severity` not above `impact`. Limits: 5 MiB input, 1,000 top-level records, 64 nesting levels, 100 reported errors.
- `node scripts/validate-coverage-ledger.cjs <coverage-ledger.json>`: unit shape, canonical ids and refs, state invariants, `attempts`, owner and artifact rules (see [recon-and-coverage-units.md](recon-and-coverage-units.md)).
- Both read input only with no-follow, non-blocking opens and fail closed where the OS lacks those flags (plain Windows reports "no-follow and nonblocking input protection is unavailable"). Run the CLIs on Linux, macOS or WSL; on plain Windows the exported `validateDocument` functions still work. The test suite runs everywhere with the platform-dependent tests skipped: `node --test scripts/`.
- Passing proves format and ledger consistency, never a vulnerability and never real coverage. Fix every error before continuing.

## 4. Phase 5: verify the final records

One fresh read-only verifier per final `confirmed` and `needs_validation` record, in parallel; it checks the structured record, not the hunter write-up, and stays inside source and local boundaries. In a quick run phases 3 and 5 merge into one fresh verifier per candidate; a `confirmed` record is never left without independent review in any profile. Never verify only the confirmed ones: a misleading `needs_validation` handoff wastes an owner's time and preserves a false premise.

- **confirmed:** every trace and evidence path, line, scope and described operation; real entry interface and exact local input shape; every condition, parser or policy step, source-visible preventing layer and observed result; affected principal, resource and demonstrated impact; severity separation (realistic likelihood, demonstrated impact, overall not above impact); remediation and any `code_changes`, including whether the fix enforces the invariant rather than merely moving trust.
- **needs_validation:** the source path is real and supports only the stated claimed root cause; every blocker is decisive and not locally answerable; it names a boundary and a possible concrete result, not a generic concern; at least one plan field is present and exact (`local` a bounded fixture, `deployment` an owner observing a configuration, identity, route, policy or runtime fact; never audit traffic to a deployment); the fingerprint matches prior and current records of the same root cause.

Output: exactly `{"decision":"verified","fingerprint":"..."}` or `{"decision":"replace","reason":"...","record":{...}}` (a record of one of the three branches). Handle malformed output as in phase 3.

A replacement that promotes to a stronger verdict (any promotion to `confirmed`) or materially changes root cause, trace, execution input or observed result, impact or severity is not applied directly: a new verifier that did not hunt, validate in phase 3 or propose the replacement rechecks current source, reproduces any decisive result, then returns `verified` or another replacement; repeat if a further material replacement results. If budget or independence is missing, remove the disputed record from `findings.json`, keep its unit as an unresolved candidate and set `run_status: "incomplete"` with an exact `incomplete_reason` (literal values and handling in [full-audit-protocol.md](full-audit-protocol.md) section 9; a budget shortfall for this step is `validation_budget_exhausted`). Non-material wording or line corrections may be applied directly. After every applied replacement rerun both validators and update linked ledger decisions. A separate root cause found here gets a new fingerprint and goes through phase 3. `run_status: "complete"` only when every ledger candidate has an independent final disposition and every retained record passed this phase.

## 5. Phase 6: three target-neutral report files

Derive prose only from final records, the ledger and the retained hunter `hardening` notes, after phase 5 passes for every retained record. Prose never changes a verdict, severity, blocker or impact. An incomplete run may report verified records but names each unresolved candidate and does not present it as a finding.

- **`REPORT.md`**, in this order: profile, scope, budget with agents spent versus planned, source ref, the sandboxed source-and-local-only statement, prior-run use (name carried same-source confirmations and changed-source revalidations), explicit deferred and out-of-scope coverage; a quick, scoped, budget-limited or incomplete run says plainly it is partial, and if validation exhausted a strict budget it lists every unvalidated fingerprint and unit and does not call them findings; if the budget stopped a mandatory critic, name it and make no clean-coverage claim. Then one short posture summary; a confirmed table (severity, title, boundary, one-line observed result); each confirmed finding (source location, lower-trust principal, native bounded reproduction, conditions, actual result, impact, priority rationale, smallest fix); a separate NEEDS VALIDATION table (title, trace, exact blocker, bounded local step, safe owner-observed check, no severity); hardening notes and positive patterns; coverage counts (covered, candidate, blocked, deferred), important exclusions and the final critic result.
- **`FINDINGS-DETAIL.md`**: for each confirmed medium, high or critical record, the ordered trace and evidence, the dummy attacker and affected dummy resource, native input or fixture with exact bounded instructions, observed output and the invariant it proves, conditions and containment, source-level remediation and regression case.
- **`NEEDS-VALIDATION.md`**: for every unresolved record, the trace, verified evidence, exact blocker, affected boundary and each applicable bounded local or owner-observed plan, as prioritized leads without severity and without live-test guidance or an assumed deployment fact.

HTTP is one native interface, not the default: a library finding is a function call, a parser a fixture, a CLI a command, a desktop app an IPC or file action, infrastructure a locally rendered policy. Do not require an endpoint, external account or live environment the target lacks. Rejected records are not findings; mention fingerprints only to explain a prior disagreement or coverage decision. Keep the report proportional to the evidence: a clean run may have zero confirmed records; state that and the remaining limits without inventing low findings. The three report files and the default output layout complete [full-audit-protocol.md](full-audit-protocol.md) section 8.
