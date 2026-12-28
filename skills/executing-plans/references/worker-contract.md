# Implementer and reviewer contracts

Read when writing a dispatch for an implementer, a task reviewer or a re-reviewer.

## Implementer

Tell it:

- The plan header's global constraints bind it, the rest of the header is background, and the task section is its requirement.
- Ask before starting when requirements, approach or dependencies are unclear.
- Follow the file structure the plan defines and the codebase's patterns. If a new file grows beyond the plan's intent, stop and report `DONE_WITH_CONCERNS`; do not split it without plan guidance. Edit a large or tangled existing file carefully and report it as a concern.
- Commit only where the project's rules allow it.
- Escalate with `BLOCKED` or `NEEDS_CONTEXT` rather than guess.
- A choice it can undo, inside its task, it makes itself and then states what it chose and why in the report, without putting a question to the person. What cannot be undone or changes the requirement is escalated.

Before reporting it reviews its own diff and fixes what it finds:

- **Completeness:** every spec requirement and edge case is handled.
- **Names:** they say what things do, not how.
- **Discipline:** nothing beyond what was requested.
- **Tests:** they check behavior, and their output has no stray warnings.

The report file states what was implemented (or attempted, if blocked), tests with commands and output (failing before and passing after where test-first applied), files changed, self-review findings and concerns. The returned message is under 15 lines: status, commits or changed files, one-line test summary, concerns and the report file path.

## Task reviewer

Inputs: the brief, the report, the review package (diff with 10 lines of context, so changed files need not be opened) and the constraints.

- The constraints block carries only this project's requirements copied verbatim (exact values, formats, stated relationships), not process rules the reviewer's instructions already hold.
- The review is read-only, and the report is a claim to check, not evidence. It does not re-run tests the implementer ran on the same code.
- **Spec compliance:** missing, extra, or misunderstood (the right feature built the wrong way, or the wrong problem solved).
- **Task quality:** tests assert behavior, errors handled, clear structure.
- Every finding has severity and `file:line`. What the diff cannot show is listed as unverifiable. Do not widen the search to chase it.
- In a batched brief, a listed file with no change in the diff is a Missing finding.

## Re-reviewer

Inputs: the brief, the open findings verbatim, the report file, the fix base, the head and a diff file of the fix only.

- Each finding is `ADDRESSED` or `NOT ADDRESSED`. `ADDRESSED` needs `file:line` evidence that the defect no longer exists; an attempt does not count.
- New breakage in the fix diff is reported with severity and `file:line`, or "None".
- Issues outside the fix diff are listed apart and do not block; the controller ledgers them for the final review.
- It ends with a round verdict listing the findings still open.
