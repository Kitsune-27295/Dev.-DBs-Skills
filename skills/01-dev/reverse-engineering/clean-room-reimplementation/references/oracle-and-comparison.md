# Oracle and comparison

Read in step 5 of `SKILL.md`. The oracle is whatever decides "the rebuild matches the original": a comparison script plus the expectations it compares against. This file covers how to build one you can trust.

## Contents
- 1. The sealing workflow
- 2. Exact, thresholded, informational
- 3. Deliberate-failure tests (mutation catalogue)
- 4. Independence
- 5. Comparison pitfalls
- 6. Reading a result
- 7. Pointer to seeded A/B parity

## 1. The sealing workflow

Goal: the expectations were fixed before the candidate could be tuned to them.

1. Capture goldens from the original (step 2 of the skill).
2. Split them: a **development set** the builder may see, and a **held-out set** it may not.
3. Seal the held-out expectations. Record the manifest digest the script prints in the ledger, in a place the builder cannot write.

   ```
   python scripts/seal_oracle.py seal --root work --out work/oracle/SEAL-heldout-v1.json --note "original 3.2.1" baseline/run1/heldout
   ```
4. Build and refine against the development set only.
5. At acceptance: `python scripts/seal_oracle.py verify work/oracle/SEAL-heldout-v1.json --root work` must print `OK` before the comparison runs, and again after it.
6. Run the comparison against the held-out set once, record the result.
7. The held-out set is now revealed. If you need another acceptance run, derive a fresh held-out set from the original. Failed held-out cases move into the development set as regression cases.

The script proves files did not change after sealing. It cannot prove that nobody looked at the expectations earlier; the ledger records who had access and when. Never re-seal to turn a failure green; a deliberate change gets a new seal file and a reason.

## 2. Exact, thresholded, informational

| Class | Use for | Rule |
|---|---|---|
| exact | deterministic outputs: bytes, files, protocol frames, numbers, exit codes | Zero tolerance. Compare bytes (or canonical values) and report the first difference |
| thresholded | non-deterministic or perceptual outputs: rendered layout, timing, similarity of text | Name the metric, the threshold and the masks **before the first comparison**. Unknown, missing or uncomparable never counts as a pass |
| informational | guides refinement | Reported, never decides |

Thresholded checks:

- Declare the threshold in the ledger with a reason. Moving it afterwards is a recorded decision with a new version, not a tweak.
- Prefer two independent metrics and average them, or require both; one metric can be gamed by accident. Example from a rebuild tool: layout similarity by blocks and perceptual similarity, averaged per viewport width.
- Keep the noise mask from the baseline (see `setup-and-boot.md`, section 6) and report how much of the output it covers.
- A high score with "N comparisons not performed" is not a high score. Report both.
- Separate three things: the **score** that decides stopping, **informational** differences that guide the next change, and **claims** that must hold regardless of the score (no new errors, a required control exists).

For floating-point values, pick one rule and state it: exact bit pattern, or a declared absolute or relative epsilon with its reason. Never "close enough".

## 3. Deliberate-failure tests (mutation catalogue)

Before you trust a pass, make the oracle fail. For each exact check, apply at least one mutation from this list to the candidate or to a copy of the expectations, confirm the oracle fails with a clear message, restore, confirm it passes. Log: check id, mutation, expected failure, observed result, date.

| Mutation | Catches an oracle that |
|---|---|
| Change one constant or literal to a different value (for example `0.0` to `128.0`) | compares shape but not the data behind it |
| Flip one byte in the middle and one at the end of an output | truncates, or compares only a prefix or a hash of a prefix |
| Drop one case from the set | treats a missing case as a pass |
| Reorder outputs that should be ordered (and, separately, ones that should not) | ignores order, or demands order that is not part of the contract |
| Feed an empty input set | passes vacuously on an empty list |
| Swap two similar cases' expectations | matches by count, not by case |
| Change the locale, timezone or line endings | depends on the environment instead of the contract |
| Make the candidate print the expected text without computing it (a hard-coded stub) | accepts outputs without checking how they arise; add an input the stub has not seen |
| Remove the engine or tool the check needs | reports a missing tool as a pass |
| Slightly out-of-threshold value for a thresholded check | threshold is not actually applied |

An oracle that survives a mutation it should reject is broken; fix it, then re-audit everything it accepted since it was introduced.

## 4. Independence

- A label from the same tool that produced the candidate, a mock, or another projection of your own analysis is not independent evidence of the original's behaviour. Compare against the original's captured behaviour or an oracle that understands the format.
- A fixture the rebuild accepts proves your reader, not that the real consumer accepts it.
- Keep the final acceptance logic and expectations outside code the candidate can edit. A builder that can edit the comparison can pass it.
- Do not tune probes to the oracle after seeing it fail; new probes go to the development set.
- Probe by contrast: include a case that must be rejected next to one that must be accepted.

## 5. Comparison pitfalls

- **Cases owned elsewhere.** The data behind a reference (the `0.0` versus `128.0` case), equal size or count as a diagnostic, and a missing tool giving `unknown` are told once in `lessons-from-real-failures.md` (sections 1, 5, 6). The list of vacuous passes (empty loop, two absent values, omitted versus null versus empty versus zero versus false, mock as oracle) lives in `codebase-migration-protocol`, oracle verification.
- **Representation.** Compare canonical forms (decoded values) when the byte layout may legitimately differ, and bytes when the layout is the contract. Say which.
- **Partial results.** If the original finished some work before failing, the rebuild must keep the partial outputs; compare them.
- **Environment.** Compare under the same locale, clock and seed as the baseline recorded in `identity.json`.
- **Inspected is not executed.** A check that reads files but never runs the rebuilt program cannot claim run-time behaviour.

## 6. Reading a result

For every comparison report: what was compared (count and which), the class, the metric and threshold, the mutation results that justify trusting it, the seal verification output, and what was not compared. Do not print a percentage you cannot back with the compared count.

## 7. Pointer to seeded A/B parity

When both versions can be run over the same seeds, the staged A/B differential, first-divergence bisecting and bounded self-healing are owned by `codebase-migration-protocol`. Use that skill's procedure for the run; use this file for how to trust the oracle it relies on.
