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
| Backend API design, workload sizing, REST/GraphQL/gRPC contracts, or Django/FastAPI endpoints | `backend-and-api-engineering` |
| Porting or migrating a legacy codebase cleanly across languages with A/B parity | `codebase-migration-protocol` |
| Fetching & verifying current official vendor/library docs via `.md` / `llms.txt` / search APIs | `official-docs-research` |
| Draw.io `.drawio` XML diagrams or standalone offline HTML architecture explainers | `diagramming-systems` |
| Safe Rust idioms (`&str`/`Cow`, `thiserror`, `clippy`, `PhantomData` typestate, LLVM PGO) | `rust-best-practices` |
| .NET/C# DI lifetimes, async hygiene, or CommunityToolkit.Mvvm source generators | `dotnet-csharp-patterns` |
| Spring Boot 3/4 Java controllers, `ProblemDetail`, AOP proxy & test-slice rules | `spring-boot-java` |
| GitHub Actions CI/CD hardening (`permissions: {}`, SHA pinning, `${{ }}` injection) | `github-actions-security-and-ci` |
| Conventional commits, PR templates, stacked PR rebases, and safe branch cleanup | `git-branch-and-pull-requests` |
| AI error analysis, LLM judges, retrieval metrics, and CI eval gates | `ai-evals` |
| Broad 7-area database audit (`DB-AUDIT.md`) vs deep engine diagnostics (Postgres/SQL Server/SQLite) | `database-audit`, `database-diagnostics` |
| Finished deliverables (`.docx`/`.pptx`/`.xlsx`/`.pdf` or fallback) & Mermaid diagrams | `deliverable-formats`, `mermaid-diagram` |
| Creating, auditing, or refactoring Agent Skills & `AGENTS.md`/`CLAUDE.md` rule files | `skill-creation-workflow`, `agent-rules-authoring` |
| Monorepo workspace ops, package authoring, and ecosystem verification (`Novo` / `NV`) | `workspace-ops`, `package-authoring`, `verify-cap`, `component-authoring`, `ecosystem-ops`, `verify-nv` |
| Scope `02-media-and-video` (FFmpeg, SVG, motion, raster images) | `ffmpeg`, `svg-character-animation`, `motion-graphics`, `raster-image-workflows` |
| Scopes `03-game-dev`, `04-cad-and-3d`, `05-product-and-ops` | `phaser-animations`, `freecad-python-scripting`, `brain-dump-capture`, `meeting-minutes`, `product-launch-and-store-notes` |
| Scope `06-second-brain` (Obsidian, capture/ingest, web research, doc layout, SB harness) | `obsidian-markdown`, `obsidian-bases`, `json-canvas`, `source-ingest`, `web-research-agent`, `document-architect`, `weak-signal-synthesizer`, `second-brain-harness`, `verify-sb` |
| Scope `07-narrative-vault` (canon, chapters, story arcs, drafting, psychology, audits) | `canon-query`, `chapter-workflow`, `scene-drafting`, `story-arc`, `story-coauthor`, `story-critique`, `prose-revision`, `character-psychology-profiler`, `conflict-arbitration`, `dossier-compile`, `fact-placement`, `foreshadowing-audit`, `lore-brain-dump`, `narrative-architecture-audit`, `reader-sim`, `revision-pass`, `tone-and-voice-audit`, `authors-council`, `anime-image-prompt-synthesis` |
