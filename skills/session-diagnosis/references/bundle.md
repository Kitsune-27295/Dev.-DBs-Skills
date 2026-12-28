# Export bundle

Built only on the user's request.

## Level first

Ask, saying what each includes:

| Level | Tool-result bodies |
|---|---|
| skeleton | none; each becomes `[tool result: <tool>, <bytes> bytes, exit <code>]` |
| evidence | only for cited events, with the commands and results the findings need |
| full | all |

## Files

`README.md`, `report.md`, `case.md`, `environment.json`, `timeline.md`, `findings/<dimension>.md`, `transcripts/<session-id>.md`, `scrub-log.md`.

- Transcripts are condensed per-turn renderings, never raw JSONL.
- Keep original line numbers as `[L<n>]` markers so citations resolve inside the bundle.

README content:

- Header: session, host and version, tooling version or sha, redaction level, build time.
- Every version and environment field labeled historical evidence, unverified snapshot, current observation or unknown, with its location.
- What it is: what happened, with evidence; no diagnosis and no proposed fix.
- Reading order for the recipient: report sections 1 and 2, then 7 and its evidence lines, then the matching transcript turns.
- A finished bundle replaces producer instructions with actual results.

## Scrub, check, deliver

1. Run the scrubber, then a separate auditor ([redaction.md](redaction.md)), repeating both until the audit returns CLEAN. After three rounds without it, stop, report the open misses and build no archive.
2. Check each material finding using only the bundle: the citation resolves and the content supports the claim. A path and line that exist are not enough.
3. Reconcile report, case, environment, findings, README and drafts; recount the scrub log and remove stale export statements.
4. Report two separate outcomes: privacy audit (CLEAN or open misses) and evidence support (supported or limited, which findings and why).
5. If content changes after a check, repeat the affected checks.
6. Show the scrub log, file list and both outcomes. Create the archive (`zip -r` or `tar -czf`) only after approval.
7. Archive exactly the reviewed files and verify that the archive matches them. Record delivery outside the bundle, not inside the approved contents.
8. Give the archive path, say what it contains, point to the scrub log, warn that scrubbing can miss things and is not an exhaustive privacy certification, and ask the user to review every file before sharing.
