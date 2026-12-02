# to-spec: failure modes and workarounds

Read when a spec was published and something downstream misbehaves (an AFK agent builds the whole spec, `to-tickets` cannot read it, the template does not fit) or before publishing on a busy tracker. Source: upstream docs page for `to-spec` ("Common questions"), user reports of the upstream skill.

| Symptom | Cause | Workaround |
|---|---|---|
| An AFK poller builds the whole spec in one run instead of the ticket slices | The spec carries `ready-for-agent` ("no further triage needed", an input), but pollers for that label read it as a work order. Most-reported problem | Exclude the parent spec explicitly in the poller's prompt, or remove the label from the spec issue after `to-tickets` has run. Keep the label on the slices, not the parent |
| `to-tickets` truncates or cannot read the spec | A tracker issue may not return a very large spec in full, and there is no local copy | Do not clear or compact between `to-spec` and `to-tickets`; run both in one window so the spec is never re-fetched |
| The spec contains something you never said | Synthesis drift: a section was filled instead of left out | Treat as a defect: remove it or turn it into an open question under Further Notes. Business rules seen only in code are assumptions to confirm |
| The spec is long and you will not read it all | It is written for the agent: complete, dense, referenced; no summary mode | Read only the **seams** and the **out-of-scope** section: a wrong decision there is cheapest to catch now. A spec that surprises you means the grilling was too shallow |
| The template fits badly (refactor, module boundary) | The user-story template suits features, not interfaces and invariants | Use the implementation-decisions and testing-decisions sections; record lasting architecture as ADRs (`domain-modeling`), not in the spec |
| The spec duplicates work already filed, or omits the ADRs it respected | It does not search the tracker for overlapping issues and does not link the ADRs it follows | Search the tracker yourself before publishing in a busy area; cite the ADRs by hand |
| The spec is out of date mid-build | Nothing keeps it in sync; it is a snapshot | Treat it as disposable after shipping. Durable knowledge goes to `GLOSSARY.md` and ADRs, not into an edited spec |
| The step feels like overhead | On single-session work the spec adds a synthesis step where the model can drift | Skip it: grilling straight to `implement`. The spec pays off only on multi-session work, where tickets are disposable and the spec is the one record of the reasoning |

## Feeding it a wayfinder map

Pass the map issue (`to-spec #<map>`), not the individual decision tickets: the skill collapses the map's linked decisions into one buildable document. Looping a map straight into `implement` skips that collapse and loses the linked detail.

## It is working if

- It writes instead of starting a new interview, shows the seams before writing and proposes as few as it can.
- It uses the project's nouns; you remember making every decision in it; the out-of-scope section lists real things you refused.
