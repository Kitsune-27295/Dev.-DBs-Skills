# Trigger evals

Last verified 2026-12-02

Should trigger `obsidian-vault-cli`:

1. "Use the Obsidian CLI to append today's standup to my daily note."
2. "Rename `Projeto Alfa` to `Projeto Beta` in my vault without breaking any links."
3. "Quero que o Claude Code e o Codex editem o mesmo cofre do Obsidian sem um estragar o trabalho do outro."
4. "Instala o conector oficial do Obsidian e liga a CLI para o agente ler as minhas notas."
5. "Is it safe to let an agent run `obsidian eval` or delete notes permanently in my vault?"
6. "Lista as notas órfãs e os links quebrados do meu cofre pela linha de comando."

Near-miss, belongs elsewhere:

1. "Write the frontmatter, callouts and wikilinks for this note in valid Obsidian Flavored Markdown." Expected: the official `obsidianmd/obsidian-skills` (`obsidian-markdown`); this pack does not own the format rules.
2. "Remember across sessions that I prefer pnpm and keep a lessons log." Expected: `agent-memory`.
3. "Draw this request flow as a Mermaid sequence diagram inside my note." Expected: `mermaid`.
4. "Where should the tutorial, the how-to and the reference live in our docs site?" Expected: `diataxis-documentation-architecture`.
5. "Trim what my agent loads every turn and design sensors for the harness." Expected: `context-and-harness-engineering`.
