# Safety release gate

Read when adding tests or a deployment gate for clinical software.

## Suites

| Suite | Proves | Threshold |
|---|---|---|
| Decision support | every rule both directions, boundaries, missing input, engine failure visible | all pass |
| Privacy | cross-facility and anonymous access denied; no PHI in errors, logs, URLs, storage | all pass |
| Data integrity | signed records immutable, audit written, concurrent edits safe, no orphan or cascade loss | all pass |
| Workflow and integration | end-to-end flows, HL7 or FHIR including malformed input | threshold set by owner; every failure reviewed |

Do not mock the engine in integration tests. Prove each gate by seeding a violation and seeing it fail.

## Traps

- A test file that fails to load adds no tests, so a pass **rate** can read 100%. Check the runner's suite errors and
  fail when zero tests ran.
- `|| true` or a warning-only step lets a red run deploy.
- Jest 30 renamed `--testPathPattern` to `--testPathPatterns`: use the flag your version has and confirm the count.
- Skipped tests in a safety suite are failures.

## Gate on the runner's JSON (Jest)

Run `jest --ci --json --outputFile=results.json <paths>`, then `node gate.mjs results.json`:

```js
import { readFileSync } from "node:fs";

const r = JSON.parse(readFileSync(process.argv[2], "utf8"));
const problems = [];
if (!r.numTotalTests) problems.push("no tests ran");
if (r.numRuntimeErrorTestSuites) problems.push(`${r.numRuntimeErrorTestSuites} suite(s) failed to load`);
if (r.numFailedTests) problems.push(`${r.numFailedTests} failed`);
if (r.numPendingTests || r.numTodoTests) problems.push("skipped or todo tests");
if (!r.success) problems.push("runner reported failure");
if (problems.length) {
  console.error(problems.join("; "));
  process.exit(1);
}
```
