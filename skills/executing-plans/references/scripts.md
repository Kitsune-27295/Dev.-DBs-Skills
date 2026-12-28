# Plan scripts

Read when running a script in `scripts/`, or when one refuses. **Run** them with `bash` by absolute path, from the working tree you are executing in; `-C <dir>` on the workspace, brief and package scripts names another one.

## Contents

- Commands
- Which repository and workspace
- Task briefs
- Review packages
- Closing a task inline

## Commands

| Script | Arguments | Gives |
|---|---|---|
| `sdd-workspace` | `<plan>` | the plan's scratch folder, `.plan-work/<name>/` |
| `task-start` | `<plan> <N>` | brief file path and the base id |
| `task-done` | `<plan> <N> <base> -- <test command>` | runs the test, ledgers success |
| `review-package` | `<plan> <base> <head or WORKTREE> [out]` | diff file path, commit count, size |
| `task-brief` | `<plan> <N> [out]` | the brief alone |

## Which repository and workspace

- The repository is the working tree you run in, never where the plan file lives: a linked worktree and the main checkout differ.
- Outside a working tree, or with no commit when a base is needed, it stops and prints git's own first error line, which names the real fix.
- The workspace sits in the working tree, not under `.git/`, which agents may be denied writing. It ignores itself, and an ignore file the repository already has there is not overwritten.
- Two plans with the same filename get distinct folders; each records its owner plan path, and a folder owned by another plan is skipped. A deleted plan still resolves to the folder that claims it, so later tasks finish.
- On Windows, give workers `C:/` paths, not `/c/` or `/tmp` shell paths; the scripts print that form.

## Task briefs

- Headings are `Task` plus an id containing a digit. The id matches exactly (6 is not 6b or 1.1) and sub-task headings stay in the parent brief.
- Headings inside code fences are ignored. An unclosed fence that would merge tasks aborts.
- The header goes in as context, without the controller-only `> **For agentic workers:**` note.
- The last task's brief ends at the next plan-level heading; closing sections are in no brief, so you run them.
- A missing task or empty extraction fails loudly instead of giving an empty brief. Output is written to a temporary file then renamed; a directory, symlink or special file as target is refused.

## Review packages

- Base and head must resolve. It refuses a head that does not descend from the base, and an empty range (usually the wrong branch).
- The file is named by its range, so each re-review gets a fresh one. Only the path, commit count and size are printed, never the diff.
- With `WORKTREE`, or a tree snapshot as base, it compares contents, untracked files included, without committing.

## Closing a task inline

`task-start` fails if no brief was produced. `task-done` checks the base in that repository, writes all test output to a log in the workspace, prints the tail and exits with the command's status. Only on exit 0 does it append the completion line (creating the ledger with its header if absent): range, command, exit status, last output line and log name. Missing arguments give a usage error, never a silent record.
