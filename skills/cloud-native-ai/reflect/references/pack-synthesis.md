# Pack synthesis for `reflect`

Pack additions on top of the pstack `reflect` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Environment retrospective (mattpocock/skills retro, MIT)

Besides skill edits, a session can teach changes to the agent's environment. Read the session's own logs (default: the current session) and look for candidates in these categories, then present them ordered by severity:

- **Navigation:** a fact took long to find, or a file depends on another invisibly. Add a pointer.
- **Automated checks:** a mistake a lint, type, test or file-layout check could catch. Read the repo's existing check command and CI first: a check that exists but is unwired or silently broken is the finding. A repo with no pre-commit hook and no CI job running lint, typecheck and tests is itself a finding.
- **Coding standards:** the reviewer missed a mistake. A mechanical violation (fixed pattern, banned API, import shape, file location) gets a deterministic check (`correct`); keep written standards for judgement calls, and give them to the review agent, which carries the least context, not the implementer.
- **Instruction files:** a large `AGENTS.md` or `CLAUDE.md` whose steering should move into checks or standards; instructions that change no behavior (`agent-rules-authoring`, `no-prose`).
- **Tool economy:** expensive or token-heavy tool calls to streamline.
- **Information access:** a fact the agent needed but could not reach (for example dev-server logs, read-only access to a third-party service).

## Auto-memory curation and graduation

Audit `MEMORY.md` (~200-line index cap) and topic overflow files, prune stale or duplicate entries, graduate recurring lessons into `AGENTS.md`, `CLAUDE.md`, `.agents/rules/*.md` / `.claude/rules/*.md` (`agent-rules-authoring`), structural checks (`correct`), or extracted skills (`skill-creation-workflow`), and log recurring tool failures without runtime bloat: read [memory-curation-and-graduation.md](memory-curation-and-graduation.md).

## Additional Guides
- [`memory-curation-and-graduation.md`](memory-curation-and-graduation.md)
