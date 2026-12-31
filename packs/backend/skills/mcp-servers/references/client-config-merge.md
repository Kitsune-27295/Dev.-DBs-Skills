# Editing client config files safely

Client paths and formats change: probe the client or its docs; keep no hard-coded table from memory.

## Plan, then write
- A dry run lists per client: file, action (create, update, unchanged, skip), backup path, exact command and env. Apply after approval.
- `doctor` only reads; `setup` is the only writer.
- Write user scope by default; project files only on explicit request.
- Preflight every target before changing any: parse with the parser you will write with; refuse invalid, non-regular, unresolvable or ambiguous files (duplicate keys) and say why.

## Ownership
Decide from the command the entry launches, never its name: **owned** (a command your tool writes or wrote), **foreign**, or **unknown** (relative paths, variables). Never overwrite foreign or unknown entries.

## Launcher
Absolute runtime plus absolute script. Not a package runner (cache and version drift), not a temporary or per-shell path. Verify it starts and reports the expected server name.

## Context budget per tool
Some clients take a per-tool load flag (one writes `eager: true` under the tool's name; key names vary, so read the
client's docs). Mark eager only the few tools most sessions use and leave the rest deferred, since every eager schema
costs context on each request. Write the flag only for tools your server defines.

## One server, two hosts
When a package serves two hosts (for example an IDE agent and a CLI), keep one manifest per host that points at the same
server endpoint. Prefer the host's OAuth flow over a key in config; an API-key fallback reads the key from the
environment. Send a different origin or client-name header per host so usage can be told apart. Test that every
manifest has the same endpoint, or generate them from one source.

## Backup, write, verify
1. Back up only if content will change; create exclusively, owner-only; never overwrite a different earlier backup (add a content hash to the name).
2. Stop if the file changed since the plan.
3. Write a temporary file in the same folder, flush, rename over.
4. Read back and parse; on failure restore, and if that fails print the backup path.
5. Report per file: configured, unchanged, blocked, failed, rolled back.

On Windows, requested file modes are not proof of permissions.

## Preserve
Keep comments, line endings, BOM, other servers, and env keys and arguments the user added. Do not reserialize JSONC as JSON. Reference a secret instead of writing it.

## Uninstall
Preflight all; remove only owned entries; keep the file, other data and anything read-only, and report what was retained.

## Repair trap
A repair that rewrites "non-matching" entries silently drops flags the user added. Read the entry first; an owned entry with extra flags stays as it is or keeps them. `doctor` must not recommend a writer that would lose them.

## Tests
Changed between plan and write; verification failure and restore; occupied backup path; foreign entry; extra flag preserved; comments and CRLF kept; one unreadable file during uninstall.
