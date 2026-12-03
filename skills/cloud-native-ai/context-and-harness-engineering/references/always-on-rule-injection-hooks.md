# Always-on rule injection through lifecycle hooks

Read when you design, review or debug a hook that keeps a ruleset (a coding discipline, a persona, a house style) active in every session of a coding agent: a level switched by a typed command, survival across compaction, reach into subagents, and never hanging or breaking the host.

Last verified 2026-12-02 against one public MIT-licensed hook implementation (attribution in [sources.md](sources.md)), read in full and restated in this pack's words. Nothing was run, and none of it was checked against the hosts' own documentation: host behavior below is **the implementer's claim, dated**, and changes between releases. Re-check each host before relying on it.

Boundaries: why the rules exist and how guides pair with sensors is [harness guides, sensors and steering](harness-guides-sensors-and-steering.md); what is paid on every turn is [context-stack audit](context-stack-audit-report.md); prefix stability is [cache-safe handling](cache-safe-context-handling.md); blocking hooks that scan outgoing text belong to `text-quality-gate`; which rules belong in instruction files at all belongs to `skill-orchestrator`. Per-host contracts and the host table: `context-and-harness-engineering`, reference `per-host-hook-contracts.md`.

## 1. Rule file or hook: pick one, not both

| Need | Use | Why |
|---|---|---|
| One fixed behavior for everyone on the project | An always-on instruction or rule file | Zero code, zero per-prompt latency, works in every tool that reads it |
| A level the user switches by typing, a state that survives restarts, per-project levels, reach into subagents | Lifecycle hooks | Only code can keep state and react to a prompt |
| Both on one host | **Never layer them** | No hook can remove a rule from context, so a hook cannot switch off or lower what the rule file already says. The implementer's Cursor adapter detects the rule file and answers with a one-line notice instead of a second, possibly contradicting, copy |

The cost of hooks is real: on one host the implementer measured about 1.05 to 1.3 s per awaited prompt hook on Windows (PowerShell start), against only the interpreter start on macOS and Linux.

## 2. Events and what each can do

| Event | Use | Trap |
|---|---|---|
| `SessionStart` (matcher `startup\|resume\|clear\|compact`) | Inject the ruleset at the active level | **Compaction fires it again inside the same conversation**: read `source` on stdin; on `compact` keep the live level (or stay off), never reset to the default |
| `UserPromptSubmit` | Read the typed command, switch level, confirm, and where the host has no command that loads the skill body, deliver the new level's ruleset with the confirmation | A host with no `SessionStart` (the implementer's Qoder row) makes this event do both jobs: initialise from the default on the first prompt, then inject on **every** prompt |
| `SubagentStart` | Inject the same ruleset into each subagent | Parent-session context does **not** reach subagents; without this every spawned agent is rule-unaware. On the native host the output must be the structured JSON form or the context is dropped, while raw stdout is what the vendor uses for its `SessionStart` and prompt hooks there |

Plain stdout versus structured JSON, and which hosts drop which fields, is per host: see the per-host reference.

## 3. SessionStart design

1. **Filter the ruleset to the active level.** Drop table rows whose label is a level name other than the active one, and quoted worked examples written as `- level: "..."` for other levels. Keep an ordinary bullet that merely starts with a level word: the filter must require the quoted value, or a rule such as "Full: ..." silently vanishes in every other level.
2. **Off means silent.** Clear the state, emit nothing, exit 0; on every host a stale flag must be removed.
3. **Compaction keeps the live state.** Read `source` from stdin; `compact` uses the stored level (absent flag means off), every other source starts at the default. A bad or missing payload is treated as a fresh session.
4. **Have a fallback text** for the case where the rule source file cannot be read, so a packaging mistake degrades the rules instead of dropping them.
5. **Prefix the injected block with a fixed marker line** (the vendor uses an "active, level: X" line). Markers make re-injection decisions and test assertions possible (section 8).

## 4. UserPromptSubmit tracker: command rules

| Rule | Reason |
|---|---|
| A level switch is a typed command plus a level word; an unknown level argument is a **no-op** | A typo must not reset a live level to the default |
| The bare command switches the rules **on** when off (to the default level, `full` if the default is off), and when already on only **reports** the level | Checking the level must not change it |
| Deactivation phrases ("stop X", "normal mode") count only when the **whole message** is the phrase, ignoring case and trailing punctuation | Matching anywhere turned the rules off in the middle of ordinary requests such as "add a normal mode toggle" |
| A one-shot review command is **never a level** and never a persisted default | Persisting it made every later injection a pointer line |
| Default level resolves: environment variable, then config file, then `full`; only an explicit `default <level>` subcommand writes the config file; only runtime levels are valid defaults | Plain switches are session-scoped; a stray value in an environment variable must fall back, not break |
| A switch writes state and answers with a confirmation header plus, where needed, the new level's ruleset | The start-of-session ruleset is filtered to the start level |
| One JSON object per invocation: fold a confirmation into the ruleset output rather than writing twice | Two objects on stdout break hosts that parse it |

## 5. SubagentStart design

- Inject only when the stored level is on. No flag or `off`: print nothing.
- **Optional scoping** by a regular expression on the subagent's type (environment variable; unanchored and case-insensitive, so `^name$` is the exact form). Unset means inject everywhere.
- **Every doubt fails open and injects**: invalid expression, missing or unparseable type, stdin error, timeout. Silently dropping the rules from a subagent is the worse failure.
- Run the match under a hard time box (the vendor uses a 100 ms sandboxed evaluation): a backtracking expression such as `(a+)+$` otherwise blocks the event loop and the fallback timer can never fire.
- With **no** matcher, do not read stdin at all; inject synchronously. A stuck stdin on Windows would otherwise stall every subagent spawn.
- Hosts differ: one discards `SubagentStart` output, one accepts only permission-style output, one needs a `PreToolUse` hook on the task tool. Where subagents cannot be reached, say so and put the rules in the subagent brief (`model-effort-routing` owns the brief's model and effort).

## 6. Fail-open I/O contract (the hang and loss defects)

| Rule | Reason |
|---|---|
| Read stdin with an end handler **and** an error handler **and** a fallback timer of about 1 s; process whatever arrived; exit 0 | On Windows a PowerShell wrapper can swallow the piped JSON so stdin never closes; the hook then froze the whole session until the host's external watchdog killed it |
| The fallback timer must stay **referenced** | The implementer found an unreferenced timer never fired while a stuck stdin kept the loop alive on Windows, so the fallback was dead code exactly where it was needed |
| On the normal path exit explicitly in the `end` handler | Otherwise the referenced timer adds its full second to every fast run |
| Exit 0 always; never use a blocking exit code for guidance | On one host exit code 2 means "block"; a context hook never blocks |
| Write output **synchronously** before exit | A pipe write is asynchronous on macOS, and a pending write died with the process; swallow a broken-pipe error at exit instead of letting it surface as a hook failure |
| Strip a UTF-8 byte-order mark before parsing JSON; decode as UTF-8 across chunk boundaries | Some shells prepend a BOM; a multibyte character split between chunks corrupted the agent-type match and the command parse |
| Plain interpreter command, no shell-only syntax (`exec`, `command -v`, `&&`, `\|\|`, `2>&1`), no `commandWindows`-style field | Some hosts always run the command through PowerShell, which rejects them; one marketplace validator rejects the extra field |
| Wrap the whole body so any exception ends silently | A hook error is worse than a missing rule |

Test it with a child process whose stdin is a pipe you never write to or close, and assert exit 0 within about 3 s, for each hook that reads stdin.

## 7. State and host detection

- **Per-project flag.** Key the live level by a hash (sha256) of the normalised project directory, not by replacing separators with underscores: `/work/a/b` and `/work/a_b` alias under replacement. Concurrent sessions in different repositories then stop overwriting each other, and an off session in one project must not clear another (test it, including a sibling whose name differs only by separator). Sessions in the **same** repository still share one level; key by session id if that matters. Keep one shared mirror flag only for status lines and hosts that give no project directory. Do not read old keys written by the weaker scheme: they cannot be attributed to one project.
- **Absent flag means off**; the state directory is per host so one host's session cannot flip another's.
- **Host detection** by environment variables the host sets for its own hook processes, in a **fixed precedence** (the vendor: Copilot, Codex, Qoder, CodeBuddy, Cursor, else native Claude Code). A host that runs another host's plugin format sets two sets of variables, so test the combinations. A variable assigned in exactly one place of the host (the hook environment builder) does not leak into terminals running inside it; verify that claim per host.
- **Output shape** follows the detected host (raw stdout, structured hook output with `additionalContext`, or snake_case `additional_context` plus `continue`): table in the per-host reference. Keep one writer function and a test per host shape.

## 8. Re-injection and caches

- A host that replays hook context from stored history (the vendor's Hermes row) needs the marker from section 3: inject again only when the **level changed** or compaction removed the marker; inject a short "off" notice rather than nothing when the history still carries an older active ruleset.
- A host that rebuilds the system prompt every turn (OpenCode, pi rows) must receive the ruleset on **both** the normal context hook and the compaction hook, or the compaction request loses the rules and the provider prompt cache. Use the structured section slot when the host offers one so another extension's change does not invalidate the cached prefix. The prefix rules themselves are in [cache-safe handling](cache-safe-context-handling.md).
- A hook-injected block is always-on context: count it in the [context-stack audit](context-stack-audit-report.md). The vendor's ruleset for one level was about 5,300 characters, under one host's 10,000-character inline cap (longer payloads are written to a file and referenced; very large ones are dropped).

## 9. Optional start-of-session context (a codebase map)

- Give any extra, slow context its own hard time box (the vendor: 3 s) inside the host's hook limit (15 s): a stalled map must never cost the rules. Fail open, append only if non-empty, skip it in one-shot review modes, and let an environment variable disable it.
- Cap the size (default 2,000 characters), skip tests, generated and vendored files, and skip symbolic links (they can point outside the repository or at a device that never ends).
- **Identifiers only reach the model.** Accept a name only if it matches an identifier pattern and a path only if it matches a safe-character allowlist; a planted export list or a folder name containing a newline and an instruction must not appear in the context. The vendor's test plants exactly that and asserts nothing leaks.

## 10. Security rules

1. **Never interpolate a plugin-root placeholder into the command text.** A host that substitutes the placeholder textually before the shell parses the command lets a hostile install path break out of the quoting. Have the interpreter read the root from its own environment inside the command. Test it by doing the host-style substitution yourself with a hostile root and asserting that a marker file is not created.
2. **Allowlist paths before embedding them** in any generated command or setup snippet (ordinary path characters only); on failure fall back to a manual instruction instead of escaping every shell's metacharacters.
3. **Settings text is data.** A command string read from a settings file is shown to the model only if it matches the allowlist; anything else is dropped.
4. **Copy support files by temp file and rename**, never write through a path that may be a symbolic link, so a concurrent session never runs a half-written script.
5. **Do not point a user setting at a versioned plugin cache directory**: the host deletes the old version on update and the setting goes blank. Copy the script to a stable config directory and refresh the copy each session. Offer a setup nudge **once** (a flag file records it), or it becomes a nag.

## 11. Test spine (what the vendor's hook tests cover)

Off clears state and prints nothing on every host; compaction keeps level or off; all other sources start at default; whole-message deactivation versus incidental phrase; bare command report versus switch-on; review never persisted; default writes config and merges into an existing file; two projects keep separate levels and sibling paths do not alias; subagent injection with no matcher, with a match, a mismatch, an exact anchored match, a missing type, an invalid expression and a catastrophic expression; stdin that never closes; BOM split across chunks; no shell-only syntax or placeholder in any hook command; a hostile-root substitution; map output free of planted text.

## 12. Limits and claims

- All host facts are the implementer's, taken from its own tests and notes; one host's behavior was additionally read from the shipped client (version in the per-host reference). Treat each as a claim to re-verify.
- Hook execution is not delivery: the vendor's live check asks the model to quote the injected header. A passing check says the rules **reached** the model, not how often it follows them; that needs a behavior comparison (see `application-performance`, reference `ab-harness-build-rules.md`).
- Not taken: the status-line scripts, the dashboard "band" that reads a hook flag and imports past sessions, per-host manifests, install and uninstall scripts (distribution is owned elsewhere), and the statusline nudge wording.
