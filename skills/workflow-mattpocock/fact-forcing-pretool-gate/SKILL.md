---
name: fact-forcing-pretool-gate
description: "Install or design a pre-tool hook that denies the first edit of each file in a session until the agent has stated verified facts (who calls it, what else changes, what the file's contract says, the user's request quoted), then allows the retry: hook placement and matcher, deny-once state, fail-closed behaviour, bypass paths, cost, and when the gate is not worth it. Includes a tested example script (Python standard library). Not for blocking destructive git commands (`git-guardrails-claude-code`), gating destructive or production actions behind a recoverability card (`ops-safety`), measuring whether a rule is followed (`rule-compliance-measurement`) or the general mechanics of writing a safe hook (`safe-hook-authoring`). Use when an agent keeps changing files without looking at their callers, contracts or data shape, or when asked to force the agent to investigate before the first edit."
---

# Fact-Forcing Pre-Tool Gate

One idea: **make the first edit of a file cost one deliberate pause: the hook denies it, the denial says which facts to gather, and the retry is allowed.** The hook cannot judge the facts; it only forces a look before a blind change. Origin, baseline gaps and claims not adopted: [references/sources.md](references/sources.md).

## 1. Boundaries

| Concern | Owner |
|---|---|
| Block `git push`, `reset --hard` and similar destructive git commands | `git-guardrails-claude-code` (same hook mechanism, different trigger) |
| Hook mechanics: stdin caps, deadlines, output, disable flag, dry-run | `safe-hook-authoring` |
| Stop before a destructive or production action and show what is lost and how to roll back | `ops-safety` |
| Which rules belong in a hook rather than prose | `skill-orchestrator` |
| Measure whether the gate changes behaviour | `rule-compliance-measurement`, suites in `agent-eval-harness` |
| Prove a finished change works | `verification-loop` |
| **Gate the first edit of a file on stated facts** | this skill |

## 2. Decide whether it is worth it

Each gated file costs one extra turn and some tokens. Use it when blind edits are a real, repeated failure: changes that break callers the agent never searched for, edits that ignore a documented contract, schema or config changes made without seeing the data shape. Skip it when:

- the work is small, single-file or prose-only, or the agent already searches first;
- edits are mechanical bulk changes, generated files or scratch folders (exclude those paths);
- the model already investigates reliably: measure first (section 6), do not assume.

A prose rule ("search for callers before editing") is the cheaper first try; a hook is for the zero-exception case that prose failed to hold.

## 3. How the gate works

1. Hook event **PreToolUse**, matcher on the edit tools: `Edit|Write|MultiEdit|NotebookEdit`.
2. First attempt on a path in a session: record it, **deny** (exit code 2, message on stderr). The message tells the agent which facts to state: callers or importers from a search just run, what else changes, what the file's contract, docs or tests require, and the user's request quoted.
3. The agent states the facts in plain text and repeats the edit.
4. Any later attempt on the same path in the same session: **allow**.

The state is one empty marker file per session and path; deleting the state folder resets the gate. The message must never echo file contents or secrets.

Tune the question to the target when you extend it: code (callers, public symbols), configuration (who reads it, effect of a wrong value), data files (shape shown with synthetic values), prose (the claim and its source). Keep the core small; most long gate designs are edge cases that never pay back.

## 4. The example script

| File | Label | What it is |
|---|---|---|
| [scripts/fact_gate.py](scripts/fact_gate.py) | **read** before installing, then used as the hook | Python standard library, no network, no shell, never opens the edited file. Reads the hook JSON on stdin, exit 2 denies, exit 0 allows |
| [scripts/test_fact_gate.py](scripts/test_fact_gate.py) | **run** | Thirteen tests (deny then allow, per-file and per-session state, non-edit tools untouched, unparseable, oversized and never-closing input, missing path, unwritable state, private per-user state folder) |

Run the tests from the skill folder before installing:

```bash
python -I scripts/test_fact_gate.py
```

Install: copy `fact_gate.py` to `.claude/hooks/` (project) or the user hooks folder, show the user the script first, then merge into the settings file without overwriting other hooks and show the diff:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit|NotebookEdit",
        "hooks": [{ "type": "command", "command": "python -I \"$CLAUDE_PROJECT_DIR/.claude/hooks/fact_gate.py\"" }]
      }
    ]
  }
}
```

Use the interpreter name that exists on the machine (`python` or `python3`). `python -I` keeps the interpreter from loading modules out of the project folder. Environment variable `FACT_GATE_STATE_DIR` moves the state folder; the default is a per-user folder (`~/.cache/fact-gate`, or `%LOCALAPPDATA%/fact-gate` on Windows) created with mode 0700, never a shared temp folder; on POSIX it is refused when it is a symlink or owned by someone else.

## 5. Fail closed, bypasses and limits

- **Fail closed:** input that cannot be parsed, is larger than 64 KB or does not end within 2 seconds, an edit with no path, or an unwritable or foreign state folder is denied with a reason. A broken hook then shows up at once instead of silently disabling the gate. The price: a broken state folder blocks all gated edits until fixed; the message says why. This is a deliberate exception to the convenience-hook default of `safe-hook-authoring` (fail-open): the gate exists to stop a blind edit, so a gate that fails silently would be no gate. If the denials become a nuisance, switch the hook off in settings rather than weakening the mode.
- **Not a security boundary.** Shell redirects, `sed -i`, a script that writes files or a different tool reach the file without touching the matcher. To cover them extend the matcher or accept the gap; for hard guarantees use permissions and review.
- **Facts are not verified.** The agent can write plausible nonsense; the gate guarantees a pause, not truth. Pair it with `verification-loop` for evidence and with a human review for high-risk files.
- **Subagents** run in their own sessions and are gated again; decide whether that is wanted.
- **Path forms:** the script normalises the path, but a symlink or a differently spelled path to the same file counts as a new file.
- **Loops:** each file is denied once, so a stuck agent cannot be denied forever by the gate itself.
- The hook input format is the host's contract; check it against the host's current hook documentation before relying on it.

## 6. Check that it helps

No effect size is claimed here. Measure on your own tasks: count blind-edit failures (broken callers, contract violations) with and without the gate over the same tasks, and read the cost (extra turns and tokens per file). Use `rule-compliance-measurement` to see whether the stated facts are actually grounded in earlier searches, and `agent-eval-harness` to design the comparison. If the gain is not visible, remove the gate.

## Gotchas

- Gating every file including generated and scratch ones; exclude them.
- Treating the stated facts as verified.
- Echoing the command or file content in the denial message.
- Forgetting that a Bash write is not an Edit.
- A message so long the agent skims it; keep it to four asks.
- Installing it globally without telling the user; show the script and the settings diff.

## Quick Decision Checklist

- [ ] Blind edits are a measured, repeated failure and prose did not fix it
- [ ] Tests run (`python -I scripts/test_fact_gate.py`) and pass
- [ ] Script and settings diff shown to the user before install
- [ ] Matcher covers the edit tools; excluded paths and Bash gap decided
- [ ] Fail-closed behaviour and state folder understood
- [ ] Before and after cost and blind-edit rate measured; no unverified gain quoted

## Deep references

- [references/sources.md](references/sources.md) - read for origin, licence status, baseline gaps and claims not adopted.
- [references/trigger-evals.md](references/trigger-evals.md) - read when editing this skill's description.
