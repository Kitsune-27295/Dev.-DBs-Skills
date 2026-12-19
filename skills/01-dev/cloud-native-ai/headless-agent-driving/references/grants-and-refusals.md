# Grants table and refusals

Read in step 5 of the skill. The idea: an adapter must not silently give an agent less than you think it does. Declare what each one gives as typed data, test the data against the real argv, and refuse access modes the data cannot honour.

Contents: 1 The grants table; 2 Access modes; 3 What the analysed adapters refuse and why; 4 Writing `validate_access`; 5 Tests; 6 Limits of a "restricted read" mode.

## 1. The grants table

Each cell is `Given::Yes`, `Given::No`, or `Given::NotYet(reason)` (not yet implemented, with the reason as text, so "no" and "not built" stay different). Source of the table below: one orchestrator's declared grants, as read in December 2026; "limit of shell" says who sets the command time limit.

| Agent | via | tool server | approvals through your policy | mid-turn notes | shell limit |
|---|---|---|---|---|---|
| claude-code | argv | Yes | Yes (`--permission-prompt-tool`) | Yes (PostToolUse hook) | set by you (`BASH_*_TIMEOUT_MS`) |
| codex | argv | Yes | No (`codex exec` cannot ask: pre-approved or refused; commands inside its sandbox) | No | not by you |
| gemini-cli | argv | No (no flag or env for a server) | No | No | not by you |
| opencode | argv | Yes (`OPENCODE_CONFIG` file) | No (`--auto`) | No | not by you |
| antigravity | argv | No | No (permissions skipped by the analysed adapter) | No | not by you |
| hermes, maki, aider | argv | No | No | No | not by you (maki: changing tools off outside build) |
| copilot, grok, kimi-code | ACP | Yes | Yes (`session/request_permission`) | No | not by you |
| devin | argv | No (ACP, if enabled, would) | No | No | not by you |
| dsh | argv | Yes (overlay) | NotYet ("headless profile asks nothing of the host") | No | not by you |
| zcode | argv | NotYet | NotYet (`-p` does not ask; `--mode` decides) | No | not by you |
| plain (any other) | argv | No | NotYet | No | not by you |

Also derive per adapter: can it resume a session, and can it take a long message (true when the prompt goes on stdin, in a file, or over ACP).

Shell-limit values: run by you (your own build tool runs the commands), set by you (env vars), by itself (the source sets it), not by you.

Principle quoted from that table's header: an adapter without a row fails the tests, so a new agent cannot quietly get less.

## 2. Access modes

Define them once, as an enum, and map your request onto them:

| Mode | Meaning |
|---|---|
| Question | read-only answers about existing work; changes nothing |
| Analyse | investigate with your tools; no writing |
| Build | write files and run commands |
| Restricted variants of each | the agent must not read something (for example the original program being studied) |

In the analysed orchestrator "deep" means all tools allowed and "clean room" means the restricted variant; the pair decides one of six modes (analyse, build, question, each plain or restricted). A question with the unrestricted mode is Question, restricted is RestrictedQuestion.

## 3. What the analysed adapters refuse, and why

| Agent | Refuses | Reason in the adapter |
|---|---|---|
| Grok Build | every mode except Build with unrestricted access | native reads and writes happen without asking; no flag stops them |
| Kimi Code | every mode except Build with unrestricted access | `--yolo` and `--auto` would approve everything; reads are native |
| Aider | restricted read; outside Build it runs `--dry-run` | it reads files on its own without asking; no tool server, no approvals |
| ZCode | restricted read; SSH; messages over the argv limit | no stdin, no file, no approvals |
| Copilot, Grok, Kimi | extra user-supplied args | an extra flag could bypass the tool restrictions |
| Copilot, Grok, Kimi (ACP-only) | SSH, or ACP turned off | they need a local ACP connection |
| OpenCode 1.x | all | needs 2.x flags |
| Claude Code | a `claude` that is the desktop app | cannot build |

Agents that run with no approval from you (so you accept what they can do, or give them nothing): Gemini CLI, Antigravity, Hermes, Maki, Aider, ZCode, DSH, OpenCode `--auto`, and Codex's native shell inside `--sandbox workspace-write`. Antigravity is the case where the analysed orchestrator turns the agent's permissions off in build mode: that is not recommended here; refuse build for it unless the owner decides otherwise in writing.

## 4. Writing `validate_access`

```
validate_access(agent, mode, options) -> Ok | Refusal(reason, remediation)
```

- Runs before any process is spawned and before any file is written.
- Looks only at the grants row and the options: refuses when a required column is `No` or `NotYet`, when the mode is not in the agent's allowed list, or when `options.args` is non-empty for an agent whose flags could change approvals.
- The refusal text names the agent, says what it cannot do, and says what the user can do instead ("use Claude Code for restricted read", "choose Build with full access and accept that approvals are off", "ask the owner").
- Resume rules belong here too: never resume a session recorded under a more permissive mode, and never carry a transcript across modes.

## 5. Tests

1. **Row exists:** every registered adapter id has a row; a new id without a row fails.
2. **Row matches argv:** for each adapter, build the real argv in a temp project and check it contains the flag that makes each `Yes` true (tool server flag, approval flag) and does not contain it for `No`.
3. **Refusal means no spawn:** run a refused mode against a fake agent that writes a marker file when started; the marker must not exist.
4. **No approval-off flag:** grep the generated argv of every adapter for `--dangerously-skip-permissions`, `--yolo`, `--yes-always`, `--auto`, `COPILOT_ALLOW_ALL=true`; any hit fails unless the owner's written exception is in the test data.
5. **Resume across modes:** a session saved unrestricted is not loaded into a restricted request.

## 6. Limits of a "restricted read" mode

Restrictions raise the bar; they are not a wall. A builder that may run any command runs with the person's own rights, and a deny list for Read does not stop `cat`. Only Claude Code (with `--disallowedTools` on every reading and shell tool) and ACP agents (approver refuses read, write, fetch, shell) can be given a restricted-read chat in the analysed orchestrator; Codex, Gemini CLI, OpenCode, Antigravity, Hermes and Maki were **not** contained in chat. Say so to the user instead of selling a restricted mode as a sandbox. An OS-level sandbox, a separate account or a container is the real boundary.
