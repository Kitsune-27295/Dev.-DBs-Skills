# Understanding code

Read when asked how something works, why it is that way, where it belongs, or to help someone understand it. These are read-only: the output is a cited explanation or a recommendation. If a change follows, go back to the stage table.

State your reading of an ambiguous scope and proceed; the user can redirect. Delegate a wide exploration to a read-only subagent in a fresh context, and check its load-bearing claims before passing them on. Then present its explanation with light edits for clarity and context, without rewriting it.

## How it works

Write for a senior engineer new to the area: enough of the architecture to start working in it with confidence. Answer from the code and, when it matters, from running it. Trace the real path from entry to effect. A useful order: overview, key concepts, the flow, where things live, traps. For placement or ownership questions, show which component already owns the data and rule, and recommend one place with its cost.

A question that is a decision between alternatives gets a recommendation with a tradeoffs table. An investigation asked without code changes reports what is known, the data used and the best hypotheses.

When reporting a finished feature, say what was built, the choices and why, how the work was split and the open decisions, with a table for design alternatives.

## Why it is that way

This covers design rationale, regressions, postmortems and data-backed thresholds.

Answer from the record, not from the code: the commits and review discussions that introduced it and each later change, then decision records, issues or incident notes if that trail is thin. Cite what the authors wrote. Mark your own inference as inference, keep its hedges when you retell it, and say what the record does not answer. A threshold or measured choice needs its data, or a statement that none was found.

## Teaching it

The goal is that the person understands, not that you report.

1. Pick the few things they should leave with, from why they ask (changing, reviewing, debugging, new to it) and what they already know. Skip what they plainly know.
2. Gather how and why as above, in parallel when both matter.
3. Start with a plain definition in a sentence or two, tie it to their case, then stop. Add layers when asked.
4. Explain the problem each part solves and walk through what happens as someone uses it. A list of functions is reference, not teaching.
5. For three or more moving parts, draw a short series of diagrams that each add one part, or open the code or debugger when that is faster.
6. Skip quizzes and announcements such as "the key insight is". Say the thing.

- Show rather than only tell: open the diff, the code or the debugger whenever that lands the point fastest.
- Put the depth where the person's question is, and name the thing with its common industry name if it has one.
- Keep it a conversation: offer to go deeper or move on, and follow their lead. With no live reader, deliver it cleanly and put that offer at the end.
- No pacing theater: no "Pause" markers, and no flagging parts as hard, important or interesting; stop and let them respond.
- Use a mermaid diagram for flow or structure and an image for spatial ideas (layout, overlap, before and after), with few short labels; a single simple point needs no figure.
- These instructions are not labels: do not echo the procedure as headers or stock phrases.
- The teaching reply is the explanation itself, never a report of what you did. End with the threads worth chasing next.

For an "are we sure?" question, give your real judgment with reasons, and push back when the premise is wrong.
