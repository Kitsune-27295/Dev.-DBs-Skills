# Decision maps for efforts too large to plan

Read when an effort is bigger than one session and the route to its goal is not yet visible, so neither one design nor one task list can be written. When the route is already clear and small, skip this.

A map produces decisions, not deliverables. Wanting to start building means you are at its edge: hand off.

## The map

One index, kept where the project tracks work (its issue tracker, else a Markdown file). Creating or editing tracker items needs authorization.

| Section | Holds |
|---|---|
| Destination | what reaching the end looks like, one or two lines; settle it first, it fixes scope |
| Notes | domain, standing preferences, skills each session should load |
| Decisions so far | one line per closed question, linking to where the answer lives |
| Not yet specified | in-scope unknowns you cannot yet phrase as a question |
| Out of scope | work ruled beyond the destination, with why |

The map links and summarizes; each answer lives only in its ticket.

A ticket is one question, sized to one session, of a kind: **research** (an agent reads sources), **prototype** (try it and let the user react), **interview** (talk it through, the default), **task** (manual work a decision waits on). Never answer the user's side of a prototype or interview yourself.

Ticket or not yet? If you can state the question precisely now, it is a ticket, even if blocked. Otherwise leave it in "not yet specified", without pre-slicing it.

## Chart

1. Name the destination with the user.
2. Go broad across the open decisions. If nothing is unclear, stop and ask how to proceed: no map is needed.
3. Write the map, create the tickets you can state, then add blocking links in a second pass, when real ids exist (a placeholder number can link to an unrelated item).
4. Stop. Research tickets may run in parallel through `delegating-work`; pushing their branches needs authorization.

## Work one ticket

1. Load the map only, then pick the named ticket or the first open, unblocked, unclaimed one.
2. Claim it before any work (assign it), so parallel sessions skip it.
3. Resolve it; record the answer on the ticket, close it, add the line to the map.
4. Turn whatever is now sharp into tickets; move what fell beyond the destination to "out of scope"; fix tickets the decision made wrong.

Resolve one ticket per session, research aside. Refer to tickets by title, with the id inside the link, because people cannot read a row of numbers. The map is done when nothing is left to decide: hand it, links included, to `designing-changes`, then plan from that design.
