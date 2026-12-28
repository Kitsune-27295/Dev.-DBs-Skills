# Parity for a port

Read when code moves to another language, runtime or framework, or a subsystem is rewritten and must behave as before. A check that cannot fail is the main risk: a port verified by a blind comparison is worse than an unverified one, because nobody looks again.

1. **Before running an unfamiliar legacy codebase,** show the user the build and run commands and the folder, unless already authorized.
2. **Freeze golden outputs from the old system first.** Record its version or hash, run representative and edge inputs, save outputs (and time and memory if performance matters) outside the tree being edited, with hashes. Reading the old code gives a hypothesis; only a run is ground truth. Prevents: expectations copied from the new code. Without this baseline there is no parity claim, and the port waits for it.
3. **Declare tolerances per output, with the reason, before the first comparison.** Exact outputs (bytes, strings, integers, records) allow no difference. Prevents: widening the tolerance until it passes.
4. **Prove the comparer can fail:** feed it a changed value, a missing record, a swapped field, a value just outside tolerance. Each must be rejected; keep these cases in the suite.
5. **Fail on an empty comparison.** Assert the number of inputs and records compared, and presence before equality: two absent values are equal, and a loop over nothing passes. Keep omitted, null, empty, zero and false distinct. A skipped or truncated case is not a pass, and a matching count or size is only a hint.
6. **On divergence, find the first differing input or step,** not the difference in totals. Legacy bugs you keep or fix on purpose are listed; none changes silently.
7. Do not tune the port to the golden set and call that proof. Where the cost of error is high, keep a second set unseen until acceptance.
8. Optimize only after parity, then run the comparison again on the optimized build.

Report the old version, the input set, the exact command, the result and what was not covered. A pass covers only those inputs.

## Reading a format another tool owns

A reimplemented reader of a format that another program defines is compared with that program on seeded, mutated inputs. It reads each one the same way or refuses it.
