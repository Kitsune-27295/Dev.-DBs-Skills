# Diagrams, safe edits and cold readers

## Before editing existing text

List what must not change: names, numbers, dates, conditions and exceptions, commands, quoted messages, open questions. Edit, then check each item against the result, since a smoother sentence can drop an "unless" unnoticed. If a fact looks wrong, flag it to the author instead of correcting it in passing. When others cite items of the document by number, keep each number stable and never give a removed item's number to a new one.

## Diagrams

Draw one only when it shows a structure faster than the prose: an order of steps, an exchange between parties, a lifecycle, a set of relations or a branching decision. Comparisons go in a table, independent items in a list, exact values in text. As a rule of thumb, prose over about eight lines that makes the reader hold an order in memory is a candidate.

Linear instructions and reference material are not flowcharts: use a numbered list or a table.

- List the nodes and edges before writing syntax. Each traces to a file, a configuration key or a documented fact. Mark inferences, and label a proposed design as proposed.
- Names, numbers and commands the reader needs stay in the prose too; the diagram shows the shape.
- **Parsed is not rendered.** A syntax check misses failures that appear only when the diagram is drawn, and a fenced block in an HTML page draws nothing unless a renderer is loaded. Say which check ran: parsed, rendered in the target viewer, or neither. Viewers may run older versions of the diagram engine.
- A committed diagram must pass both checks before it lands: it parses in Mermaid and it renders in the chosen renderer.
- **Restyling changes no meaning.** Keep every node, edge, direction of an arrow, label, cardinality, member and message order. Compare node and edge counts with the original. If something must go, say so.

## Cold-reader test for a long document

Write five to eight questions the intended reader must be able to answer, with the expected answers. Give only the document to a reader in a fresh context (a person, or a subagent without your conversation) and compare. A wrong or missing answer points to a gap in the text: fix the text, not the reader's prompt. You cannot run this on yourself, because you already know the answers; if no other reader is available, say the test was not run.
