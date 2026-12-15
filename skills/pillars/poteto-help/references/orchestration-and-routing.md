# Orchestration & Start-of-Task Protocol (Consolidated from `a13b0d2`)

1. **Tiny task or subagent:** Skip routing ceremony.
2. **Read project rules once:** `AGENTS.md` / `CLAUDE.md`, classify goal/risk/ambiguity, check skill descriptions only, load **at most 3** plainly matching skills in order: **process -> implementation -> review -> verification**.
3. **Precedence:** Safety & correctness > explicit user prompt > project instruction files > skills > defaults.
4. **Size classes & gates:** `trivial` (act + check), `small` (1-line plan + act + verify), `standard` (clarify/plan/implement/review), `large` (written plan + per-unit checks + commit/plan human gates).
5. **Advisory vs Enforced:** Instruction files are advisory; permissions, hooks, types, and CI (`correct`) are deterministic.

Also check `mcp-server-architect` (MCP servers, tools/resources/prompts, OAuth/stdio/HTTP lifecycle) and `knowledge-map` (vault & codebase knowledge graph / CLI operations) when working with MCP servers or Obsidian/codebase vaults.
