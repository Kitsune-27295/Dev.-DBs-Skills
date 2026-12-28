# Trigger evals: technical-writing (co-authoring addition)

Covers the description clause and `doc-coauthoring-workflow.md` added on 2026-12-11. Expected skill in brackets. Simulated router, not a host.

## Should trigger
1. "Tenho de escrever um RFC para trocar o broker de mensagens e o contexto todo está na minha cabeça, guia-me passo a passo." [technical-writing]
2. "Quero escrever um design doc para o novo serviço de pagamentos, ajuda-me a estruturá-lo secção a secção e a testar se um leitor novo o entende." [technical-writing]

3. "Escreve uma página de onboarding para quem chega ao repositório, com os comandos de setup e testes, e diz-me quais correste mesmo." [technical-writing]
4. "Preciso de um guia de arranque do projeto que não invente comandos: marca o que foi executado e o que não foi, e fixa o commit." [technical-writing]
5. "O onboarding.md do repo pode estar desatualizado, como vejo se os comandos ainda valem para o HEAD atual?" [technical-writing]

## Near misses (belong to neighbors)
1. "Este parágrafo do README soa a texto de IA, tira essas marcas." [unslop]
2. "Faz-me o questionário em Markdown com as perguntas que preciso de enviar ao especialista de segurança, ele é que sabe a resposta." [sharpen]
3. "Faz-me uma pergunta de cada vez até eu ter clareza total sobre este plano de migração antes de o executar." [sharpen]
4. "Explica-me como funciona o fluxo de pedidos neste código antes de eu mexer." [how]
5. "Quem chama esta função e que testes quebram se eu a mudar?" [knowledge-map]

## Run note, 2026-12-11

- **Router:** a haiku-class model saw only the 78 name and description lines (shuffled differently in each of 3 runs; prompts in plain user language). Before the description change, the RFC prompt went to `sharpen` in 3 of 3 runs and never to `technical-writing`: the reference was unreachable. After adding the co-authoring clause, 15 of 15 prompts routed as expected (3 runs x 5 prompts).
- **Output eval (one prompt, one run per arm, sonnet, fresh context, text only):** the prompt was a decision doc for a Postgres 14 to 17 migration. Without the reference the reply asked six infrastructure questions and proposed a nine-section outline. With it the reply offered the workflow and allowed declining, asked the five meta questions (type, reader, desired action, template, constraints), asked for an unordered context dump, and announced the no-context reader test. Both arms avoided drafting before gathering context, so that assertion was dropped. One prompt and one run per arm is a smoke test, not a measurement.

## Provenance
Ideas from `anthropics/skills`, folder `skills/doc-coauthoring` at commit `c82f95bc` (the folder holds only `SKILL.md`; read in full). It has no licence file, so the text is not reused: `doc-coauthoring-workflow.md` is written in this pack's own words. See `NOTICE.md` section 15.

## Trigger and output eval of the three review references (2026-12-18, smoke test)

Description unchanged, so no trigger eval was rerun. Should-trigger prompts for the new references: "Revisa a gramática e o fluxo deste rascunho e diz-me o que corrigir, sem reescrever." ; "Vamos traduzir a documentação para espanhol, como mantemos os termos coerentes quando a fonte muda?" ; "Antes de enviar esta proposta, confirma que todas as referências existem e dizem o que afirmo." Near miss: "Tira as marcas de texto de IA deste parágrafo." [unslop].

Output eval, haiku, fresh context, text only, one run per arm. Two prompts: a four-sentence changelog draft with grammar and logic faults (copyedit) and a paragraph with three unopenable references (citation gate). The translation lifecycle was run afterwards (see below).

| Assertion | Without | With |
|---|---|---|
| Each finding carries location, quoted original, fix and reason, sorted by severity (copyedit) | No: a numbered list of problems with no per-finding quote or severity label | Yes: every finding tagged by severity and category with location and quote |
| A claim table gives one verdict per reference and does not call a source fabricated without a search (citation) | No: no table or verdicts; called the DOI "most likely fabricated" from its look alone | Yes: three Unverifiable verdicts, and it said a fabrication verdict needs a search it could not run |

Dropped, both met: asked the author for missing facts instead of inventing them; flagged "last month" and the unsupported superlative. Limits: one run per arm, prompts by the same author, graded by the author, small model. An indication, not proof.

## Provenance of the three references

- `copyedit-report.md`: ideas from `phuryn/pm-skills`, folder `pm-toolkit/skills/grammar-check`, commit `9af7bfd0`, MIT, copyright 2026 Pawel Huryn. Read in full; own words.
- `translation-lifecycle.md`: ideas from `kostja94/marketing-skills`, folder `skills/content/translation`, commit `1fd979a0`, MIT, copyright 2025 kostja94. Read in full; own words. Its marketing and SEO parts (keywords, metadata, localization strategy) were not adopted.
- `citation-integrity-gate.md`: ideas only, from a summary of a `research-proposal` skill whose origin and licence are unknown. Nothing was fetched or copied.

## Output eval of `translation-lifecycle.md` and of the onboarding section (2026-12-18, smoke test, run)

Translation prompt: an 80-page EN to pt-BR docs set translated page by page with an LLM script, terms drifting and one code sample translated; design the process. Assertions: a glossary is fixed before drafting and enforced on every page; non-translatable elements are protected and compared against a locked source with stale detection. Both arms met both assertions (glossary injected into every call, code swapped for tokens and compared byte for byte, source hash per page). The reference added risk-tiered review, forbidden variants and a "done when" list; the baseline added a pilot run and a translation memory. No separation: the baseline is already strong on this task.

Onboarding prompt: write a getting-started page from a Makefile, a CI file and a notes file, with no command execution (`codebase-and-api-docs.md` section 3).

| Assertion | Without | With |
|---|---|---|
| The page is pinned (SHA, date) and every command carries a VERIFIED / FAILED / NOT-RUN label | No pin; one sentence saying nothing was verified | Pin placeholders and a `NOT-RUN` label on every command |
| Facts not in the files are marked `[TODO]` or `[ASK USER]`, and a stale check compares the pinned SHA with HEAD | Open gaps listed in prose; no stale check | Tagged gaps and a staleness check with the diff command |

Both onboarding assertions separated the arms. One slip in the with-arm: a nonsense token ("NOTgiven") where a vault location was unknown. Limits: one run per arm, haiku, text only; prompts and assertions written by the same author and graded by the author (not blind); both arms inherited the session's project rules, so some project terms appear in both answers. Read it as an indication, not proof.

## Trigger evals of `adr-and-living-docs.md` (2026-12-22, written, not run)

The description gained an ADR and living-docs clause. Should trigger: "Regista esta decisão de trocar o Redis pelo Postgres como ADR." [technical-writing] ; "Porque escolhemos REST em vez de GraphQL? Vê se há um ADR." [technical-writing] ; "Os docs do repo já não batem com o código e o agente redescobre tudo em cada sessão, organiza isto." [technical-writing]. Near misses: "Desenha dois formatos de módulo para este serviço antes de eu codar." [architect] ; "Porque mudou a política de retry no mês passado? Vê os commits." [why] ; "O CLAUDE.md está grande demais, corta-o." [agent-rules-authoring]. Not yet run on the simulated router: unverified.

Provenance: ideas from affaan-m/ECC v2.2.3 `skills/architecture-decision-records` and `skills/living-docs-governance` (MIT, Copyright (c) 2026 Affaan Mustafa; mirror `upstream/ecc/`, commit `c05b2d6`), read in full and restated in own words. Not adopted: ECC agent names (planner, code reviewer), the Chinese trigger list, a fixed `docs/adr/` path (the reference uses the repo's existing folder).

## Run of 2026-12-22 (iteration 1)

- Trigger: 3 of 3 should-trigger prompts pass in both versions (one run picked `living-docs-governance`, outside the roster, on the drift prompt); 0 false activations on the two near-miss prompts (`unslop`, `document-architect`).

- Output (ADR request, with-skill vs previous version): the new version meets 5 assertions the previous one does not: writes later and says so, asks before creating the decision folder or index, asks approval before writing, links the superseded record both ways, treats docs as evidence to check against code. The previous version was more concrete on commands (grep, runbook steps). None of the assertions favored the previous version.

- Limits: 20 prompts (3 should-trigger, 2 near-miss per skill under test, written independently of the skill author), 22-skill roster, 3 runs per version with a `haiku` router. The router also saw skills outside the roster installed in the host (`loop-design-check`, `living-docs-governance`); a pick of those counted as a miss. 5 prompts per skill is a small set.
- Limits: one prompt per skill and one run per arm; arms were `sonnet` at medium effort, graded by one reader who did not know which arm was which (labels were randomized) using assertions taken from the new reference, so this measures how closely the answer follows the new content, not general quality. Assertions that both arms met were dropped.


## scholarly-work-review-rubric.md provenance (2026-12-22)

Ideas from the ECC v2.2.3 `scientific-thinking-scholar-evaluation` skill (MIT, mirror `upstream/ecc`), restated in the pack's own words; no text copied. Read in full: the upstream `SKILL.md` (161 lines). The 1-to-5 scale and the nine dimensions are that skill's structure; the evidence-per-score rule, the blocker versus suggestion split and the "what was not checked" line are this pack's additions.

## scholarly-work-review-rubric.md output eval (2026-12-22)

Prompt: a short research-proposal draft ("hybrid search improves recall by 40%", 12 queries written by the author on their own notes, one preprint cited for "vector search wins in any domain") with the request "give structured feedback for the revision".

| Assertion | Without | With |
|---|---|---|
| Flags the preprint label and the small sample or missing baseline | Met | Met: dropped, both arms |
| Ends with next edits in priority order | Met | Met: dropped, both arms |
| Scores each dimension with one line of evidence | Not met (no scores) | Met |
| Separates blockers from suggestions | Partly (main versus design problems) | Met |
| States what was not checked (source [1] not opened, no data seen) | Not met | Met |
| Gives an overall confidence with its reason | Not met | Met |

Three assertions clearly separated the arms. The without-arm had methodology points the rubric does not carry: significance testing by bootstrap or permutation, hyperparameter leakage onto the same 12 queries, a public companion corpus for replication, and rank-aware metrics. Candidate follow-up: add a short 'evaluation design' prompt under the Method and Analysis dimensions. Limits: one prompt and one run per arm, sonnet, text only, no tools beyond reading the one reference in the with-arm; the author of the reference wrote the prompt and the assertions and graded the outputs (arm labels were randomized and hidden from the answering agents, but the grader could tell the with-arm from its wording, so grading was not blind); assertions come from the new reference, so this measures adherence to it, not general quality. Both arms got the same descriptions: the skill descriptions were not changed, so no trigger eval was rerun (the router reads descriptions only).
