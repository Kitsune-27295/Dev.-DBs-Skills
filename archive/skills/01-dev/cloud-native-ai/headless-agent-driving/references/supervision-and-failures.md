# Supervision, failure taxonomy, per-run files

Read in steps 9 to 11 of the skill. Numbers marked "analysed" are one orchestrator's choices (read December 2026): copy the method, pick your own numbers.

Contents: 1 Spawning; 2 Deadlines and stopping; 3 Output handling; 4 Stall detection; 5 Unfinished sessions; 6 Failure taxonomy and retry; 7 Per-run files and MCP config; 8 Pre-flight checks; 9 Tests.

## 1. Spawning

- No shell. Pass an argument list. On Windows a `.cmd` shim (npm) is a batch file: a missing Node interpreter shows as "batch file arguments are invalid"; report that as "interpreter missing".
- Own process group: POSIX `start_new_session=True`; Windows `CREATE_NEW_PROCESS_GROUP` or a Job Object that kills the tree on close.
- Standard input: never inherit. Write the prompt (if it goes on stdin), then close it.
- Working directory: the project folder, not your own.
- Hold the machine awake during a long run if the user needs it (analysed: a keep-awake guard while a build runs).
- Retry a spawn that fails with "Text file busy" (Linux, a file just written) a few times with a short pause instead of sleeping blindly.

## 2. Deadlines and stopping

- Wall deadline and idle deadline, both enforced. Analysed: chat turn 30 min total and 15 min silent; builder turn 24 h total and 8 h silent; a per-backend override replaces the total.
- To stop: ask politely (POSIX `SIGTERM` to the group; Windows a close event or `taskkill /T /PID <pid>`), wait a bounded grace, then kill the whole group (`SIGKILL`, `taskkill /T /F`). Never leave the grace unbounded.
- After the terminal event (the `result` line, `turn.completed`, ACP turn end) wait about 5 s, then stop the process. A hook that hangs at shutdown is not a failure.
- A cancel token tied to Ctrl-C.
- Stop only processes you started, by pid you recorded.

## 3. Output handling

- Read stdout and stderr on separate threads or async tasks, so a full pipe never blocks the child.
- Cap the bytes kept (analysed: stdout 4 MiB, stderr 1 MiB for ACP, 8 MiB in a build runner). Cap a single line too (an SSE or JSON line up to 8 MiB there). Dropping data must be visible: log "output truncated".
- Lines that are not JSON are status text, cut for display.
- Keep the last lines of stderr for failure reports (20 lines), and the command to reproduce (`<program> --version`), but with secrets redacted.

## 4. Stall detection

Silence alone is a poor stall signal: a model can think for minutes. Use a **fingerprint** of the workspace folder (sorted path, size, modified time of its files, skipping dependency and build folders). Rules:

- No output and an unchanged fingerprint for the idle deadline: stall. Stop and report.
- No output but the fingerprint changes: progress; reset the idle timer. (This combination is this skill's recommendation; the analysed orchestrator used an idle timer plus the next rule.)
- Two consecutive turns that change no file in the workspace: stop with "the build stopped after two turns that changed no files" (analysed). Also stop after N failed build commands in a row (25) and after N non-working checks (10).
- An agent that exits cleanly with zero tokens and no text, tool or error is an empty turn: re-send once, then fail.

## 5. Unfinished sessions

An interrupted turn can leave a session "running" in the agent's own service (OpenCode does), and that service can later resume it and re-run commands.

- At turn start write a small record in a private folder: version, agent, program, host, session id, tries.
- Hold an OS file lock on that record for the life of the turn; the OS frees it when the process dies.
- On the next start (and in a background thread), sweep records nobody holds: call the adapter's `discard_unfinished` for each; three tries; if an SSH host is unreachable, keep the record and warn.
- Only adapters that need it (declare `discards_sessions`) take part.
- On a failed turn discard the session at once; a `Held` marker unlocks only after the delete succeeded.

## 6. Failure taxonomy and retry

Kinds: Authentication, Billing, MissingProgram, ToolsUnavailable, Configuration, Transient, RateLimited, UsageLimit, Unknown. **Only Transient and RateLimited are retried**, with a bounded count (analysed: three tries for transient, up to fifteen for rate limit with a wait of 30 s times the try number up to 5 min), and honour `retry_after` up to a 15 min cap.

HTTP to kind:

| Status or signal | Kind |
|---|---|
| 401, 403, provider authentication error | Authentication |
| 402, `billing_error`, `insufficient_quota` | Billing |
| 429 | RateLimited (a "request too large" 413/429 body is Configuration, no wait) |
| 408, 5xx, overloaded, `api_error` | Transient |
| context exceeded, request too large | Configuration (never retry) |
| 404 | Configuration (bad settings) |
| non-zero process exit | Transient, bounded |
| exit 0 with no usable result | Unknown |

Classify by the structured field, never by the message text (text changes between versions; use text only as a last resort and mark it). Plan-window limits (`five_hour`, `seven_day*`) are UsageLimit: tell the person when it resets, do not retry.

SSH exit codes: 255 means ssh itself failed, 127 command not found, 126 not executable. Remote wrappers should remap a remote 255 to 1 so it is not confused with the ssh failure.

Context-overflow bodies tell you the window ("available context size (N tokens)", "maximum context length is N"): read it and shrink instead of retrying.

## 7. Per-run files and MCP config

- One private directory per run (temp, name with pid, a counter and time; mode `0700` on Unix; on Windows rely on the per-user temp folder ACL and do not put it in a shared folder).
- Everything generated goes there: message file, MCP config JSON, overlay YAML, remote helper scripts.
- Delete it in a `finally` block or a destructor, then assert it is gone (test and a log line on failure).
- Write files atomically and privately (create with `0600`, write, fsync, rename).
- Never use a shared temp name derived only from a hash: one analysed adapter writes `OPENCODE_CONFIG` to such a name and never deletes it, so project paths pile up in temp. Remote copies: one ssh line with `printf`, `chmod 600`, then an atomic `mv`, and remove them after the run.
- Give MCP servers a name unique to the run's role when an agent refuses two clients with the same name (DSH).
- Never edit the user's global agent config for a run. A permanent registration is a different, reviewed change (see `mcp-server-architect` for registering a server in clients).

## 8. Pre-flight checks

- Your own helper program starts: run `<helper> --version` (30 s, cap 64 KiB). A timeout is OK; a failure is "helper program at X wouldn't start". Without this, Claude Code stops with a stack trace on the first approval.
- Temp folder is writable (a private write probe); if not, say "point TMP at a folder you own".
- The agent's sign-in (step 7 of the skill) if it has a status command.
- Flags confirmed (step 6).
- For SSH: `ssh -o BatchMode=yes -T <host> -- <program> --version` first.

## 9. Tests

1. A child that ignores SIGTERM is killed after the grace and its children die with it.
2. A child that prints 100 MiB does not use more than the cap in memory.
3. A child that hangs after the result event is stopped in about 5 s and counts as success.
4. The per-run directory is absent after success, failure and a killed run.
5. Authentication failures are not retried (count the spawns).
6. A fake agent that changes one file every minute is not killed by an idle deadline shorter than that, while a silent one is.
