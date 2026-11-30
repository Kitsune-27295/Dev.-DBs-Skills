# Connection Recovery and Failure Kinds

Read only after an observed failure: no tools, a dropped connection, a start failure, a limit error, or a target the reader refused. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. When to use

React to what you saw; do not pre-emptively diagnose. Keep the user's question in view, explain the blocker in one sentence and take the next listed step. Never silently broaden permissions, switch targets or change a setting the remediation did not name.

## 2. Connection and task recovery

| You observe | Meaning and next step |
|---|---|
| No REA tools in the session | Plugin install: check the client's plugin list and its MCP status; otherwise inspect registration with the read-only doctor. A skill alone does not register the server |
| Registration present, tools absent | Restart or reconnect the client; read the client's launch error. Doctor checks registration, not the live connection |
| Connection dropped | Retry that call ONCE, only if safe to repeat or known not to have started. If it may have changed the target or fails again, ask the user to restart the client. Do not run diagnostics for the drop itself |
| Server could not start | Retry once, then ask for a restart; run the doctor if tools stay missing. Never loop on an unchanged startup failure |
| `cleanup_incomplete` or retained cleanup owners | Retry that exact cleanup owner; do not start work needing those resources until it confirms release. Repeating the original call is not that retry |
| `resource_constraint` with retry allowed | Wait for the active job to finish, then retry within the reported limits. Do not restart to free a slot |
| `configuration_invalid` | If the error says a runtime setting: use `update_analysis_settings`. If it says a parameter: change the call's argument. Otherwise fix the named variable where the server starts, restart, re-run setup only if the registration must carry it |
| `invalid_request` | Correct the named fields from the current schema; do not repeat the call unchanged |
| Client asks for approval despite "never ask" policy | Tool approval is a client policy separate from server readiness. Use the approval flow, or report the blocked operation; do not retry the rejected call or relabel effects as read-only |
| Host timeout shorter than server deadline | The client gives up first: raise the client's tool timeout, not a server limit |

Tool-name prefixes belong to the client: search the actual tool list and the server association before concluding a tool is absent.

## 3. Target failures

When a reader cannot use a file, `details.failure_kind` is the machine id: branch on it, not on message text.

| `failure_kind` | Meaning | Action |
|---|---|---|
| `selection` | The request names something that is not a valid target here | Fix the request |
| `unrecognized` | No reader recognizes the bytes | Choose another operation or reader |
| `unsupported` | Known format, unsupported version or variant | Another operation or provider; record a Gap |
| `malformed` | Bytes break the format's own rules | Another or well-formed copy |
| `truncated` | Bytes end before a declared structure | Re-acquire the complete file |
| `integrity` | Bytes contradict a declared digest | Fresh copy, or keep the observed bytes with the record-and-continue policy where offered |
| `conflict` | Inputs parse but disagree | Select inputs that belong together |
| `changed` | The file changed during the read | Retry once it is stable (backoff) |
| `access` | Host permissions deny the read | Fix access; do not copy the file elsewhere without the owner's consent |
| `io` | Read failure | Retry with backoff or check the medium |

Coarse `code`/`category` and a `retry` hint (none, after change, backoff) accompany each; the exact mapping is from public docs: confirm against the connected version.

## 4. Recording failures

Each failure that changes coverage becomes a Gap row: what was attempted, the failure kind, and what would resolve it (other reader, complete file, access). A refused reader is not evidence that the property is absent.

## 5. Effects-ladder level

Recovery steps (restart, setup repair) change the client, not the target. Retrying a call that may have mutated a device or process is rung 2 or 3: check the previous state first.

## 6. Pitfalls

- Looping through setup because tools are absent.
- Re-running an unchanged call after `invalid_request`.
- Treating `unsupported` as "clean".
- Raising a limit nobody recommended.

## 7. Report snippet

> Blocked at `<operation>`: `<failure_kind or code>`; action taken `<step>`; coverage affected `<what>`; ledger Gap `<id>` with resolution `<what would close it>`.

## 8. Legal and safety

Do not work around an `access` failure by taking the file from somewhere you may not read. Never put credentials into recovery commands or notes.
