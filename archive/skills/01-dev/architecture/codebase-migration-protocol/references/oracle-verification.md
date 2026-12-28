# Oracle verification for parity checks

Read when: a Stage 3 parity check is about to be called "passed", a comparison tool says "equal", or a port is declared done and you need to know whether the check could have failed at all.

## Contents
- Why a green check is not yet evidence
- Seal before reveal
- Zero tolerance and declared epsilons
- Test the oracle with deliberate failures
- Vacuous passes
- Obligation ledger and statuses (pointer)
- Proof goes stale
- Reporting the verdict

## Why a green check is not yet evidence

Stage 3 compares legacy and port. This file covers the step before trusting that comparison: the oracle (the reference output plus the code that judges a candidate against it) is itself software, and it can be wrong in a way that always says "match". A port verified by a blind oracle is worse than an unverified port, because nobody keeps looking.

Treat every analysis, decompilation or reading of the legacy code as a derivation. It is a hypothesis about behavior. Only a run of the original (or a trusted external reference) is ground truth.

## Seal before reveal

1. Pin the target: record the hash, version and build of the legacy artifact the outputs come from. A different binary is a different target, so results do not transfer.
2. Produce the corpus and the expected outputs from the legacy run, then freeze them: write a manifest of hashes, commit or archive it, and make it read-only for the porting work.
3. Only after the freeze, run the candidate against it. Do not tune the candidate to the sealed set and then re-judge on the same set; that is fitting, not verification.
4. Keep the acceptance run outside the editable candidate: the comparer, the corpus and the verdict live in a place the code under test cannot change.
5. Practice that follows from the rule (own wording, not a quote of the sources): keep a second sealed set that nobody has looked at during porting and run it once at acceptance. If it fails where the first passed, the port was fitted.

Two references beat one. When both a legacy build and a written specification exist, check the candidate against both. Disagreement between the two references is a finding, not noise.

## Zero tolerance and declared epsilons

- For outputs the legacy system defines exactly (bytes, strings, integers, serialized records), any divergence refutes the port until fixed. Do not average, sample, or accept "close".
- Stage 1 lets you record intentional numeric tolerances. Keep that rule, with two additions: the tolerance is written down per output with its reason before the sealed run, and the oracle must be shown to reject a value just outside it (next section).
- A candidate that matches the reference size, line count or hash prefix has only passed a diagnostic. In the reference project a candidate of the right size still differed in hundreds of positions.
- An inconclusive outcome is a valid result. Report `INSUFFICIENT` or `NOT_DETERMINED` rather than converting "no divergence found" into a production claim.

## Test the oracle with deliberate failures

Before relying on a comparer, feed it candidates that must be rejected and confirm that each one is rejected.

1. For each rule the comparer claims to check, build the smallest wrong input that violates only that rule: a flipped bit, an off-by-one, a swapped field, a value just beyond the tolerance, a missing record, a reordered pair.
2. Run the comparer. A wrong input that passes means the comparer is blind to that rule. Fix the comparer, not the input.
3. Also mutate the fact under test in the real corpus (change one expected value), confirm the check fails, then restore it.
4. Put these rejection cases in the suite permanently, next to the accepted boundary case, so a refactor of the comparer cannot silently drop the check.
5. After a comparer fix, re-run every earlier acceptance. Old results stay valid as provenance but are not proof until re-checked.

A real case of an "exact" check that never read the data behind a reference is told in the skill `clean-room-reimplementation` (reference `lessons-from-real-failures.md`, section 1); the general lesson is that an exact check that does not read the literal values is not exact.

## Vacuous passes

Look for checks that cannot fail:
- A loop or `all`/`every` over an empty list passes. Assert the list is not empty.
- Two absent values compare equal. Assert presence before equality.
- Distinguish omitted, null, empty, zero and false in both outputs; a default can hide a missing field.
- An expectation of "nothing is open" also holds when the thing never started. Pair it with proof that the thing ran.
- A mock, a label produced by the tool under test, or another projection of the same tool is not an independent oracle. Compare with the real target or a format-aware independent reader.
- An accepted fixture proves your reader, not that the real loader accepts it. Pair every accepted boundary case with a rejected one.
- A skipped lane, a missing engine, a truncated or unsupported result never counts as a pass. In an aggregate, `fail`, `unknown`, `unsupported`, `truncated` and `skipped` can never become `pass`.
- A comparison tool that reports only items present on one side proves nothing about the rest, and one run on truncated input proves nothing about equality. A hash cannot show that two retained values are the corresponding objects.

## Obligation ledger and statuses

For a port with exact parity goals, keep a ledger of behavioral obligations (one row per claim, candidates from a static map of the legacy code only). Row template, status rules, who assigns a status and closure counting live in the skill `clean-room-reimplementation` (reference `obligations-ledger.md`); use them as they are, and keep the stale-proof rule below.

## Proof goes stale

Keep three checks apart: authenticity (the evidence is intact), authority (it has the kind the claim needs) and applicability (it describes the implementation and obligation revision being judged now). Bind each fixture and verifier result to the owner's digest and the obligation revision. When either changes, old proof stays as history and the row reopens until fresh proof exists. A new ledger digest means the ledger changed, not that a verifier ran again.

## Reporting the verdict

Record per claim: target hash and version, corpus and seed identifiers with their hashes, tool and compiler versions, the exact command, the result, and what was not checked. Say which claims are covered. A pass covers only declared claims and never equals global equivalence. Do not write "verified" for anything a check could not have failed.
