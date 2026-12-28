# Registering an MCP server in many client config files safely

Read when: building or reviewing a `setup`, `install`, `doctor` or `uninstall` command that edits other programs' MCP configuration files, or when an agent is about to run such a command against a user's real config.

Facts marked "reference tools" come from two open-source setup tools that register an MCP server into 20 or more agent apps (read 2026-12-19). Their client lists and paths change often: never copy a path table from this file; probe the client or its docs.

## Contents
- Plan first, write later
- Preflight every file before changing any
- Ownership by the saved launcher
- What launcher to write
- Backup, atomic write, verify, restore
- Preserve what the user wrote
- Uninstall removes only what you own
- The repair-command trap
- Fault-injection tests

## Plan first, write later

1. Ship a read-only plan (`--dry-run`, or a plan tool that cannot write). For each client it lists: file, action (create, update, unchanged, skip), backup path, the exact command and environment to be written, and any network origin involved. Show it to the user and apply only after their approval.
2. Keep reading and writing apart: `doctor` only reads and reports; `setup` is the only writer. A doctor message that recommends a fix must be safe to follow (see the repair-command trap).
3. Write at user scope only. Treat project-scope files as read-only input that produces manual instructions, unless the user explicitly asks and the path stays inside the selected directory after resolving links.
4. Tell the user to restart or reconnect the client afterward. Clients read their config at startup, and a changed shell export does not reach an already running server.

## Preflight every file before changing any

For every target, before the first write: parse it with the same parser you will write with; refuse an unreadable, non-regular, non-UTF-8 or invalid file; refuse a symlink you cannot resolve safely; refuse a path inside a private store the client cannot read (for example a packaged-app private cache on Windows); reject NUL bytes and URL-shaped commands.

Refuse, and say why, when the edit cannot be done without risk: duplicate members where removing yours would activate someone else's, a layered config where your change would reveal another layer, or a structure you cannot delimit safely (a multi-line YAML flow mapping is a reference-tool example; refusing beats guessing).

An empty file can be invalid for strict JSON clients. Know which clients accept comments, a BOM or trailing commas and which do not.

## Ownership by the saved launcher

Decide ownership from what the saved entry would launch, never from the entry's name.
- **owned:** the command is one your tool would write, or a legacy form of it: the absolute runtime plus your script, your CLI's basename with its `mcp` argument, or a package runner naming your package.
- **foreign:** the same name pointing at another command or package.
- **unknown:** relative paths, unresolved links, expressions such as `${PATH}`, or no reference to compare.

Never overwrite a foreign or unknown entry. Report that the line was left unchanged and that the user must rename or remove it by hand. Uninstall touches owned entries only.

## What launcher to write

- Write an absolute runtime path plus an absolute script path. Do not write `npx` or another package runner: its cache can vanish and its version drifts. Recognize old runner forms as stale (to be repaired), but never write them.
- Refuse transient paths: per-shell version-manager directories, a per-session runtime directory, and anything under a temporary root. Prefer a stable alias that resolves to the same file.
- On Windows, strip the extended-length `\\?\` prefix when the plain path names the same file; one reference client failed to start with it.
- Verify that the written command actually starts: run the self-test (initialize, list tools) with a timeout and require the expected server name.

## Backup, atomic write, verify, restore

1. Make a backup only when the file exists and the write will change something. If nothing changes, report `unchanged`.
2. Create it exclusively (fail rather than overwrite), mode 0600, as `<config>.<tool>.backup`. If that path already holds different bytes, write `<config>.<tool>.backup.<sha256-of-current-original>.recovery`. If it holds the same bytes, reuse it. The simpler alternative, keeping the first backup forever and never writing a newer one, loses the most recent pre-change state.
3. A backup path that is not a regular file, or a backup that is a hard link, is an error. Tighten the mode of an older backup to 0600.
4. Write atomically: temporary file in the same directory, flush to disk, rename over the target, mode 0600 for private profiles, directory 0700 where private. On Windows permissions are only requested; do not claim they were verified.
5. Compare the file's current content with what the plan saw. If it changed meanwhile, stop with "run setup again".
6. Read the file back with symlinks rejected, parse it, and check that the effective registration is the intended one.
7. If verification fails, restore the original from the backup. If the restore fails too, report the backup's path so the user can restore by hand.
8. Over several files, report one result per file: configured, unchanged, blocked, failed, rolled back. If a later step fails, roll back earlier ones in reverse order.

## Preserve what the user wrote

- Keep comments, CRLF line endings and a BOM. Edit the entry; do not reserialize the whole document.
- A "repair" mode that rewrites relaxed JSON (JSONC) into strict JSON drops the user's comments. Prefer a comment-preserving edit and report any client where you cannot.
- Keep unrelated servers, env keys and arguments the user added. Merge provider variables into the existing env instead of replacing it; show detected variables in the plan.
- Never write secrets you can avoid. If a key must be present, put a reference to it, not the value.

## Uninstall removes only what you own

1. Preflight every client first. If any client fails preflight, remove nothing and say which one blocked.
2. For each client: re-read, refuse if it changed since preflight, remove only the owned entry, back up, write, read back, restore on a failed check.
3. Stop at the first failure and tell the user to fix it and rerun.
4. Keep: other servers, user data and settings, engine installs, anything in a read-only layer, symlinked paths, and the config file itself. Report these as `retained` with a reason, not as errors. A missing proof of ownership in a shared file retains the entry without blocking other clients.
5. Remove the skill files your tool installed by name prefix or manifest, and leave a different skill of the same name alone.

## The repair-command trap

A reference tool's `doctor` called an entry "a different copy or shape of the command" when the user had added `--all-tools`, then recommended `setup`. `setup` writes the plain command, so it silently dropped the flag and the server fell back to a small default toolset. The tool's own skill had to warn agents not to run it.

Rules that prevent this:
- Compare shape by identity and let the repair preserve arguments and env you do not own. If you cannot, `doctor` must not recommend the writer for that case.
- Test it: an entry with an extra user flag must come out `unchanged` or with the flag intact.
- As the agent: read the target entry before running any repair. If it carries user flags, leave it alone and add clients by hand. A dry run is safe because it changes nothing.

## Fault-injection tests

Cover each with a test, not only the happy path: file changed between plan and write; verification failure that triggers restore; restore failure message; backup path occupied by different bytes; non-regular or linked backup; foreign and unknown entries refused; owned entry with extra flag preserved; comments, CRLF and BOM kept; transient launcher path refused; uninstall with one unreadable file removing nothing.
