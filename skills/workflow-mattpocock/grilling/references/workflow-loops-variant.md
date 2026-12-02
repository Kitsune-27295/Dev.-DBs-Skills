# Workflow-loops variant: grill about the workflows worth specifying

Read when the user wants to be grilled about workflows they want to build, or to find the recurring loops in their work or week that are worth delegating. Origin: `in-progress/loop-me` of mattpocock/skills (MIT; see [sources.md](sources.md)); upstream marks it in progress. The grilling discipline in `SKILL.md` (design tree, rounds, recommended answers, fresh-context subagent for facts, Risks at the end) is unchanged; this variant only aims it at one vocabulary and one output.

Run a stateful grilling session whose only output is **workflow** specs. Create, edit and delete specs as the grilling resolves things, with one pack rule on top: write a spec change only for what the user has confirmed (a recommended answer is not a decision until accepted), as in [docs-variant.md](docs-variant.md).

## The loop lens

A **loop** is a recurring pattern in the user's life: their career, their week, their morning, a single repeated activity. Picturing a life as loops within loops reveals how predictable its activities really are, which is what makes them worth **delegating**. Use the lens to find loops worth specifying, and propose ones the user has not noticed.

A **workflow** is the spec of one loop, made real. You run a workflow on a loop: the loop is its running instantiation. Workflows live in `workflows/*.md` and are the source of truth.

## Vocabulary

A shared language, reached for only when a workflow calls for it, never a checklist. **Mandate nothing structural**: a workflow needs no AI, no checkpoint and no schedule unless the grilling shows it does.

- **Trigger**: what fires each run, an **event** (a new email, a new issue) or a **schedule** (every morning). Event-triggering is usually the more efficient.
- **Checkpoint**: a human-in-the-loop point where the user is asked to verify or decide. Some workflows have none and run autonomously; some use no AI at all.
- **Push right**: defer the checkpoint as far as it will go. Do maximal work before involving the human, so they are asked once, late, with everything prepared.
- **Brief**: what a checkpoint presents, a tight, decision-ready summary (what was produced, why, and a link down to the asset itself), never the raw output. The user reads a brief, not a draft. Speed of review is imperative.

## Definition of done

A workflow spec is done when an implementer agent could build it without asking a single question. Grill until then; nothing is done while a question remains (this is the empty-frontier end condition of `SKILL.md`, applied to a spec).

## The workspace

- `workflows/*.md`: one spec per workflow.
- `NOTES.md`: raw notes on the user's world, the tools they use, the channels they process and their own terminology for both. When it is empty or thin, interview them about their world before specifying anything. Sharpen fuzzy terms into canonical ones as they surface, and record them here.

Where the project already keeps a glossary or specs folder, use it instead of creating these (the lighter docs-variant rule: follow existing conventions). Turning a finished workflow spec into tickets: `to-tickets`.
