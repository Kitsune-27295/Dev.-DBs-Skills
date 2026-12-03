---
name: domain-modeling
description: Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR.
---

# Domain Modeling

Actively build and sharpen the project's domain model as you design. This is the *active* discipline: challenging terms, inventing edge-case scenarios, and writing the glossary and decisions down the moment they crystallise. (Merely *reading* `GLOSSARY.md` for vocabulary is not this skill: that's a one-line habit any skill can do. This skill is for when you're changing the model, not just consuming it.)

## File structure

Most repos have a single context:

```
/
├── GLOSSARY.md
├── docs/
│   └── adr/
│       ├── 0001-event-sourced-orders.md
│       └── 0002-postgres-for-write-model.md
└── src/
```

If a `GLOSSARY-MAP.md` exists at the root, the repo has multiple contexts. The map points to where each one lives:

```
/
├── GLOSSARY-MAP.md
├── docs/
│   └── adr/                          ← system-wide decisions
├── src/
│   ├── ordering/
│   │   ├── GLOSSARY.md
│   │   └── docs/adr/                 ← context-specific decisions
│   └── billing/
│       ├── GLOSSARY.md
│       └── docs/adr/
```

Create files lazily: only when you have something to write. If no `GLOSSARY.md` exists, create one when the first term is resolved. If no `docs/adr/` exists, create it when the first ADR is needed.

### Module-local files

Before adding a glossary, ADR folder or rules file inside one module, discover its boundary first: what it is responsible for, what it is explicitly not responsible for, which state it owns, and who really consumes it (check the code, not the folder name). Then apply two limits:

- Module-local rules only **add** to the global ones (stricter or more specific); they never waive or contradict them. A local exception belongs in a decision record that cites the global rule.
- Do not create a local file that only restates the global one: if there is nothing module-specific to say, create nothing.

## During the session

### Challenge against the glossary

When the user uses a term that conflicts with the existing language in `GLOSSARY.md`, call it out immediately. "Your glossary defines 'cancellation' as X, but you seem to mean Y. Which is it?"

### Sharpen fuzzy language

When the user uses vague or overloaded terms, propose a precise canonical term. "You're saying 'account': do you mean the Customer or the User? Those are different things."

### Discuss concrete scenarios

When domain relationships are being discussed, stress-test them with specific scenarios. Invent scenarios that probe edge cases and force the user to be precise about the boundaries between concepts.

### Cross-reference with code

When the user states how something works, check whether the code agrees. If you find a contradiction, surface it: "Your code cancels entire Orders, but you just said partial cancellation is possible. Which is right?"

### Update GLOSSARY.md inline

When a term is resolved, update `GLOSSARY.md` right there. Don't batch these up: capture them as they happen. Use the format in [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md).

`GLOSSARY.md` should be totally devoid of implementation details. Do not treat `GLOSSARY.md` as a spec, a scratch pad, or a repository for implementation decisions. It is a glossary and nothing else.

### Offer ADRs sparingly

Only offer to create an ADR when all three are true:

1. **Hard to reverse**: the cost of changing your mind later is meaningful
2. **Surprising without context**: a future reader will wonder "why did they do it this way?"
3. **The result of a real trade-off**: there were genuine alternatives and you picked one for specific reasons

If any of the three is missing, skip the ADR. Use the format in [ADR-FORMAT.md](./ADR-FORMAT.md).

When a decision changes, the new ADR replaces the old one (default: delete the old, git keeps it; keep-superseded only for repos that already do so). The rule and its exception are in [ADR-FORMAT.md](./ADR-FORMAT.md#when-a-decision-changes).

### A term missing from the glossary is a signal

When a concept you need has no entry, either you are inventing language the project does not use (reconsider the word) or there is a real gap. In an interview, ask which; when it is a real gap, resolve the term and add it inline.

## Related skills in this pack

- `arc42-api-contracts-architecture`: deeper guidance on architecture decision records.
- `defensive-domain-modeling`: domain-driven design heuristics and bias checks.
- `grilling`: pairs with this skill during interviews.
- `to-spec`: specs use the glossary this skill maintains.

## Deep references

- [references/sources.md](references/sources.md): upstream provenance, MIT license and local differences.
- [ADR-FORMAT.md](ADR-FORMAT.md): upstream supporting file.
- [GLOSSARY-FORMAT.md](GLOSSARY-FORMAT.md): upstream supporting file.
