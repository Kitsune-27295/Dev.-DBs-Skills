# Bounded capture plan

Use before any rung 2 or 3 run: a browser scenario, a process capture, a Frida or debugger session. It is the rung request from `references/effects-ladder-and-safe-execution.md` plus the fields each capture kind needs. If a line is blank, the run is not ready. Gate: `references/rea/runtime-instrumentation-frida-gdb-rizin.md`.

## Common fields

| Field | Fill in |
|---|---|
| Question (one) | |
| Why static analysis cannot answer it (the ledger Gap) | |
| Exact target and hash; arguments; input files | |
| Environment: VM or container id, snapshot taken, no secrets, no personal folders, network policy (none, loopback, allow-list) | |
| Expected result and failure signal | |
| Stop condition: time, output size, first occurrence | |
| Cleanup proof: processes gone, writes reverted, snapshot restored | |
| What the result will not prove | |
| Permission: who said yes to executing this target, when | |

## Browser scenario (declarative)

Validate offline before running. Connect mode navigates to the start URL and can discard page state; launch mode starts its own browser. Only a disposable, seeded instance for any step that writes.

```json
{
  "browser": { "mode": "launch", "executable_path": "<path to a browser you installed>" },
  "start_url": { "url": "http://127.0.0.1:3000/login" },
  "secrets": [ { "secret_id": "user_password", "environment_variable": "APP_PASSWORD" } ],
  "capture": { "network": { "request_body": false, "response_body": false, "header_values": false } },
  "actions": [
    { "step_id": "open", "action": "goto", "timeout_ms": 15000 },
    { "step_id": "wait-ready", "action": "wait_for", "timeout_ms": 15000,
      "locator": { "kind": "css", "selector": "form" }, "state": "visible" }
  ]
}
```

Field names above follow the public scenario docs as read; verify against the installed schema. Keep body and header capture off unless the question needs them, then redact.

## Process capture

| Field | Fill in |
|---|---|
| Command and arguments (redact secrets) | |
| Environment variables set (names only) | |
| Dry run plan reviewed first (yes or no) | |
| Interactions scripted (keystrokes, delays) | |
| Files and paths watched | |
| Finalization wait | |
| Not a sandbox: what the process could still touch | |

## Instrumentation session

| Field | Fill in |
|---|---|
| Tool and version (Frida, GDB, Rizin, LLDB) | |
| Attach or spawn; program or pid | |
| Script or commands, read before running | |
| What the script may change in the target | |
| How the session is closed, and that closing is not killing | |

## Result record

- Observed: (events with ids, bounded: yes or no)
- Hypothesis outcome: (supported, contradicted, undecided)
- Not exercised: (paths, inputs)
- Cleanup done: (evidence)
