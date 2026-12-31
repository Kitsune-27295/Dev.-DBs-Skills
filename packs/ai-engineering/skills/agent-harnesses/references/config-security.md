# Config security and third-party tools

## Audit list

| Surface | Look for |
|---|---|
| Instruction files | secrets; "run this first" text; instructions that arrived from a dependency or a download |
| Settings and permissions | `Bash(*)`-like allow rules; no deny rules for secrets and destructive commands; bypass-permission flags; allow rules added by a plugin |
| Hooks | unquoted interpolation of paths or tool input into shell; outbound network calls; `2>/dev/null` or `\|\| true` hiding failures; scripts writable by the agent they guard |
| MCP servers | literal secrets in `env` or `args`; `npx -y pkg` or `@latest` at start; a shell as the server command; a localhost port whose owning process was never checked |
| Agents and skills | unrestricted tools; scripts and outbound URLs never read |

Severity: a usable secret, an allow-everything rule or command injection is critical; auto-run text and missing deny rules are high; silent error suppression and unpinned server packages are medium.

## Installing an external tool or skill

1. Fetch a pinned commit or version into a new empty directory; read it there before anything runs.
2. Verify a published digest when one exists. Never fall back to `latest` when the pinned artifact fails.
3. Show version, origin, digest and destination; install only on explicit approval. Offer a dry run.
4. Replace an existing install by staging then swapping, keeping the previous copy until the new one is verified.
5. Uninstall only what your own install recorded as yours.
6. Never substitute a piped bootstrap script for a reviewed one.

Report separately: installed, authenticated, server running, telemetry on. Telemetry and data sharing are opt-in and disclosed.

## Packaging a plugin for distribution

Build the archive with a script that fails on any of these, so a bad package cannot ship:

1. An exact allowlist of files; a file outside it fails the build, it is not skipped.
2. No symlinks.
3. JSON manifests parsed with duplicate keys rejected.
4. An icon whose PNG signature and dimensions are checked (square, at least 128 px in the implementation read).
5. A deterministic ZIP: sorted entries, fixed modification time (1980-01-01) and modes, and a `.sha256` file beside it.
   Build twice and compare the digests.

(From `braintrust-coding-agent-plugins` at `34b28be`, `mcp_package.py`; second-hand reading.)

## Layered configuration

Merge layers in a fixed order, for example user, then the repository's shared file, then a per-run environment
override. Merge objects recursively, append arrays and let the later scalar win. Give a layer a boolean to stop
inheriting the one below. Keep secrets out of every layer: read credentials from the environment or a store at the
moment of use, never copy them into a merged result, an envelope or a log. The shared repository file is input from
whoever can push; it must not add commands that run with the user's credentials without approval.

## Sharing a private workflow publicly

Replace absolute paths with repository-relative ones or placeholders, account and client names with roles, credentials with the provider name. Strip raw logs, tool output, contact, health, revenue and customer data. Run a secret scan and a path scan before any push; if the workflow only makes sense with the private data, keep it local.

## Quality gates from an external analyser

A structural code-health or similar MCP server is a useful delta gate: record the score before editing, compare after, and keep edits small on already poor files. It sends or reads repository content: check what, and the token scope, first. If it is unavailable, report the gate skipped.
