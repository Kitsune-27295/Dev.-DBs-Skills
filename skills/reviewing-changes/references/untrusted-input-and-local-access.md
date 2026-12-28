# Untrusted repositories, paths, URLs, archives and local servers

Read when the diff, or your own review, runs commands inside a checkout from an untrusted source (downloaded, unpacked, a stranger's), guards a path, fetches a URL someone else can influence, unpacks an archive, serves on localhost, or edits review rules or ignore lists. Each item is a place to probe.

## Commands in an untrusted checkout

- **Read-only git is not read-only there.** Programs named in the repository's own config run on `status`, `diff`, `log -p` and `blame` (`core.fsmonitor`, `diff.external`, textconv, `filter.*.clean`; observed on git 2.55). Flags such as `-c core.fsmonitor=false --no-ext-diff --no-textconv` do not cover filters. Inspect a fresh clone, which does not copy the config or hooks (copy uncommitted files over without `.git`, or they go unreviewed), or read the files without git.
- **Flag deny-lists lose.** Bundled short flags and unique abbreviations of long options get through. Allow only parsed, known options; approving a command by its subcommand approves its flags too.

## Path guards

Compare resolved real paths, not strings: follow symlinks and junctions, and resolve the nearest existing parent for a file not created yet. Try other letter case, a trailing dot or space and `::$DATA` streams (Windows). A value that looks like a URL does not skip the path check before a file system call.

## Outbound URLs and archives

- An allow or block list is rechecked on every redirect hop (followed manually, capped), credential headers are dropped when the origin changes, and the connection goes to the address that was checked. A rule the enforcing layer cannot apply is rejected at startup, not accepted and ignored.
- Size limits on unpacked input count bytes actually produced, across nesting, not the declared size. Hitting a limit is final; no fallback path retries the same input.

## Servers on localhost

Any page open in the browser can call them, and cookies are not separated by port. Require a per-run secret, check `Origin` on WebSocket upgrades and `Host` against DNS rebinding, and keep served files inside the root after resolving them.

## Review rules

Read review rules, ignore lists and the threat model from the base branch, so the change under review cannot edit the rules that judge it.
