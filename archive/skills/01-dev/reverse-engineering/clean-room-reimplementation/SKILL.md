---
name: clean-room-reimplementation
description: "Rebuild software's observable behaviour from observation: triage the original's licence (clean room only when needed; not legal advice), write the observable contract, capture a golden baseline before any code, split observers from builders when the licence demands it, then compare with an oracle tested with deliberate failures (sealed expectations, zero tolerance for exact outputs, declared thresholds otherwise). Keeps an obligations ledger, labels claims by evidence, stops on measurable limits, records fixed original bugs. Not for porting a readable codebase (`codebase-migration-protocol`), change impact (`blast-radius`), REA tool-driven investigation (`reverse-engineer-anything`), or Craft Anything's loop (`craft-anything-rebuild-workflow`). Use when asked to clone, recreate or reimplement an app, site, game, file format or protocol from how it behaves (screenshots, samples), to prove a rebuild matches the original even if you may read its source, or whether clean room is needed."
---

# Clean-room reimplementation

One idea: **rebuild from what the original does, not from what it contains, and call the result "matching" only after an oracle that you have seen fail says so.**

Role: coordinator and comparator. Observer, builder and clean-context reviewer are separate roles (step 3). This is engineering practice, not legal advice: the licence, the terms of use and a lawyer decide what is allowed.

> **Boundary.** `codebase-migration-protocol` ports a codebase you can read, bottom-up, with A/B parity; its oracle-verification detail (seeds, bisecting the first diverging step) lives there, so this skill only points to it. This skill starts earlier and applies more widely: decide whether clean room is needed, define what "the same" means from the outside, and rebuild when you may not, or need not, read the source. `reverse-engineer-anything` teaches REA tool-driven investigation; the method here needs no REA. `blast-radius` finds what a change breaks; `architect` shapes the new design; `benchmark-checklist` vets speed claims.

## Use cases

| Request | Go to |
|---|---|
| "Clone / recreate / reimplement X from how it behaves" | Steps 0 to 10 |
| "Do I need a clean room for this?" | Step 0 and the licence reference |
| "Prove my rebuild matches the original" | Steps 2, 5, 6 |
| "My comparison passes but I do not trust it" | Step 5 and the oracle reference |
| "Set up folders and goldens for a rebuild" | The setup reference |
| "I am allowed to read the source, port it faster" | Step 0 (port by reading), then steps 2, 5, 6 still apply |

## 0. Decide the mode before touching the original

Check the original's licence and terms, then record the mode, the licence text or URL, the date and who decided. Full table, copyleft and unclear cases, attribution duties: [references/licence-triage-and-modes.md](references/licence-triage-and-modes.md) (read in step 0, and before any Deep work).

| Situation | Mode |
|---|---|
| Source available under MIT, Apache-2.0 or a similarly permissive licence | **Port by reading**: allowed with attribution and notices kept; clean room is optional. Steps 1, 2, 5 to 10 still apply |
| Proprietary, no licence, licence forbids it, terms forbid inspection, or you cannot tell | **Clean room** (default): observers and builders separated, nothing inside the original is read by builders |
| Copyleft (GPL family) and the new work must not inherit it | Clean room, and ask the owner before anything else |
| You will read internals (code, decompilation, scripts, files) for private use only | **Deep**: a declared mode, no clean-room claim, never shipped as clean room |

Also stop and ask when the work would circumvent DRM, a login, anti-cheat or any protection: that is outside this skill. Authorization to inspect is not authorization to run, intercept or change the original.

Done when: the mode, its evidence and the decision-maker are written in the ledger header.

## 1. Define the observable contract

List every surface a user or a program can see: screens and states, files and formats, protocols, command-line output and exit codes, errors, timing only where it is part of the behaviour. For each surface give how it is observed, its **exactness class** and what is out of scope (logins, payments, assets, copy, branding; the original's code and text are never copied).

| Class | Meaning | Comparison |
|---|---|---|
| exact | deterministic, bytes or values | zero tolerance |
| thresholded | non-deterministic or perceptual (layout, similarity, timestamps, ids, ordering, floats) | a metric and a threshold **declared now**, with noise masked and listed |
| informational | guides refinement, never decides pass | reported only |

Declare a metric and threshold for **every** non-deterministic field, not only floats: a timestamp, a generated id, an unordered list or a layout each needs its own rule, or its noise either fails the exact check or hides a real difference.

Done when: every surface has a class; nothing is "similar" without a metric.

## 2. Capture the golden baseline from the original, before writing anything

Run the original, store inputs and outputs **outside the builder's source tree**, hash them, and record the original's identity (version, SHA-256, environment, command lines, seeds). Run it twice and list what differs between runs: that is the noise mask. Include malformed, boundary and negative cases, and capture constants and data, not only code paths. Folder layout, identity template, Windows and WSL notes, plan B without Python: [references/setup-and-boot.md](references/setup-and-boot.md) (read before the first capture).

For a website or other moving target, the capture is the baseline, not the live original; a re-capture is a new baseline version.

Done when: baseline files are hashed, the identity record exists, noise is listed.

## 3. Separate observers from builders when the licence demands it

| Role | Sees | Writes | Never |
|---|---|---|---|
| Observer | the original (running or its binary or site) | behaviour specification, goldens | builder code |
| Builder | the specification and the goldens it is given | the new code | the original, its install, its source |
| Reviewer (fresh context) | specification, new code, diff | leak findings | the builder's chat history |

Clean room is a rule about what the tooling offers and refuses, **not an operating-system sandbox**: an agent still acts as the user. What must hold has to be enforced by a check or a permission rule (a deny rule on the original's folders for the builder, separate working directories, separate sessions), tested for the allowed and the denied case. A prose instruction enforces nothing. A mode must also travel with everything the builder can start: a helper tool that offers a "deep" switch lets the builder step out of clean room. Real case and the tests to run: [references/lessons-from-real-failures.md](references/lessons-from-real-failures.md) (read when designing the separation).

One agent alone cannot be both sides in one context. Either run two sessions with a handoff file, or declare Deep (step 9) and drop the clean-room claim.

Done when: the handoff is a written specification with no code, assets or text copied, and the denied case was tested.

## 4. Rebuild, smallest slice first

Build one contract surface at a time. Ask the builder to expose measurable hooks (a deterministic output mode, a self-test, a screenshot flag) so verification never depends on looking. Drawing something is not the same as it working; see the gotchas.

## 5. Build the oracle, then test the oracle

1. Split goldens into a **development set** the builder may see and a **held-out set** it does not. Seal the held-out expectations before anything is revealed:

   ```
   python scripts/seal_oracle.py seal --root <work> --out <work>/oracle/SEAL-heldout-v1.json --note "<original version>" baseline/<run>/heldout
   python scripts/seal_oracle.py verify <work>/oracle/SEAL-heldout-v1.json --root <work>
   ```

   **run** `scripts/seal_oracle.py` (do not read it; `--selftest` first). It proves the files did not change since sealing; it cannot prove you had not looked earlier, so record the order in the ledger. A held-out set that has been revealed is burned: derive a fresh one.
2. Compare by class: exact is zero tolerance; thresholded uses the metric and threshold from step 1; unknown or uncomparable never counts as pass.
3. **Make the oracle fail on purpose** before trusting a pass: change one fact (a constant, a byte, an ordering, a dropped case), confirm the oracle rejects it, restore, confirm it passes. Log each mutation and its result. An oracle that has never failed is not evidence.
4. The oracle must be independent of the builder: a tool label, a mock or another projection of your own analysis proves nothing about the original. Keep acceptance outside code the candidate can edit. Equal size or "closer than before" is diagnostic, not acceptance.

Details (comparison pitfalls, float and data checks, thresholds, mutation catalogue): [references/oracle-and-comparison.md](references/oracle-and-comparison.md) (read in step 5). Seeded A/B parity and first-divergence bisecting: `codebase-migration-protocol`.

Done when: at least one mutation per exact check failed the oracle as intended, the held-out seal verifies, and the pass criteria are written down.

## 6. Keep an obligations ledger

One row per claimed behaviour: id, class, **unique owner**, fixtures, verifier, status, evidence, unknowns. `verified` needs a unique owner, the fixtures and a verifier whose authority is comparable to the original observation, with the result recorded. Static reading only yields candidates. `blocked` and `out-of-scope` never count as verified. Template, status rules, closure counting: [references/obligations-ledger.md](references/obligations-ledger.md) (read in step 6 and when reporting coverage).

## 7. Label every claim

Each claim is **observation** (seen, with evidence id, file and hash or command), **derived** (computed from observations), **inferred** (a judgement, say on what) or **unknown**. Missing evidence is unknown, never absence: "I did not find it" means "my search did not find it"; say how far you looked. Inspected is not executed: reading code or a binary never proves it ran. Names come from evidence, otherwise a neutral name.

## 8. Stop on measurable limits, refine one change at a time

Declare before the first build: maximum refinement rounds, maximum consecutive turns without a changed file, maximum consecutive failing checks, and a budget (unknown cost counts as budget reached). Starting values, which counters must survive restarts and retries, and what the observed product used: [references/stop-and-refine.md](references/stop-and-refine.md) (read in step 8).

Each round: pick the first failing check a builder change can fix, change one thing, rerun the whole sealed set, record the result. When a limit trips, stop, report the best state and the unknowns; raising a limit is a recorded decision, never a quiet one.

## 9. Record deliberate divergences and Deep mode

A fix of the original's bug is a **divergence**: record the original's behaviour (baseline evidence), why it is a bug, the new behaviour, a regression test that pins the new behaviour, and an expected-difference entry so the oracle flags every other difference. Default is bug-compatible. Template: [references/stop-and-refine.md](references/stop-and-refine.md).

**Deep** reads the original's internals for private use. Declare it in the ledger header, keep Deep captures apart from clean-room ones, copy nothing (code, assets, text), and make no clean-room claim for the result; it cannot be turned into clean room later in the same context. What else changes: [references/licence-triage-and-modes.md](references/licence-triage-and-modes.md).

## 10. Report

Open with the mode and licence decision; then the contract, baseline id and hashes, the oracle's mutation results, ledger counts by status, divergences, the stop reason, and a **Not checked** line. Say plainly what was inspected but not executed.

## Gotchas

- An "exact" comparison that never read the data behind a reference passed source `0.0` against `128.0`; after repairing an oracle, re-audit what it accepted ([references/lessons-from-real-failures.md](references/lessons-from-real-failures.md), section 1).
- A passing check on an empty set, a missing engine or "nothing is open" can be vacuous. Count what was compared.
- Clean room is not a sandbox, and a prose rule is not a control. See step 3.
- Tuning probes after seeing the oracle's failures overfits to it. New probes go into the development set; acceptance uses a fresh held-out set.
- A passing count says nothing about correctness. Report what the checks cover.
- Screenshots and "it compiles" are not behaviour. Require the contract's own hook.
- Platform effects (line endings, case-insensitive paths, locale, timezone) change goldens. Record the environment with them.

## Quick Decision Checklist

- [ ] Mode and licence decision recorded, with who decided (step 0)?
- [ ] Every contract surface has a class, a metric and a declared threshold (step 1)?
- [ ] Baseline hashed and stored outside the builder's tree, noise listed (step 2)?
- [ ] Separation enforced by a check and its denied case tested, or Deep declared (step 3)?
- [ ] Held-out set sealed before any reveal, seal verified (step 5)?
- [ ] Each exact check failed on a deliberate mutation at least once (step 5)?
- [ ] Every `verified` row has a unique owner, fixtures and a comparable verifier (step 6)?
- [ ] Limits declared up front and counters survive restarts (step 8)?
- [ ] Fixed original bugs have a regression test and an expected-difference entry (step 9)?
- [ ] Report says what was inspected, what was executed, and what was not checked?

## Deep references

- [references/licence-triage-and-modes.md](references/licence-triage-and-modes.md): licence cases, attribution, copyleft, roles, Deep mode. Read in step 0 and for any Deep work.
- [references/setup-and-boot.md](references/setup-and-boot.md): folders, goldens outside the tree, original identity record, Windows and WSL, plan B without Python. Read before the first capture.
- [references/oracle-and-comparison.md](references/oracle-and-comparison.md): sealing workflow, exact versus thresholded, mutation catalogue, independence. Read in step 5.
- [references/obligations-ledger.md](references/obligations-ledger.md): ledger template and closure rules. Read in step 6.
- [references/stop-and-refine.md](references/stop-and-refine.md): limits, counters, refinement loop, divergence record. Read in steps 8 and 9.
- [references/lessons-from-real-failures.md](references/lessons-from-real-failures.md): the float-literal oracle failure, the mode-escape and the other cases, with sources. Read when designing the separation or the oracle.
- [references/sources.md](references/sources.md): sources, licences, what was not adopted. Read when auditing provenance.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss prompts. Read when editing the description.
