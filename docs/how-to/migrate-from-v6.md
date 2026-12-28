# Migrate from v6

v7 serves 18 skills instead of 150. `poteto-mode` and the two `principle-*` names that instruction files usually require
are served, rewritten and shorter. v7 is on `main`: a client that follows it, or an installed clone you `sync`, gets
it on its next update. Domain knowledge from the old catalog came back, rewritten, as opt-in
[domain packs](../../packs/README.md).

## If anything still depends on an archived skill

Instruction files that require an archived skill (any name not in `skills/`) keep working only against a
server pinned at `legacy-v6.0.0`. Do not run `sync` on that clone:

```bash
git -C <clone> fetch --tags
git -C <clone> checkout legacy-v6.0.0
```

The tag is on the remote. To run v7 next to it, clone v7 into a second folder and register it under another server
name.

## What changed for clients

| v6 | v7 |
|---|---|
| `bin/mcp-server.mjs` | Same path. Needs `npm ci` first |
| `--scope`, `bin/mcp-NN-*.mjs`, `DEV_DBS_MCP_SCOPE` | Removed; remove the arguments from client configs |
| Tools `install_skills`, `check_installed_skills` | Removed; use `node bin/cli.mjs install` |
| `list_skills` with `scope`, `category`, `cursor` | Takes only `query` |
| `get_skill` with `include_references` | Removed; use `read_skill_file` |
| `skill://index.json` | Removed; use `skills/list` (2026-07-28) or `list_skills` |
| `install_skills.py`, `check_skills.py`, `sync_mcp.py` | `node bin/cli.mjs install`, `check`, `sync` |
| `install --agent` for 16 hosts | `claude`, `agents`, `antigravity`, or `--target PATH` |
| Node 18 or later | Node 22 or later |
| Plugins `dev-dbs-all`, `dev-dbs-<scope>`, ... | `dev-dbs-authoring` (core) and one `dev-dbs-pack-<name>` per pack |
