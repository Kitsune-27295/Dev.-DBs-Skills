# Release and sync

## Release

1. Branch from `main`, one logical change per pull request.
2. Set the version in `package.json` and `.claude-plugin/marketplace.json` (the check compares them) and add a
   [CHANGELOG](../../CHANGELOG.md) entry.
3. `npm run verify`, push, open the pull request.
4. Merge only when the required `verify` check passes, then tag `vX.Y.Z`.

`npx github:` users follow `main`, so a merge is a release for them. For a stable install pin a commit or a tag:
`npx -y github:Kitsune-27295/Dev.-DBs-Skills#<commit>`. There is no `v7.*` tag yet; `legacy-v6.0.0` is the last
catalog of 150 skills.

## Update an installed clone

```bash
node bin/cli.mjs sync                 # default: ~/.gemini/mcp-servers/dev-dbs-skills
node bin/cli.mjs sync --dir <path>    # or DEV_DBS_MCP_DIR
```

It refuses a clone with local changes, fast-forwards to `origin/main`, runs `npm ci --omit=dev` and checks the
result. Restart the MCP server afterwards.

## Roll back

In the installed clone: `git checkout <previous tag> && npm ci --omit=dev` (or only the checkout before v7), then
restart the server.

## Upstream mirrors

[`upstream/`](../../upstream/README.md) holds pinned copies of the sources the skills came from or study. The
`sync-upstream` workflow refreshes them daily and opens a pull request.
