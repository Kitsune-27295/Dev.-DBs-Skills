# Orchestration & Start-of-Task Protocol (Consolidated from `a13b0d2` + start-of-turn discipline)

1. **Tiny task or subagent:** Skip routing ceremony.
2. **Start-of-turn discipline:** Before exploring files or improvising steps on non-trivial work, scan skill descriptions once and invoke matching skills—do not skip a matching domain skill by rationalizing that a task looks simple or exploratory first.
3. **Selection & order:** Read `AGENTS.md` / `CLAUDE.md` once, classify goal/risk/ambiguity, check descriptions only, and load **at most 3** matching skills in order: **process/diagnosis (`sharpen`, `architect`, `why`, `tdd`) -> implementation -> review (`interrogate`) -> verification**.
4. **Precedence & host adaptation:** Safety & correctness > explicit user prompt > project instruction files (`AGENTS.md`/`CLAUDE.md`) > skills > defaults. Map subagent/tool names per the matching guide in `references/docs/harness/`.
5. **Size classes & gates:** `trivial` (act + check), `small` (1-line plan + act + verify), `standard` (clarify/plan/implement/review), `large` (written plan + per-unit checks + commit/plan human gates).
6. **Advisory vs Enforced:** Instruction files are advisory; permissions, hooks, types, and CI (`correct`) are deterministic.

## New specialist routes

| When working on | Route to |
|---|---|
| Dockerfiles, Containerfiles, Compose hardening, or rootless Podman / Quadlets | `docker-and-podman` |
| React / Next.js waterfalls, client bundles, Server Actions, or re-renders | `react-nextjs-performance` |
| Design tokens, color/spacing/type scales, WCAG contrast, or component handoff | `ui-design-system` |
| GSAP plugins (`Flip`, `Draggable`, `SplitText`, `MorphSVG`, `DrawSVG`, `Observer`) | `gsap-plugins` |
| MCP servers, tools/resources/prompts, OAuth/stdio/HTTP lifecycle | `mcp-server-architect` |
| Vault & codebase knowledge graph / CLI operations | `knowledge-map` |
