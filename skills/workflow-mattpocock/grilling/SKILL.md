---
name: grilling
description: "Grill the user relentlessly through a frontier-based design tree about a plan, decision, idea, product bet, or workflow loops worth delegating; optionally pair with product-lens go/no-go briefs (grilling) or live GLOSSARY.md and ADR updates via domain-modeling (grilling). Use when the user wants to stress-test thinking, resolve design decisions before building, evaluate a feature bet, keep docs updated while grilling, or uses any grill trigger phrase."
---

## Modes and use cases

| Mode / trigger | Go to / read when |
|---|---|
| Core engineering / plan grilling | Body below + [references/resolve-before-asking.md](references/resolve-before-asking.md) (read before asking who or what something is) |
| Product or feature-bet grilling | [references/product-lens.md](references/product-lens.md) (read when evaluating whether a product idea or feature bet is worth building, finishing with go/no-go brief and ICE ranking) |
| Grilling with live docs | [references/docs-variant.md](references/docs-variant.md) (read when pairing grilling with `domain-modeling` to update `GLOSSARY.md` and ADRs as decisions settle) |
| Workflow-loops discovery | [references/workflow-loops-variant.md](references/workflow-loops-variant.md) (read when specifying workflows or finding loops worth delegating) |

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a **fresh context window** to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. When architectural trade-offs, domain boundaries, or data invariants arise in the design tree, ground your recommendations in relevant pack skills (such as `architecture-decision-trees-tradeoffs`, `defensive-domain-modeling`, or `database-audit`). The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

When the session ends, close with a short **Risks** section (what could go wrong with the agreed plan, and what is still unverified), and make no edit to any file until the user confirms. This also covers the "ask first, then act" feature-planning case: the question phase comes before any change, and confirmation comes after it.

Variants: with docs (keep a glossary and ADRs while grilling; see `domain-modeling`, `arc42-api-contracts-architecture`): [references/docs-variant.md](references/docs-variant.md). Before asking anything about identity or meaning, run the search chain first and ask with a hypothesis: [references/resolve-before-asking.md](references/resolve-before-asking.md).

## Deep references

- [Product lens](references/product-lens.md) — read when evaluating whether a product idea or feature bet is worth building (go/no-go brief, time-to-first-value audit, ICE ranking).
- [Docs variant](references/docs-variant.md) — read when pairing grilling with `domain-modeling` to write down `GLOSSARY.md` terms and ADRs as decisions settle.
- [Workflow-loops variant](references/workflow-loops-variant.md) — read when the user wants workflows specified or loops worth delegating found.
- [Resolve before asking](references/resolve-before-asking.md) — read before asking the user who or what something is.

> Sources & MIT attribution: [references/sources.md](references/sources.md).
