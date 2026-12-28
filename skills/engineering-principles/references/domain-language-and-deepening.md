# Domain language and deepening reviews

Read when a domain term is fuzzy, overloaded or contradicted by the code, when writing a glossary, or when asked to find where a codebase's architecture should improve.

## Settle the language

Reading a glossary for vocabulary is routine. This is for changing it.

- A term that conflicts with the glossary is raised at once: "the glossary says X, you seem to mean Y; which?"
- An overloaded word is split into named concepts. A generic noun (event, status, type) that means two things in one context is qualified by its owner; across contexts, the context already qualifies it.
- Test a relationship with a concrete edge case, then compare the answer with the code and surface any contradiction.
- Write each term down when it is settled, not in a batch at the end.

Glossary file, unless the project has its own: `GLOSSARY.md` at the root, created with the first settled term. Each entry is the chosen term, one or two sentences on what it **is** (not what it does), and an `Avoid:` line with the rejected synonyms. Only concepts specific to this domain: no timeouts, error types or other general programming words, and no implementation detail or decision. With several bounded contexts, a root `GLOSSARY-MAP.md` lists each context, where its glossary lives and how they exchange data.

A decision that surfaces along the way earns a record only when it is costly to reverse, surprising without context and the outcome of a real trade-off; the record format is in `designing-changes`.

## Find deepening candidates

A deep module gives much behavior behind a small interface ([reuse-and-seams.md](reuse-and-seams.md) has the tests for it).

1. **Scope first.** Take the area the user named. Otherwise look where change concentrates, since that is where a better shape pays back:

```bash
git log --since="6 months ago" --format= --name-only | sed '/^$/d' | sort | uniq -c | sort -rn | head -20
```

2. Read the glossary and the decision records for that area, then explore it (a subagent in a fresh context when it is large). Note friction: one concept spread over many small files; an interface nearly as complex as its implementation; pure functions extracted for tests while the bugs sit in how they are called; coupled modules leaking into each other; code hard to test through its interface.
3. Present candidates, each with: files, problem, what would change in plain words, what gets easier to change and to test, a before and after sketch, and a strength (strong, worth exploring, speculative). Name a top pick. Use the glossary's names.
4. Raise a conflict with a recorded decision only when the friction justifies reopening it, and mark it as such.
5. Stop and ask which one to explore. Do not design interfaces before that choice; after it, use `designing-changes`.
6. When the user rejects a candidate for a reason a later review would need, offer to record it.

A visual report is optional. Write it outside the repository (a temporary directory) and give its absolute path. A page that loads scripts from a CDN runs third-party code and needs network access, so say so or keep it self-contained.
