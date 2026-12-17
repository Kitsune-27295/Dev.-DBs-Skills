# Sources: second-brain-harness

Read to see what this skill rests on and what was not checked. Retrieved or read: 2026-11-30, local files only.

| Source | Status | Used for | Reading limits |
|---|---|---|---|
| `AGENTS.md`, `CONVENTIONS.md`, `SPEC_SCHEMA_AND_LINKS.md`, `vault.map.yaml` (vault root) | read in full | zones, rules, link and source citation rules, MCP servers | none |
| `.mcp.json` (vault root) | read in full | the two servers (`second-brain`, `second-brain-write`) | none |
| `99_System/src/sb_system/cli.py`, `mcp_server.py` | read (CLI parser, tool registry, handlers) | commands, flags, 14 MCP tool names and arguments, read-only classification | `engine.py` read only in `write_note`, capture, audit, eval, remember, backup |
| `cap_runtime` (`mcp_server.py` / `mcp_gateway.py`) | read around `ApprovalGate` and read-only checks | fail-closed gate, schema freeze, registry | internal; behaviour tracks pinned `capability-ecosystem` release |
| `99_System/AGENTS.md` | read (first 60 lines) | upstream-signal rule, fail-closed defaults | rest not read |
| Previous `SKILL.md` of this skill | read | coverage check: nothing dropped, except the old claim of `sb-mcp` as a separate command (the gateway starts with `sb mcp`) | replaced |

Claims not adopted from the previous text:

- `--json` as a per-command option: in the parser it belongs to `sb` itself and goes before the command.
- `sb_map_url`: read-only MCP tool registered on the default FastMCP server (`second-brain`).
- Detailed behaviour of `consolidate`, `backup` and the staleness window beyond the one-line docstrings: described at that level only.

Not run: the CLI and MCP servers were not started in this session; behaviour is taken from source. The trigger set was not run on a host (see [trigger-evals.md](trigger-evals.md)).

Method: `skill-creation-workflow` from the Dev.-DBs-Skills pack (intent, admission, description, validation, trigger evals).
