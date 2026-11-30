# Reconstruction Ledger, Coverage and Verification

Read when you rebuild a behaviour from a spec and must show, claim by claim, that the rebuild matches. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. When to use

After the spec exists ([behaviour spec](../behaviour-spec-and-provenance.md)) and the builder has started. This file adds the obligation ledger (what must be true), coverage (what is still missing) and verification (what the comparison proves). The parity loop itself is [parity check](../parity-check-and-refine-loop.md).

## 2. Obligation ledger, without the engine

One row per claim the rebuild must satisfy, in [assets/rea/reconstruction-obligation-ledger.md](../../assets/rea/reconstruction-obligation-ledger.md):

| Column | Meaning |
|---|---|
| ID, Claim | Stable id and the behaviour in one sentence |
| Basis | `observed:<id>`, `documented:<ref>`, or `static:<id>` (a candidate from a graph or string) |
| Owner | Exactly one module or function that implements it |
| Type | The parser or data type it needs, or `n/a` |
| Cases | `passing/required` fixtures drawn from the original's measured behaviour |
| Verifier | A check that names the obligation id |
| Status | open, closed, failed, unknown, excluded |
| Needed | What would close it, or why it is excluded |

Rules: a claim closes only with a single owner, its type, every required case passing, and a verifier that cites its id. Static graph facts create CANDIDATE obligations only. An empty ledger is `unknown`, never "done". Contradictions, duplicate owners and unresolved dependencies keep it open. Check with `python -I scripts/rea_obligation_ledger_lint.py LEDGER.md`.

## 3. With the REA tools

- `build_reconstruction_obligation_ledger`: input is an exported evidence bundle, reviewed obligations you wrote, and a manifest of bindings (owner, type, case fixtures, verifier). Output is a deterministic list. Application-graph and process-capture records generate candidates automatically; add reviewed obligations for anything they miss. Proof must bind to the exact owner implementation digest and obligation revision. An empty request returns an unknown ledger, which is the right answer for no evidence.
- `evaluate_reconstruction_coverage`: a coverage workspace with a boundary, its required surfaces and claims, dependency closure, authority table and package proof yields a status, reasons and recommended probes. Missing reachable dependencies keep closure partial. Residual unknowns use their latest revision: resolved ones stop blocking, reopened ones block.
- `verify_reconstruction`: a finite typed spec checked against retained comparison evidence. A pass covers only the declared claims; residual unknowns scoped to a dimension block the overall result. Not global equivalence.
- Prompt `verify_reconstruction` walks the same steps. `import_managed_reconstruction` and `verify_managed_native_boundaries` serve .NET: [managed](managed-dotnet-jvm.md).

**Authority must match** (public docs, check your version): a claim about the shipped artifact is proven by shipped-artifact evidence (observed or derived); a controlled-replay claim needs observed replay; a live-observation claim needs replay or external-service observations; an inference alone cannot promote itself. A passing verifier citing only inference returns `unknown`.

## 4. Method (playbook)

1. Locate the function and its entry conditions; read instructions, not only decompiled text.
2. Collect callers, data constants and tables (exact bytes, width, endianness).
3. Write input, condition, output, effect into the spec with provenance per value.
4. Reimplement from the spec only (builder never sees the artifact): [separation](../observer-builder-separation.md).
5. Build a case corpus from the original's measured outputs; include boundary values. Prefer thousands of cheap deterministic cases to a few hand checks when the original is deterministic.
6. Differential test: original versus rebuild on every case; unmeasured cases stay unknown.
7. Refine at most three rounds, never weakening a check. Public REA case studies (sound panning, bullet patterns, clipboard messaging, login code, a puzzle, a long game reimplementation) all follow locate, instruct, constants, rebuild, differential test, bounded autonomy and checkpoints; your use boundary decides whether to copy that scope.

## 5. Evidence and ledger rules

- Verification claims name: spec version, case count, what comparison authority produced the expected values, and which dimensions are excluded.
- Do not reproduce protected code or assets; derive from behaviour and attribute inspirations.
- Keep the obligation ledger and the findings ledger linked by ids.

## 6. Effects-ladder level

Building and testing your own code: no rung. Producing the original's expected values may need rung 2 (a controlled run): [runtime](runtime-instrumentation-frida-gdb-rizin.md).

## 7. Pitfalls

- Closing an obligation on a string match.
- A verifier that passes because it checks a subset silently.
- Mixing cases measured on different builds of the original.
- Counting excluded obligations in the pass rate.

## 8. Report snippet

> Obligations: `<n>` total, `<c>` closed, `<o>` open, `<f>` failed, `<x>` excluded (reasons listed). Coverage `<status>` for boundary `<id>`. Verification covers claims `<ids>` over `<n>` cases against `<authority>`; residual unknowns `<list>`. No claim of global equivalence.

## 9. Legal and safety

A passing ledger documents provenance; it is not a legal defence and not a security verdict. Rights to rebuild come from the gate: [use boundary](../authorization-and-use-boundary.md).
