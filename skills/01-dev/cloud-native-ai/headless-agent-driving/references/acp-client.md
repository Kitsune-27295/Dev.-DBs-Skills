# ACP client (Agent Client Protocol) for headless driving

Read when driving Copilot, Grok, Kimi or any agent that speaks ACP over stdio. Facts come from one orchestrator's client (read December 2026, protocol version 1 as that client sends it). Verify field names against the agent you run; the agent's `initialize` reply is the authority on what it supports.

Contents: 1 Transport; 2 State machine; 3 Messages the agent sends back; 4 Permission requests; 5 Errors; 6 Resume and lost sessions; 7 Model discovery; 8 Design advice.

## 1. Transport

- JSON-RPC 2.0, one JSON message per line on the agent's stdin and stdout, each ending `\n`.
- stderr is for diagnostics only; keep the last 20 lines for error reports.
- One process serves a whole conversation. Give it a long deadline (the analysed client used 24 h), a stdout cap (4 MiB there) and a stderr cap (1 MiB there).
- Pass the agent no environment beyond what you choose (the analysed client passed only its own mode variable).
- There is no system prompt in ACP: prepend your preamble to **every** prompt message.

## 2. State machine

```
initialize -> [authenticate] -> session/new | session/load
           -> session/set_config_option (0..n) -> ready -> session/prompt (one at a time)
```

1. `initialize` params: `protocolVersion: 1`, `clientCapabilities: {fs: {readTextFile: false, writeTextFile: false}, terminal: false}`, `clientInfo: {name, version}`. Read from the reply: `agentCapabilities.loadSession` and `authMethods`.
2. `authenticate`: send only when you hold a key for this agent **and** `authMethods` lists the method id you intend to use (the analysed client knows one: Devin, id `devin-browser`, key in `meta.api_key`). If the id is not listed, go straight to `session/new`. Never send a key under an unlisted id.
3. Session: `session/load {sessionId, cwd, mcpServers}` if you have a saved id and `loadSession` is true; otherwise `session/new {cwd, mcpServers}`. Read `sessionId`, `models.currentModelId`, `models.availableModels[].modelId`, `configOptions`.
4. `session/set_config_option {sessionId, configId, value}`, queued, one attempt each. `value` is a plain JSON string (Grok rejects an object `{"value": ...}`). Skip an option that already has that value (`configOptions[].currentValue`).
5. Only after step 4, mark the session ready. Send `session/prompt {sessionId, prompt: [{type: "text", text}]}`, one at a time, queueing the rest.
6. Cancel: send notification `session/cancel {sessionId}` and answer every open permission request with `{"outcome": {"outcome": "cancelled"}}`.

`mcpServers` entry: `{"name": "<server>", "command": "<cli>", "args": [...], "env": []}`; add `"type": "stdio"` where the agent needs it (Grok). Question (read-only) sessions get an empty list.

## 3. Messages the agent sends back

`session/update` notifications by kind:

| Update | Handle as |
|---|---|
| `agent_message_chunk` | text delta |
| `agent_thought_chunk` | status line, per full line (or after 2,000 characters without a break) |
| `plan` | status "Plan: a; b" |
| `tool_call`, `tool_call_update` | tool started / finished (`completed` or `failed`); summarise `content[].content.text` up to 2,000 characters |

- **Ignore every `session/update` that arrives while `session/load` is in flight**: it is a replay of old history.
- ACP shows no usage or cost. Report tokens as unknown and let the spend guard count that as the limit.
- Any request from the agent other than `session/request_permission` (for example a file read or a terminal call) gets error code `-32601` with the message "<method> isn't offered by this client". Your client offers neither a file system nor a terminal.

## 4. Permission requests

`session/request_permission` carries `toolCall{kind, title, rawInput, locations}` and `options[]`.

- Question mode: always answer `cancelled`.
- Chat mode: ask the person.
- Build mode: translate the request into the shape your approval policy understands, then decide:

| `kind` | Policy action |
|---|---|
| edit, delete, move | write to `file_path` |
| execute | shell command, shell unknown, `{command}` |
| read, search | read `file_path` |
| fetch | web fetch |
| think, switch_mode | todo write (harmless) |
| other | by title (a title that names a shell means shell unknown) |

The path comes from `locations[0].path` or from `rawInput.path | file_path | abs_path`.

- Reply `{"outcome": {"outcome": "selected", "optionId": <id>}}` choosing the first option whose `kind` is `allow_once` (or `reject_once` to refuse); else the first whose id starts with allow (or reject); else `cancelled`.
- The decision may block while waiting for a person: run it on its own thread, and if no thread is available, refuse.
- A restricted-read chat approver refuses read, write, fetch and any shell, and allows planning and your own tools.

## 5. Errors

JSON-RPC error codes to failure kinds: `-32000` authentication; `-32602` through `-32600` configuration; everything else unknown. Messages worth giving the user: a key refusal at `authenticate` ("add a fresh key for this backend"); `initialize` or `session/new` failing for an agent that takes a key ("needs an API key for ACP sessions"); otherwise "check that it is installed and signed in: run it once in a terminal"; `set_config_option` failing ("choose a model and thinking depth this agent lists"). If the process dies mid-run: report "stopped unexpectedly" with the stderr tail and the `<program> --version` command; the failure is transient only if the session was already ready.

## 6. Resume and lost sessions

- `session/load` refused: in build mode mark the session lost and restart the run from the brief; in chat start `session/new`.
- A build agent without `loadSession` restarts the same way.
- A retry may send a "continue where you stopped" prompt only if the session has history.
- Never load a session recorded under a more permissive access mode into a stricter one (a deep session must not resume as clean room: it may hold what the original showed).

## 7. Model discovery without a prompt

Open a session with no MCP and in question mode, wait for ready (15 s), read `models` and `configOptions`, then close. On timeout report "did not list its models before the deadline".

## 8. Design advice

Write the protocol core as a pure state machine: lines in, a list of outputs out (`Send`, `Event`, `Decide`, `TurnEnded`), with no process and no clock. It then tests against canned transcripts, and the process wrapper stays thin. Tests to write: replay ignored during load; unlisted auth id not sent; `-32601` for fs and terminal; cancel answers every open permission.
