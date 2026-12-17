# Trigger evals: technical-writing (co-authoring addition)

Covers the description clause and `doc-coauthoring-workflow.md` added on 2026-12-11. Expected skill in brackets. Simulated router, not a host.

## Should trigger
1. "Tenho de escrever um RFC para trocar o broker de mensagens e o contexto todo está na minha cabeça, guia-me passo a passo." [technical-writing]
2. "Quero escrever um design doc para o novo serviço de pagamentos, ajuda-me a estruturá-lo secção a secção e a testar se um leitor novo o entende." [technical-writing]

## Near misses (belong to neighbors)
1. "Este parágrafo do README soa a texto de IA, tira essas marcas." [unslop]
2. "Faz-me o questionário em Markdown com as perguntas que preciso de enviar ao especialista de segurança, ele é que sabe a resposta." [sharpen]
3. "Faz-me uma pergunta de cada vez até eu ter clareza total sobre este plano de migração antes de o executar." [sharpen]

## Run note, 2026-12-11

- **Router:** a haiku-class model saw only the 78 name and description lines (shuffled differently in each of 3 runs; prompts in plain user language). Before the description change, the RFC prompt went to `sharpen` in 3 of 3 runs and never to `technical-writing`: the reference was unreachable. After adding the co-authoring clause, 15 of 15 prompts routed as expected (3 runs x 5 prompts).
- **Output eval (one prompt, one run per arm, sonnet, fresh context, text only):** the prompt was a decision doc for a Postgres 14 to 17 migration. Without the reference the reply asked six infrastructure questions and proposed a nine-section outline. With it the reply offered the workflow and allowed declining, asked the five meta questions (type, reader, desired action, template, constraints), asked for an unordered context dump, and announced the no-context reader test. Both arms avoided drafting before gathering context, so that assertion was dropped. One prompt and one run per arm is a smoke test, not a measurement.

## Provenance
Ideas from `anthropics/skills`, folder `skills/doc-coauthoring` at commit `c82f95bc` (the folder holds only `SKILL.md`; read in full). It has no licence file, so the text is not reused: `doc-coauthoring-workflow.md` is written in this pack's own words. See `NOTICE.md` section 15.
