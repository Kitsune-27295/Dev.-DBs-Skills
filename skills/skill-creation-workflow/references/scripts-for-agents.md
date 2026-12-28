# Scripts in skills: designing for an agent

Sources: https://agentskills.io/skill-creation/using-scripts (verified verbatim 2026-12-03, no visible date); wording is original. Read when a skill needs a command or script, in step 3 of the workflow.

## One-off command or bundled script

- A tool run with a few flags (`uvx`, `pipx run`, `npx`, `bunx`, `deno run`, `go run`) needs no script: pin its version (for example `ruff@0.8.0`, `eslint@9`) and state the prerequisite in SKILL.md, or in `compatibility`. `bunx` fits only where Bun is installed; `uvx` and `pipx` do not ship with Python.
- When a command is hard to get right on the first try, bundle a tested script in `scripts/`.

## Self-contained scripts

- Python: declare dependencies inline (PEP 723 `# /// script` block, PEP 508 specifiers, `requires-python`), run with `uv run scripts/x.py` or `pipx run`; `uv lock --script` adds a lockfile.
- Deno: `npm:` or `jsr:` specifiers with versions. Bun: versioned imports auto-install only when no `node_modules` exists up the tree. Ruby: `bundler/inline`, no lockfile, an existing Gemfile can interfere.

A script with dependencies and a lockfile may install them itself: install with the frozen lockfile once per lock
hash (store the hash beside the install), then restart itself. Say in SKILL.md that the first run downloads packages.

## Referencing them from SKILL.md

Relative paths from the skill root, an "Available scripts" list with one line each, and the exact run command in a code block (for example `bash scripts/validate.sh "$INPUT_FILE"`). The same relative-path convention applies inside `references/*.md` — script execution paths in code blocks are relative to the skill directory root, because commands run from there. One exception: a script that acts on the user's current tree (as git does) is run by its absolute path while staying in that tree, since changing into the skill folder makes it act on the wrong files. Also invoke scripts through their interpreter (`bash x.sh`, `python x.py`), because some packagers drop the executable bit. The guide shows only running scripts; this library also labels a script **read** when the agent should study it instead (see step 3).

## Agent-friendly interface (the guide's rules)

1. **No interactive prompts.** An agent cannot answer a TTY prompt; take flags, environment variables or stdin.
2. **`--help`** is how the agent learns the interface: description, flags, examples, kept short.
   Its usage text also names each default and the exit codes.
3. **Errors** say what went wrong, what was expected and what to try (show the received value).
4. **Structured output** (JSON, CSV, TSV) on stdout; progress and diagnostics on stderr.
5. **Idempotent** (create if absent), **closed input sets** (reject ambiguous values), **`--dry-run`** for destructive or stateful work, **distinct documented exit codes**, safe defaults (`--confirm` or `--force` for destruction).
6. **Bounded output:** harnesses truncate around 10-30K characters, so default to a summary or limit and support `--offset`, or require `--output` (a file or `-`).
