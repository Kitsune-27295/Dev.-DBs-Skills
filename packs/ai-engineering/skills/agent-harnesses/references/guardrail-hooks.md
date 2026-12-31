# Guardrail hooks

Facts below are Claude Code's hook documentation as read on 2026-12-28; check current docs, and the docs of any other harness.

## Blocking

- `PreToolUse`: exit 2 blocks and stderr is shown to the model; or exit 0 with JSON `hookSpecificOutput` containing `hookEventName`, `permissionDecision: "deny"` and `permissionDecisionReason`.
- Exit 1 is a non-blocking error: the call proceeds.
- A command hook that times out on `PreToolUse` does not block by default. For a must-hold policy set `"onFailure": "block"` on the hook (Claude Code 2.1.295 or later), or use a permission rule.
- Matchers test the tool name. A matcher with only letters, digits, `_ - , |` and spaces is an exact list; anything else is an unanchored regex.
- A `Stop` hook that refuses to stop can loop: exit early when the input says a stop hook is already continuing (`stop_hook_active`).

## Pattern rules

- Some setups use declarative rule files (for example the hookify plugin: front matter with event, pattern or conditions, warn or block). The same pitfalls apply; confirm that plugin's current format before writing one.
- Too broad: `log` matches "login" and "dialog". Too narrow: `rm -rf /tmp` misses `rm -fr`, `rm -r -f`, `find -delete`.
- On Windows also cover the PowerShell tool and its verbs; a Bash-only matcher guards half the machine.
- Watching `.env` by path misses `cat > .env`; guard the file tools and the shell, or make the file unreadable by permission.
- Gitignore personal rule files.

## Budget guards

A `PreToolUse` guard can steer instead of block: count broad searches or reads per session, nudge until a cap (one
implementation used 5), and in a strict mode deny once per session. The counter is session state. Reset it when the
context is compacted (a `SessionStart` hook for the `compact` source), because the earlier results the nudge refers to
are gone. Read the harness's current docs for the exact event and matcher names; this was not checked against them.

## Cheap probes

A hook runs on every matching tool call, so it must start fast. To test whether an optional Python package is installed,
call `importlib.util.find_spec("pkg")`; do not import it, which can cost seconds. When the package is missing, a
nudge hook exits 0 silently, but a must-hold policy still blocks (see `onFailure` above).

## Minimal hook

```python
#!/usr/bin/env python3
import json, re, sys
event = json.load(sys.stdin)
command = event.get("tool_input", {}).get("command", "")
if re.search(r"\bgit\s+push\b.*\s(--force\b|-[a-zA-Z]*f|\+\S)", command):
    print("Force push is blocked here; ask the user.", file=sys.stderr)
    sys.exit(2)
```

It also catches `-uf` and `+branch` refspecs; it is still a speed bump, not a sandbox (an alias or script gets past it).

Test by piping one blocked and one allowed event into it, then repeat through the harness:

```bash
echo '{"tool_input":{"command":"git push -f"}}' | python hook.py; echo $?          # 2
echo '{"tool_input":{"command":"git push origin x"}}' | python hook.py; echo $?    # 0
```
