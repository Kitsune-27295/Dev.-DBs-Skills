# Task review and re-review

Read when a reviewer checks one task of a plan, or checks a fix round. Put these rules in that reviewer's brief.

## Evidence and reading

- The diff is the reviewer's view: read the diff file once and do not re-run git; fetch the diff only if the file is
  missing. Do not open changed files separately unless a hunk is cut off, and say so then.
- Do not crawl the codebase: one focused check per concrete named risk (lock order, a changed contract, shared state),
  reporting both the risk and the check.
- Do not re-run the suite or tests the implementer already ran on the same code. Run a focused test only for a specific
  doubt no existing run answers; avoid package-wide suites, race detectors and high-count loops, and recommend heavy
  validation instead. A reviewer that cannot run commands names the test it would run.
- Warnings or noise in reported test output are findings.
- Truncated or missing evidence: re-read the file at its path, then report a gap. Do not regenerate it by re-running.

## What the brief must not do

- No open-ended directives ("check all uses", "run race tests") without a concrete, task-specific reason.
- No asking the reviewer to re-run tests already run on the same code.

## Judging

- Check that the task's edge cases are covered by tests.
- Each file has one responsibility, and units can be understood and tested on their own.
- The implementation follows the plan's file structure.
- Flag new large files or big growth caused by this change, not pre-existing size.
- A stated design rationale never lowers a finding's severity.
- Important means the task cannot be trusted until fixed: fragile behavior, a missed requirement, duplicated logic
  blocks, swallowed errors, tests that assert nothing. Broader coverage and polish are minor.
- A defect the plan itself mandates is still reported as important, labelled plan-mandated, for the user to decide.

## Report

- A passing check that would be a bare "yes" also cites file and line.
- Task review: the requirements verdict, then strengths, then issues, then the quality verdict.
- Re-review: start with the first finding's verdict. Every line is a verdict, a finding with file and line, or a check
  run; no preamble or narration.
