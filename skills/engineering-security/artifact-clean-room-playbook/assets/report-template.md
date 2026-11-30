# Artifact study report: (target name)

This is the shipped template for the skill's final write-up. Scrub the finished report with `python -I scripts/secret_path_scan.py REPORT_FOLDER` before it leaves the machine. Do not attach the artifact, extracted code or raw captures.

## 1. Identity and authorization

- Target identity: (line from `artifact_fingerprint.py`)
- Gate: (right, purpose, effects allowed, outcome)
- Tools and versions: (each, pinned)
- Scope and tier: (what was in and out, static only or highest rung reached)

## 2. Answers

| Q | Question | Status | Answer in one sentence | Rows |
|---|---|---|---|---|
| Q1 | (question from the request) | answered, partial or unresolved | (answer, no more certain than its rows) | F1, F2 |

## 3. Findings ledger

(The ledger table, or a link to the ledger file. It must pass `ledger_lint.py`.)

## 4. Gaps and effects not exercised

- Gaps: (each with what would resolve it and the authority needed)
- Not exercised: (execution, instrumentation, network, devices, accounts; say which rung was never climbed)
- Search boundaries: (what was sampled, what was skipped, what was truncated)

## 5. Rebuild and parity (only if a rebuild was done)

- Spec: (path, provenance check result)
- Separation: (who observed, who built, who verified, how contamination was checked)
- Parity: (matrix summary: passed, failed, unknown; rounds used; why the loop stopped)
- Licences and asset provenance: (table link)

## 6. Release exposure (only for an own build)

(Fixed check ids with status, observation, coverage and inapplicable list. No grade.)

## 7. Next steps

| Step | Needs | Owner |
|---|---|---|
| (action) | (permission, environment, tool) | (who) |

## 8. Status

State one: complete for the stated questions; partially complete (list the open ones); blocked (name the missing authority or input). Never round up.
