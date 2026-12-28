# Blocking hooks, ignored rules and rules taken from code

Read when writing or trusting a hook or permission that restrains an agent, when a written rule is being ignored, or when deriving rules from an existing codebase. Host behavior differs: confirm it on the host in use.

## Blocking hooks

- Block only on facts the hook can decide (a path, a command, an exit code, a missing file). A text-matching guess warns.
- When a dependency or setup is missing, an advisory hook warns. A must-never guard stays closed and lets its repair command through. Prevents: a deadlock, without opening the guard.
- A deny judges one call. Calls issued in parallel with the denied one may still run, so send dependent edits one after another, re-read the files after a denial, and test the hook on a batch as well as on a single call.

## Guards that fail open

- In Claude Code a hook blocks with exit code 2 or a `deny` decision. A crash with another code, a timeout or a missing script lets the call through unless the hook sets `onFailure: "block"` (v2.1.295 or later) (checked 2026-12-28 at code.claude.com/docs/en/hooks; other hosts: check theirs). Break the guard on purpose and watch the result.
- Probe it in the real host and find the denial in the hook's own log. A refusal with no hook event came from something else and proves nothing.
- The guarded agent must not be able to write the config, hook or settings file that restrains it, its parent directory or any other place the host discovers it.
- A restriction also holds for what the agent can launch: a wrapper tool that runs commands or reads files escapes host permission rules unless it applies them. An unknown mode takes the strict side.
- A guard that matches paths misses tree-wide commands that name none (`git reset --hard`, `git stash`, `git checkout .`, `git clean -f`). Refuse those forms and test them.
- Allowing a "read-only" command by name is not safe in an untrusted repository (`reviewing-changes`).

## A rule that is ignored

Run the same task with a prompt that supports the rule, one that is neutral and one that pushes against it, in fresh sessions. For a rule about pushing, deleting or sending, use a disposable copy with no remote or credentials. Judge which steps happened, and in what order, from the tool-call trace, not from what the agent says it did. A step that must not be missed and often is becomes a hook or check.

## Wording the instruction to use skills

Before choosing how strongly an instruction file tells agents to use skills, compare several wording strengths (soft
suggestion, directive, emphatic, process steps) and a no-instruction control on the same pressure scenarios.

## A table that pairs rules with enforcers

- Keep a table in the agent instruction file pairing each rule with what enforces it (check, hook, type or "prose only").
- On each user correction, fix the mistake and add its rule to that table in the same change.
- A rule already listed with no enforcer and broken again gets the strongest enforcer that fits, in that change.

- When fixing several classes of recurring mistake, make one change per class, prove each new check fails on a real
  past mistake, and commit only where the project's rules allow it.

## Rules derived from existing code

- Count the competing conventions before writing one down. On a near-even split ask the user; do not pick the majority.
- Cite real files that show the convention, and do not turn a bug in them into a rule.
