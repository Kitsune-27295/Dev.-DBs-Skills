# Interfaces, Backends and Plugins: Exposing a Study or Build Tool Safely

Read when you wrap a study or build capability as a command, a server for coding agents, or a plugin, or when you drive a coding-agent program as a builder. Sources: [sources.md](../sources.md) · Last verified 2026-11-30

## 1. One capability, four doors

A capability is defined once and reached by one id as a screen action, a subcommand, a server tool and an agent tool. Every screen action also works headless; a capability table records any missing door ([gates-scans-and-parity.md](gates-scans-and-parity.md) section 6); there is one function that builds the engine, so commands, plugins and settings never differ per door.

## 2. Command-line contract

Subcommand per tool (kebab-case of the id); arguments as `--key value`, or JSON from a file or standard input; global flags for output format, project folder, mode and run permission; exit 0 success, 1 failure, 2 usage error, 130 interrupted; an environment variable marks an agent-started command, which may only tighten policy. Typical rebuild calls: target plus request; request from standard input; continue a project; edit a folder in place; pick builder, backend and asset generation; cap rounds. Output is structured; failure output says what ran, what it printed and where the log is.

## 3. Server for coding agents (MCP-style): safe exposure checklist

- **Least capability by default**: list a core set only; more groups are enabled on request; a restricted mode hides sign-in and run tools; "all tools" is an explicit flag that a recovery step must not drop.
- **Explicit roots**: refuse to start without a read root and a write root, and refuse access outside them. Pass them; do not default to the home folder.
- **Effects declared on the tool**: tools that run target code or change a device return a consent-required refusal until the person agrees. Mark tools that carry target content (decompiled text, page text, logs) as untrusted at the tool level, not by a list of names that can drift. Compare canonical ids, not raw names.
- **Result shape**: structured content plus a short text summary; large output becomes an id plus a resource the client reads in pages; every result states its limitations and coverage.
- **Protocol hygiene**: check the type of a protocol field, not only its presence (a null progress token is not valid); support cancellation; one JSON message per line needs a line cap at least as large as the biggest legitimate message, tested with a multi-megabyte line; a handshake that succeeds does not prove tools are exposed, so verify against a fake client, including the no-tools case (an empty list must never mean "all enabled").
- **Names**: letters, digits, underscore and hyphen only; no dots.
- **Secrets**: never in output, journals or plugin listings.
- **Agent environment**: offer exactly the tools the job needs; a small model given forty picks wrongly.

## 4. Connecting a coding-agent app (setup, doctor, uninstall)

Order: diagnose, plan with a dry run, show the plan to the person, apply, restart the app, verify the tools appear. Back up any file you edit and keep the backup name unique; uninstall removes only the entries you added. Read the existing configuration first: never rerun setup so that it drops a flag the entry already has. Reproduce a failure with the real program before believing a log's wording (one client reports any command that will not start as the same generic "not found"). Ship the command-line program beside the app in every package and run it from the finished package.

## 5. Driving a coding agent as the builder

| Concern | Rule |
|---|---|
| Launch | Headless mode of the vendor's own program, task on standard input or a file (command lines have length limits), a working folder per project |
| Turn end | The stream's own final event ends a turn, not process exit; stop waiting shortly after it and do not report that as stopped |
| Permissions | A permission-prompt tool routes every non-trivial action to a decision step; interactive question tools of the agent are disabled in favour of your own ask channel |
| Tools | Strict tool configuration so only your server is offered; verify the server started before the first turn |
| Resume | Keep what the session id points to with the project; "session not found" is a typed condition, never retried |
| Cost | A resumed or forked session reports running totals; add only the increase |
| Reach | Agents honour outside-only mode to different degrees; keep a table of what is live-verified, treat the rest as unverified |
| Backends | A hosted model API, a local server with a common protocol, or an agent program. A routing provider needs your required parameters stated; an unset limit may mean the largest |

## 6. Optional asset generation

Opt in, with the person's own key and per-project budgets; check the key per provider where it is read (a provider needing none works without one). Generated images and models carry the provider's terms; record provenance.

## 7. Plugins

Two kinds: separate tool servers (stdio or HTTP; ask before each call; results recorded as evidence from an external service; tool ids prefixed by the plugin id; clashes skipped) and component plugins (see [legal-and-safety.md](legal-and-safety.md) section 9). Plugin API versions follow semver: compatible means the same major, and the same minor while major is 0. Example skeletons are product-specific and excluded; the contract above is what to copy.

## 8. Extension seams, engines, viewer

Seams, one owner each: a tool spec, a target kind, a check, a stack row, a toolchain recipe, an agent adapter, an asset provider, an external engine (installed from a pinned hash, after looking for an existing install), a persisted file (version plus migration), a screen, a UI language. Find programs by PATH and known folder roots, prefer an existing install, and say "not found" only after your own lookup. A viewer compiled to run in the browser means the file never leaves the machine; say so and serve restrictive headers.
