---
name: safe-hook-authoring
description: "Write or review a command hook for a coding agent so it is bounded, predictable and has a written failure mode: fail-open for convenience hooks, fail-closed for security hooks; stdin read with a size cap and an idle deadline; empty stdout when there is no decision and never an echo of the payload; no shell and no auto-install flags; wall-clock timeout plus a watchdog; a per-hook disable flag, a dry-run mode and a declared list of capabilities. Ships a tested example hook. Not for the ready-made git-only guard (use `git-guardrails-claude-code`), for deciding which automations a repo needs (use `codebase-automation-recommender`), for the first-edit fact gate (use `fact-forcing-pretool-gate`) or for general input parsing (use `validator-input-parser`). Use when asked to write a hook that blocks something, why a hook freezes or slows a session, or to review hooks before sharing them."
---

# Safe Hook Authoring

One idea: **a hook runs on every matching event, unattended, with the agent waiting on it, so its worst case (hang, crash, noise, silent pass) must be chosen and tested before it ships.**

> **Scope boundary:** the ready-made git guard: `git-guardrails-claude-code`. Which hooks, skills or MCP servers a project needs: `codebase-automation-recommender`. Parsing untrusted values: `validator-input-parser`. Hook event names, settings keys and the exact output schema change between host versions: read the host's current hooks documentation instead of trusting this file for them.

## Use cases

| Request | Go to |
|---|---|
| "Write me a hook that blocks X" | Steps 1 to 6, then copy the pattern from the example script |
| "This hook freezes my session" | Step 3 (idle deadline) and step 5 (timeout, watchdog) |
| "Review my hooks before I share them" | Review checklist reference, then the Quick Decision Checklist |

## 1. Decide and write down the failure mode

Ask one question: *if this hook crashes, times out or cannot read its input, is it worse to let the action through or to stop it?*

- **Convenience hook** (formatter, notifier, context injector): **fail-open**. Any internal problem exits silently with "no decision"; a broken helper must never block the user's work.
- **Security hook** (blocks a destructive command, protects a file, gates a secret): **fail-closed**. Truncated, unreadable or malformed input, a timeout and an internal error all block, with a fixed short reason.
- Put the choice in one named constant or flag and in the hook's header comment, then test both a good and a broken input. A hook that has no stated mode has the mode of its last bug.

## 2. Read input defensively

- Cap the bytes read (read one byte past the cap to know it was truncated) and set an **idle deadline** for end of input. A stdin that never closes must not hang the hook: read in a worker thread or use a non-blocking read, and exit the process when the deadline passes.
- Parse once, check types of every field you use, and treat a missing or wrongly typed field as "not mine" (no decision) unless it is the field the security decision depends on.
- Security hook: truncated or invalid input blocks (step 1). Convenience hook: it passes silently.

## 3. Emit the smallest possible output

- **No decision means empty stdout and a zero exit.** Output on every call is noise, can be misread as a decision and costs context.
- Never echo the received payload (it may hold secrets, file contents or injected text) into stdout, stderr or a log. Block messages are fixed strings or rule ids.
- Use the host's documented way to block or add context (exit code and stream, or a structured JSON reply); check it against the current docs. Do not mix a structured reply with free text on the same stream.
- Log only event type, rule id and counts, if you log at all.

## 4. Launch nothing you did not declare

- No `shell=True` and no string-built commands: pass an argument list. Validate any path and resolve it inside the intended root.
- No auto-install flags (`-y`, `--yes`, `@latest`, `curl | sh`) and no network call unless the hook's purpose is that call; pin versions.
- No writes outside the project directory unless declared. A write that matters (state file, cache) goes through a temp file and rename.
- Treat the hook's own inputs (repository files, tool output) as data, not instructions.

## 5. Bound time and processes

- Wall-clock timeout inside the hook **and** the host's timeout setting for it; the inner limit is shorter so the hook ends with its own failure mode first.
- A hook that spawns a child process needs a **watchdog**: kill the child (and its tree) at the deadline and when the parent dies, so no orphan outlives the session. A hook that spawns nothing says so in its capability list.
- Keep the common path fast: no imports, scans or network on the path that returns "no decision".

## 6. Make it switchable and visible

- **Disable flag per hook** (an environment variable named for the hook) so a user can turn off one misbehaving hook without editing settings or removing others.
- **Fail-closed hook: where the switches live.** The disable flag and dry-run must be set only outside files the agent can edit (for example an `env` entry in the user's own `settings.json`, or the launching shell), never in the project tree or a file the guarded agent may write; otherwise the guarded agent can switch its own guard off. Convenience hooks may keep them anywhere.
- **Dry-run mode** that reports on stderr what it would have decided and changes nothing, for first installs and debugging.
- **Capability list**: reads, writes (paths), network, process spawn, environment read. Make it printable (`--capabilities`) so a consent step can show it before the hook is enabled. Hooks run with the user's rights, so list them like permissions.

## 7. Test the failures, not only the rule

Minimum tests: allowed input gives empty stdout and exit 0; each deny rule blocks; **truncated input**, malformed JSON, empty input and a **silent open stdin** take the declared mode; the payload never appears in output; the disable flag and dry-run behave. The example hook and its tests show all of these.

## Example (run vs read)

| File | Use |
|---|---|
| [scripts/example_guard_hook.py](scripts/example_guard_hook.py) | **read** to copy the pattern; **run** only as a hook or with `--capabilities`. Stdlib Python, no network, no shell, no writes, no subprocess. |
| [scripts/test_example_guard_hook.py](scripts/test_example_guard_hook.py) | **run**: `python -I scripts/test_example_guard_hook.py` (about a second). |

## Gotchas

- A hook that "works" in a manual test but reads stdin without a deadline freezes the session the first time the host does not close the pipe.
- Fail-open on a security hook is how a malformed event becomes a bypass; fail-closed on a formatter is how a stray quote blocks all editing.
- A deny that prints the command it blocked leaks that command into logs and context.
- Exit codes and JSON fields are host contract: re-read the docs when the host updates; do not rely on memory.
- A denylist hook is a speed bump, not a sandbox. Say what it does not catch (aliases, encodings, other tools) in its header.
- Do not turn this into a dispatcher or plugin system for hooks; one hook, one job.

## Quick Decision Checklist

- [ ] Failure mode chosen, written in the header and covered by a test
- [ ] Stdin capped, idle deadline set, truncation handled per mode
- [ ] No decision gives empty stdout; payload never echoed
- [ ] No shell, no install flags, no undeclared writes or network
- [ ] Timeout shorter than the host's; watchdog if it spawns
- [ ] Disable flag, dry-run and capability list present
- [ ] Failure-path tests pass; the limits of the rule are written down

## Deep references

- [references/hook-review-checklist.md](references/hook-review-checklist.md): read when reviewing someone else's hooks or auditing a hook set before sharing it.
- [references/sources.md](references/sources.md): read for admission baseline, origin, licence and claims not adopted.
- [references/trigger-evals.md](references/trigger-evals.md): read before editing the description.
