# Full-audit protocol (optional, heavyweight)

Last verified 2026-12-02. Synthesis of a public MIT-licensed security-audit skill (Cloudflare), restated in this pack's own words; attribution in [sources.md](sources.md). Detail files: [recon](recon-and-coverage-units.md), [hunting](hunting-waves-and-critics.md), [catalog](attack-classes-catalog.md) (its routing table picks among the ten `domain-*.md` companions, for example [web protocol and auth](domain-web-protocol-and-auth.md), [supply chain and release](domain-supply-chain-and-release.md), [resource exhaustion](domain-resource-exhaustion-and-availability.md)), [validation and reporting](validation-and-reporting-contract.md); the validators and schema live in `scripts/` (`validate-findings.cjs`, `validate-coverage-ledger.cjs`, `report-schema.json`).

Read this only when the user explicitly asks for a **full audit**, a pen-test style review, an end-to-end or comprehensive security review, or report artifacts. The default of `security-audit` stays the cheap, read-only five-class review in `SKILL.md`. Everything below that is marked **[heavy]** is optional machinery: use it when stakes or target size justify the agent calls, and say in the report which parts were skipped.

## 1. Mode selection

| Mode | Triggered by | What runs |
|---|---|---|
| **Guidance** (default) | Security question, focused review of a feature or finding, methodology, triage | Only the relevant parts of `SKILL.md`. No output folder, no artifacts, no full sweep. Focused helper agents are fine; they report back into the current task. |
| **Full audit** | "Audit / pen-test this codebase", "full / comprehensive / end-to-end review", or a requested report artifact | The protocol in this file. |

Loading the skill does not authorize a full run or file creation. If the request could mean either, ask **one** focused question before creating files or launching anything.

## 2. Universal execution safety (both modes)

Reading source is always allowed. Running anything that target code controls (build, test suite, process, browser, emulator, fuzzer, fixture parser) is allowed only inside an OS-level sandbox that enforces all of:

- no external network (an isolated loopback is allowed only when a local client/server check needs it);
- an empty environment filled from an explicit allowlist of safe dummy values, with `HOME`, temp and cache directories pointing into scratch;
- read-only target and toolchain; the target process can write only to its assigned scratch directory;
- explicit low limits on CPU, memory, process count, file size, disk and wall-clock time.

If any one control cannot be enforced, **do not execute**. Record the missing sandbox capability as a `needs_validation` blocker and give a safe plan the owner can run. A source-grounded candidate survives a missing sandbox; it just stays unconfirmed.

Further rules:

- Dummy principals, fixtures and secrets only. No probing of deployed endpoints, shared infrastructure, production identities, real users' data or live control planes; no availability tests against a live or shared process; no publishing; no paid API quota.
- Stop at the minimum local effect that proves the defect (a wrong return value, one unauthorized dummy record, a sanitizer hit, a policy difference). Do not build persistence, post-exploitation or concealment material.
- Do not install dependencies or let builds fetch them; use tools already present.
- Everything the target process wrote is hostile after exit. Never recurse-copy or glob scratch, extract archives into retained output, or follow symlinks, FIFOs, sockets, devices or hard-linked files. Promote only predeclared, size-bounded regular files, by trusted code outside the sandbox, using no-follow, path-confined opens. If promotion is not possible, discard the file and treat decisive evidence as `needs_validation`. **[heavy]** For a tooling-grade run, this is the only way scratch output becomes retained evidence.
- Record, for each reproduced check: command, exact input, sandbox limits, and only the allowlisted variable names with safe values. Never capture the ambient environment, credentials or auth state; launch from an empty environment instead of trying to redact one afterwards.

Overlap note: executing untrusted code from an unfamiliar repository also has its own opt-in rules in `dependency-supply-chain`; a reverse-engineering style clean room is `artifact-clean-room-playbook`.

## 3. Candidate gate

A candidate becomes a finding only if all six are stated:

1. the **lower-trust principal** and what they start with;
2. the **input or action** they control;
3. the **intended control** that should reject, bind, isolate or limit it (with its `file:line`);
4. the **boundary crossed** when that control is absent or defeated;
5. the **affected principal or resource**;
6. a **concrete, observed or owner-observable result**.

Do not promote any of these to a finding: a missing best practice with no affected resource, a guessed deployment behavior, a generic parser crash, self-impact or same-principal authority, a crash dressed up as code execution, ordinary work dressed up as shared-service denial. Those are hardening notes or nothing. A candidate that source itself disproves is **rejected**, not parked as `needs_validation`.

Work from a concrete invariant, not a topic: name the principal, the accepted value, the control that should stop it, the exact path after that control, and the smallest effect to stop at. Also read sibling paths that reach the same effect (legacy, batch, retry, cancel, migration, error paths) and compare whether the controls are *equivalent*, not just present. When a high or critical root cause is found, search the same assigned area for lexical and logical variants, but prove each variant's conditions and impact on its own.

## 4. Verdict states and severity

Three final states per root cause:

- **confirmed**: full source trace, a bounded observed result, stated conditions, no visible preventing layer. Only this state carries a severity.
- **needs_validation**: a specific, source-grounded boundary hypothesis blocked by one decisive fact that lives outside source or the sandbox (proxy rule, provider setting, identity policy, deployed topology, secret state). Name the exact missing fact and a safe plan (local fixture and/or an owner-observed check). It has **no severity** and is not a low-confidence vulnerability. Do not assume the fact is present or absent.
- **rejected**: disproved by source, local behavior, a visible control, no meaningful impact or an impossible precondition. Keep it (by fingerprint) so later runs do not repeat the claim without new evidence.

A deployment control that is required but not in the repository (edge rules, broker ACLs, headers, IAM) is a real control. Absence from the repo is neither proof of presence nor of absence.

**Severity anchors** (confirmed only; overall severity never exceeds *demonstrated* impact):

| Level | Anchor |
|---|---|
| critical | Unauthenticated code execution, full data-store access, or takeover of arbitrary accounts |
| high | An actor fully defeats an explicit control for an action with real consequences: authentication bypass, cross-tenant read or write, stored script execution against other users, authenticated code execution, unauthenticated remote stop of a shared service |
| medium | A real boundary violation with limited blast radius, uncommon preconditions, or a narrow affected resource set |
| low | Disclosure of non-secret internals, or an effect needing sustained effort for minimal gain |
| informational | Confirmed, minimal impact; mainly a prerequisite inside a larger finding |

**High vs medium discriminator:** does the demonstrated result *fully defeat* an explicit control for an action with real consequences, or only *weaken* it? If you cannot state the concrete damage, the severity is lower than it feels. Likelihood, impact and existing defenses are judged separately (lenses and tally: `security-audit`).

Minimum fix per confirmed finding: the invariant to enforce, the narrowest change at the last trusted decision point, and a regression test. The audit describes the fix; it does not edit the target.

## 5. Coverage ledger and profiles **[heavy]**

No single pass is complete. Before hunting, build a coverage plan; update it after each agent result. A **ledger unit** is one material combination of entry surface, trust boundary, subsystem and applicable attack class, with a state:

| State | Meaning |
|---|---|
| planned | Not yet assigned |
| in_progress | Assigned to one owner |
| covered | Owned review with named paths and checks, nothing unresolved, no candidate |
| candidate | Owned review that produced a candidate (linked by fingerprint) |
| blocked | Partial owned review with an unresolved fact |
| deferred | Not reached (budget, profile or early stop), with a reason and no evidence claimed |
| out_of_scope | Outside a scoped run; never reported as covered |

An architecture summary, agent count or "auth reviewed" sentence is not coverage. A unit closes only from the paths and checks a reviewer actually returned. Use a markdown or CSV table if no tooling exists; the discipline matters, not the file format.

**Profiles** change breadth and redundancy, never the evidence bar:

- **quick**: coarse units (surface x boundary x class); one hunter wave, one final coverage-critic pass, one verifier per candidate. Critic discoveries are recorded as `deferred`, not chased.
- **standard** (default): units per subsystem; hunt waves, a critic after each, then a distinct final-clean critic.
- **deep**: units also split by lifecycle mode; critic waves to a clean pass; validation and final verification by separate agents; second pass on units covered in a prior run.

A **scoped run** (named paths, one subsystem, one attack class, or the diff between two refs) seeds units only for what is in scope; the rest is `out_of_scope`. A `quick` or scoped run is presented as **partial coverage** in the report, never as "the rest is fine".

Prior runs: read earlier ledgers and findings first, but compare current source, not just the earlier commit id. Carry a confirmed finding forward only if its source and conditions are unchanged and it is re-verified now; changed-source units, prior blocked/deferred/out-of-scope units and unresolved `needs_validation` records are current work. A prior rejection suppresses only the unchanged claim, not coverage of its unit. If no prior ledger exists, say so. Runs are additive, so plan repeat runs for high-stakes targets rather than reading one clean run as exhaustive. The upstream README says its own test runs found that a single run reached roughly half of what repeated runs found in total; that is a vendor claim from its authors' tests, not independently verified here, so cite it as such and never as a measured rate.

Hunting order when capacity is limited: (1) unauthenticated or lowest-trust entry points; (2) boundaries guarding the most valuable resources (credentials, cross-tenant data, code execution, release authority); (3) prior gaps and changed source; (4) classes that historically yield confirmed findings for this kind of target. Break ties deterministically. Never drop a unit silently for lack of capacity: mark it `deferred`.

A **coverage critic** (a fresh agent that reads the ledger and source but runs nothing) runs after each wave. It proposes missing units (unmapped entry points, unchecked parallel paths, lifecycle modes, unjustified exclusions, units closed without paths) and units to reassign; it proposes coverage, not findings. Complete coverage is claimed only when a distinct final critic also accepts no new work. A cap on waves or agents is an early stop, never evidence of completeness.

## 6. Independent verification

- **Every proposed confirmed and needs_validation record** goes to a fresh verifier that did not hunt it. It re-reads every cited location, reconstructs the strongest visible control on the path, and reproduces the decisive check itself when it safely can. Its job is to refute.
- A verifier may promote `needs_validation` to `confirmed` only after independently establishing the full path and a bounded observed result; it demotes to `needs_validation` when a deployment fact stays unknown, and rejects when evidence refutes the claim.
- **Final-record check** **[heavy]** (standard and deep): after the records are written, one more fresh agent checks each retained record against source: paths and lines, entry shape, conditions, affected resource, severity separation, whether the fix enforces the invariant or merely moves trust. A `needs_validation` record is checked too; a misleading handoff wastes an owner's time and preserves a false premise.
- In `quick`, candidate validation and final check merge into one fresh verifier, but a confirmed record is never left unreviewed.
- A verifier that returns a stronger verdict or materially changes root cause, trace, input, result or severity must itself be checked by yet another fresh agent before it is applied. If independence or budget is missing, withdraw the record from the findings and leave the unit as an unresolved candidate, with the run marked incomplete.
- Merge one record per root-cause fingerprint (stable, source-derived, no line number, agent, wave, severity or verdict in it). Malformed or prose-wrapped agent output is discarded and re-run, not repaired by hand.
- Brief verifiers with the candidate, its checks, architecture facts needed for the path, the sandbox rules, and the record formats; never another verifier's conclusion.

## 7. Cost budget **[heavy]**

The ledger makes spend countable: roughly one unit is one hunter assignment, one surviving candidate is one or two verifier assignments.

1. If the user sets a budget (maximum agent calls) or the target is large, record it before launching anything.
2. Gate first: reserve the baseline reconnaissance (four calls), the critic calls (one final critic for quick; a post-wave critic plus a distinct final-clean critic for standard and deep) and at least one verifier. If that minimum is unaffordable, launch nothing and ask for a larger budget, a narrower scope or a lighter profile; an unchanged request ends the run as `incomplete` (section 9).
3. **Reserve critics and verifiers before spending on hunters**: about 1 to 2 verifier calls per expected candidate; when unsure, hold roughly 30 percent of what remains after the critic reservation. Never assign hunters into a reserve.
4. Spend hunters in priority order until the allowance is used; spend the post-wave critic immediately; keep the final-clean and validation reserves untouched.
5. If a later wave cannot reserve its critic and validation, launch no hunters from it; mark its units `deferred` with reason `budget_cannot_reserve_critics_and_validation` and let the retained final-clean critic record the gap. If later facts consume the final-critic reserve itself, see `critic_budget_exhausted` in section 9.
6. If surviving candidates exceed the validation reserve, stop hunting and validate in fingerprint order. Unvalidated candidates stay in the ledger as unresolved; they are **not** findings and not relabeled `needs_validation`. Never silently exceed a strict budget.

Delegation weights and model choice for the agents: `model-effort-routing`; coordination patterns: `multi-agent-coordination`.

## 8. Run layout and write isolation **[heavy]**

- Output goes to a new folder outside the target (for example `~/security-audit/<repo>/run-<N>`). Inside the target only if the user chooses it and version control ignores the whole folder.
- Record at start: repo, absolute target, reviewed commit and whether the worktree is dirty, profile, scope paths, budget (or none), execution policy, and run status.
- One coordinating agent owns the shared files (metadata, architecture notes, ledger, findings, report). Each hunter or verifier gets its own scratch folder and writes nowhere else: not target source, not shared files, not another agent's folder. Agent ids are lowercase, safe as file names, and not reserved device names.
- Validate the two JSON files with `scripts/validate-findings.cjs` and `scripts/validate-coverage-ledger.cjs` (contract in [validation-and-reporting-contract.md](validation-and-reporting-contract.md)). Passing a format check proves format only, never a vulnerability.

## 9. Terminal states

`run-metadata.json` carries `run_status`: `"in_progress"` from the start, then exactly one of two terminal values. A full run ends in exactly one of:

- **`"complete"`**: set only when every ledger candidate has an independent final disposition and every retained record passed the final record check (phase 5); every ledger unit has a final disposition, the report is written from those records and both validators pass; or
- **`"incomplete"`**: recorded with an exact reason and the gap disclosed at the top of the report with each unresolved fingerprint and unit. Write the reason as the field `incomplete_reason` using these literal strings:

| `incomplete_reason` | When | Required handling |
|---|---|---|
| `budget_cannot_fund_reconnaissance_and_reserves` | the gate of section 7 fails (four baseline recon calls, the profile's critic calls, at least one verifier) and the user keeps the same budget, scope and profile after being asked | launch no agent; report that no audit pass ran |
| `critic_budget_exhausted` | later facts consume the reserve held for the final critic | launch no hunters, mark every planned unit `deferred`, make no complete-coverage claim |
| `validation_budget_exhausted` | surplus candidates or a material phase 5 replacement cannot be independently verified within a strict budget | stop hunting, validate in fingerprint order while budget lasts; keep each unvalidated fingerprint on a `candidate` unit with that unresolved reason; never in `findings.json`, never relabelled `needs_validation`; a partial report states this first and lists the fingerprints and units |

Ledger-unit deferral reasons (not run-level values): `budget_cannot_reserve_critics_and_validation` (section 7 item 5) and `quick_profile_final_critic` ([hunting waves](hunting-waves-and-critics.md) section 8). Independence unavailable at phase 5 has no fixed string: withdraw the record, leave the unit an unresolved candidate and write the reason in prose in the same field.

Never stop mid-phase, and never write prose that disagrees with the records.

Report order: profile, scope, budget spent against planned, commit, execution statement, prior-run use, deferred and out-of-scope coverage (plainly partial if quick, scoped, budget-limited or incomplete); one-paragraph posture; confirmed-findings table (severity, boundary, observed result); each confirmed finding with trace, bounded reproduction in the target's native interface (a call, a fixture, a command, a rendered policy, not always HTTP), conditions, result, impact and smallest fix; a separate NEEDS VALIDATION list (trace, exact blocker, local next step, owner-observed check, no severity, no live-probe instructions); hardening notes and positive patterns; coverage counts and the final critic result. A clean run may have zero findings: say so with the remaining limits; do not invent low findings. Rejected records are not findings.

## 10. Anti-patterns

1. Checklist deviations presented as vulnerabilities.
2. Defense-in-depth advice with no reachable boundary violation.
3. Live or shared-environment testing where bounded local evidence would do.
4. Guessing provider, proxy, browser, identity or deployment behavior that source does not show.
5. Treating intended same-principal authority or self-impact as a boundary crossing.
6. Reporting a runtime effect stronger than the one observed.
7. Prose-only agent results that cannot be deduplicated or verified.
8. Re-reporting carried confirmed findings, or using them as examples that anchor the hunt.
9. Giving a severity to a `needs_validation` record.
10. Writing the report before independent verification, or letting prose and records disagree.
11. Claiming complete coverage from a wave or agent cap.
