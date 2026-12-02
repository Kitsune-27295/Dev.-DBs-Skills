# Agent run failures: capture and triage

Last verified 2026-12-01. Own method; ideas only from an observation sheet, no text reused. Sources: [sources.md](sources.md). Read when the thing that failed is an AI agent session, not application code. Phase 1 to 6 of `SKILL.md` still govern the fix.

## 1. Failure record (fill before theorizing)

| Field | Write |
|---|---|
| Goal | What the run was asked to achieve, in one sentence |
| Last good step | The last action whose result you can verify (not the last one the agent claimed) |
| Observed repetition | What repeats, how many times, with which arguments |
| Environment assumptions | Working directory, branch, tool availability, credentials, time limits, model and context size, each marked verified or assumed |

Redact secrets in the record (see Redact in `SKILL.md`). A field you cannot fill is a finding.

## 2. Typical symptom, usual cause, first check

| Symptom | Usual cause | First check |
|---|---|---|
| The same tool call repeats with the same arguments | No progress signal; the result is ignored or misread; an error is swallowed | Compare consecutive results; add a cap and a "changed since last call" test |
| Answers degrade or forget earlier instructions late in a session | Context overflow or compaction dropped something | Inspect context size at the failure; reload the needed fact from a file instead of memory |
| Rate-limit errors (HTTP 429) that grow worse | Automatic retries without backoff multiply the load | Count retries per minute; add exponential backoff with jitter and a retry budget |
| Files not found, edits land elsewhere, tests run in the wrong project | Wrong working directory or wrong checkout | Print the working directory and branch at the failing step |

The table lists usual causes, not proof: confirm one with a probe (Phase 3 and 4) before acting.

## 3. No invented recovery

Never report that an agent "self-healed", recovered or was fixed unless the recovery action was actually executed and its result observed in this session. A plan to retry is not a retry; say "not executed" and name the step that would run it.
