# Writing documents for agents: pointers, hierarchy, completion criteria, pruning

Read when writing, splitting or pruning the body or the descriptions of a skill, and when the reader asks why an agent skips, rushes or ignores part of a document. Origin: `productivity/writing-for-agents` and its `SKILL-MECHANICS.md` from mattpocock/skills (MIT; see [sources.md](sources.md)), kept near-verbatim and trimmed. The levers apply to any document an agent consumes (a skill, an always-loaded instruction file, a doc reached by a pointer); the packaging differs, the writing does not, because the agent should take the same _process_ every run rather than produce the same output.

Not repeated here, each has its owner: specification facts, frontmatter keys and size limits live in [skill-spec-and-authoring-rules.md](skill-spec-and-authoring-rules.md); description patterns and trigger tuning in [description-writing-and-trigger-evals.md](description-writing-and-trigger-evals.md); placement, size and layering of always-loaded instruction files (CLAUDE.md, AGENTS.md) in `agent-rules-authoring`.

## Context pointers

A **context pointer** is a reference held in the agent's context that names some out-of-context material and encodes the condition for reaching it. A skill's description is one; a line in an instruction file naming a doc is the same object. The pointer's _wording_, not its target, decides when the agent reaches the material and how reliably. A must-have target behind a weakly worded pointer is a variance bug: sharpen the wording first, and inline the material only if sharpening fails.

A pointer does two jobs: state what the material is, and list the **branches** that should trigger reaching it (a branch is a distinct case the document handles, so different runs take different paths through it). Every word of an always-loaded pointer costs on every turn, so it earns even harder pruning than the body:

- **Front-load the leading word**: the pointer is where it does its triggering work.
- **One trigger per branch.** Synonyms that rename a single branch are one branch written twice; collapse them and keep only genuinely distinct branches.
- **Cut identity the body already carries.**

## The two loads

Every document and pointer you add spends one of two budgets:

- **Context load**: the cost of always-loaded material on the agent's window (an instruction-file line, a skill description), spending tokens and attention whether or not it fires.
- **Cognitive load**: the cost on the human, who is the index: which documents exist and when to reach for each. Not a cost to minimise: it is the price of human agency; spend it where human judgement matters, remove it where it does not.

Material reached only through a pointer escapes context load at the price of the pointer's own line; material with no pointer at all rides entirely on cognitive load.

## Information hierarchy

A document is built from two content types: **steps** (the ordered actions the agent performs) and **reference** (definitions, rules, facts consulted on demand). They mix freely: all steps (a recipe), all reference (a review's rules), or both. The core decision is where each piece sits on a ladder ranked by how immediately the agent needs it:

1. **In-file step**: the primary tier; what the agent does, in order.
2. **In-file reference**: consulted on demand. Often a legitimately flat peer-set (every rule of a review on one rung), which is fine, not a smell.
3. **Disclosed reference**: pushed out into a separate file reached by a context pointer, loaded only when the pointer fires. It spans a sibling file in the same folder through fully external reference that any document can point at.

Push too little down and the top bloats; push too much and you hide material the agent actually needs. That tension is the whole decision.

**Progressive disclosure** is the move down the ladder (out of the main file and behind a pointer) so the top stays legible. It is not primarily a token optimisation: it is how the hierarchy is protected. Branching is the cleanest test: inline what every branch needs, and push behind a pointer what only some branches reach. When a document has steps, in-file reference that should be disclosed buries them and makes attending to them a coin-flip: a variance lever, not just a legibility one.

**Co-location** is the within-file companion: the ladder decides _how far down_ a piece sits, co-location decides _what sits beside it_. Keep a concept's definition, rules and caveats under one heading so reading one part brings its neighbours with it. The test: the document should read like documentation written for the agent. (Distinct from duplication, which repeats one meaning in two places; scattering fragments one meaning across many.)

**Sprawl** is the failure mode: a document simply too long, even when every line is live and unique. Attention thins across the excess. The cure is the ladder: disclose reference behind pointers, and split by branch or sequence so each path carries only what it needs.

## Steps and completion criteria

Every step ends on a **completion criterion**, the condition that tells the agent the work is done. Two properties make it a lever:

- **Clarity**: can the agent tell done from not-done? A vague bound ("understanding reached") invites **premature completion**: ending the step before it is done, attention slipping to _being done_. The visible steps still ahead (the **post-completion steps**) supply the pull; the criterion's clarity is the resistance. Defend in order: **sharpen the bound first** (local and cheap); only if it is irreducibly fuzzy _and_ you observe the rush, hide the later steps by splitting the sequence. Hiding only works across a real context boundary (a hand-off or a subagent dispatch); an inline call leaves the later steps in context and clears nothing.
- **Demand**: how much it requires. "Every modified model accounted for" forces thorough work where "produce a change list" does not. Demand drives **legwork** (the digging within the work, latent in the wording rather than written as its own step), and it is not step-bound: "every rule applied" binds a body of flat reference just as "every step done" binds a sequence.

The strongest criteria are both checkable and exhaustive.

## When to split

Splitting one document into two spends one of the two loads, so split only when the cut earns it:

- **By sequence**: split a run of steps where the post-completion steps tempt the agent to rush the one in front of it. Keeping them out of view drives more legwork on the current task. Beware the reverse: merging sequences exposes each step's later steps to what follows, inviting premature completion.
- **By invocation** (skills only): see "Skill mechanics" below.

## Leading words

A **leading word** is a compact concept already living in the model's pretraining that the agent thinks with while running the document (_lesson_, _fog of war_, _tracer bullets_). Repeated as a token, never as a sentence, it accumulates a distributed definition and anchors a whole region of behaviour in the fewest tokens, by recruiting priors the model already holds. Coining your own works if you define it clearly, but a made-up word recruits no priors: you pay in definition tokens what a pretrained word gives free; reach for an existing word first.

It anchors twice. In the body, _execution_: the agent reaches for the same behaviour every time the word appears, and inside flat reference it focuses attention on a class of thing to look for. In a pointer, _invocation_: when the same word lives in your prompts, your docs and your codebase, the agent links that shared language to the material and reaches it more reliably.

Hunt for restatements to retire: a triad spelled out at three sites, a pointer spending a sentence to gesture at one idea.

- "fast, deterministic, low-overhead" becomes _tight_ (a _tight_ loop).
- "a loop you believe in" becomes _red_, turning a fuzzy gate into a binary observable state (the loop goes _red_ on the bug, or it doesn't).

You win twice: fewer tokens, and a sharper hook for the agent's thinking.

**Negation** is a risk beside this lever (which form fits which failure, and when a prohibition is right: [discipline-skills.md](discipline-skills.md)): steering by prohibition drags the forbidden behaviour into context and makes it _more_ available, not less (_don't think of an elephant_). Prompt the **positive**: state the target behaviour ("write one-line comments") so the banned one is never spoken. A prohibition earns its place only as a hard guardrail you cannot phrase positively; even then, pair it with the positive target.

## Pruning

- Keep each meaning in a **single source of truth**: one authoritative place, so changing the behaviour is a one-place edit. **Duplication** costs maintenance and tokens, and inflates a meaning's prominence on the ladder past its real rank. (A leading word is the deliberate inverse: it repeats a token on purpose, never the meaning.)
- The **environment** is a source of truth too (`package.json` scripts, config files, the directory layout, `--help` output), and a document that restates it is a **cache**, earning its load only when the lookup is expensive. Cache what the agent cannot find by looking: the unwritten convention, the reason behind a choice, the gotcha no config confesses. Leave one-file, one-command lookups to the environment, where they cannot go stale.
- Check every line for **relevance**: does it still bear on what the document does? A line loses relevance by never bearing on the task (mere exposition, or a branch that should be disclosed) or by going stale. Without a pruning discipline the default fate is **sediment**: stale layers that settle because adding feels safe and removing feels risky.
- Hunt **no-ops** sentence by sentence: an instruction the model already obeys by default pays load to say nothing. The test (does it change behaviour versus the default?) is model-relative, not reader-relative: settle a disagreement by running the document, not by debate. When a sentence fails, delete the whole sentence rather than trim words from it. The test also grades leading words: a word too weak to beat the default (_be thorough_ when the agent is already thorough-ish) is a no-op, and the fix is a stronger word (_relentless_), not a different technique.
- In prompts, delete redundant instructions and excess templates.

## Skill mechanics: invocation, splitting, routers

Two invocation choices, trading the two loads:

- A **model-invoked** skill keeps a `description`, so the agent can fire it autonomously and other skills can reach it. You can still type its name: a description only ever adds agent discovery, never removes the human's reach. The description is the skill's top-level context pointer, forced to stay loaded: permanent context load in exchange for discoverability, and it must carry the trigger branches (the pointer rules above apply in full). A model-invoked skill whose content is all reference is also one home for shared reference: another skill can invoke it, so reference needed by several skills lives in one place.
- A **user-invoked** skill strips the description from the agent's reach: only the human typing its name can invoke it, and no other skill can. Zero context load, but it spends cognitive load, since the human must remember it exists. On hosts that support it, this is a host-specific frontmatter switch (upstream uses `disable-model-invocation: true`, with a human-facing one-line description); keep the key in a host-specific copy, because portable skills carry `name` and `description` only (see [skill-spec-and-authoring-rules.md](skill-spec-and-authoring-rules.md)).

Pick model-invocation only when the agent must reach the skill on its own, or another skill must. If it only ever fires by hand, make it user-invoked and pay no context load. Shared reference that two user-invoked skills both need can live in neither (with no descriptions, neither can fire the other): push it to a plain file outside the skill system.

**Splitting by invocation** (the sequence cut is above): split off a model-invoked skill when you have a distinct leading word that should trigger it on its own (a trigger word you actually use in your prompts), or another skill must reach it. You pay context load for the new always-loaded description, so that independent reach has to be worth it.

**Router skills.** When user-invoked skills multiply past what you can remember, that cognitive load is cured by one user-invoked skill that names the others and when to reach for each, so the human has one skill to remember instead of many. It can only hint, never fire them: nothing but the human can reach a skill with no description.
