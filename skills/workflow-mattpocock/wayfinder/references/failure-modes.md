# wayfinder: failure modes and workarounds

Read before charting a map, when a session starts writing production code, when a map grows past about ten tickets, or when a closed decision turns out wrong. Source: upstream docs page for `wayfinder` ("Common questions", "It's working if"), user reports of the upstream skill.

| Symptom | Cause | Workaround |
|---|---|---|
| The agent writes production code in a planning session. Most-reported | "Plan, don't do" can be overridden in the map's **Notes**, but the agent writes the Notes: it can write "this map carries execution" into its own file and read it back next session as permission (reported: it then built on a live server) | Read the Notes of any map you did not chart yourself. An override counts only if the human wrote or approved it. Keep implementation in separate sessions. Treat any `wayfinder:task` that looks like a slice of the build as mis-typed |
| 27 tickets charted, the rest no longer make sense by the 13th | Comprehensive planning; later tickets rest on assumptions earlier ones invalidated (the waterfall trap) | Scope the map to a bounded destination (one defined epic, not "implement V1"); prototype aggressively, because cheap concrete artifacts expose uncertainty before work depends on it. Prefer shipping small increments to planning something very big |
| A prototype ticket closed with the agent's own pick of three UI variants | The skill does not yet say the choice is the human's | The human picks the variant. Reopen the ticket and ask |
| A grilling agent answers its own questions | A HITL ticket only resolves through a live human exchange | Reject the resolution; rerun the ticket with the human present |
| Two parallel grilling sessions ask a question you just answered in the other | Sessions share no context | One ticket at a time is the safer default; if parallel, review the dependency graph first. Research tickets are the one exception |
| A closed decision turns out wrong | No official guidance; the agent tends to design around the bad decision instead of challenging it | Tell it plainly what changed: it updates the map, revises affected tickets and comments on closed ones. A map you designed to change signals wrong scope |
| Grilling questions are three paragraphs long | Verbosity of current models, not of the skill; it hides why a question is asked | Lower reasoning effort, or a plain-language instruction in global instructions. Expect heavy thinking: that is the purpose |
| Blockers are inferred from text (a tracker with no native blocking, such as self-hosted Gitea) | No dependency links | It works, but supervise it and correct the graph by hand |
| The map lives as local markdown in the repo | Material stored in the repo persists by accident | Acceptable when a public tracker would fill with agent-planning tickets; otherwise prefer the real tracker |
| Not sure whether to use it | The descriptions do not say where your task sits | Session count decides: fits one session means `grilling` or `grill-with-docs`; multi-session with an unclear route means wayfinder. Greenfield is not required |
| "Destination" is asked at the start | Ambiguous wording | It is the end of the whole map, not the first session: a spec to hand off, a decision to lock, a proof of concept, or an in-place change |
| The map is cleared but no spec or tickets exist | Wayfinder's tickets are decision tickets, all closed | Run `to-spec` on the map issue, then `to-tickets`; go straight to `implement` only when the effort turned out small |

## It is working if

- The destination is written and agreed before any ticket exists; every open ticket reads as a question; "build the X" is mis-typed or downstream of the map.
- The tracker shows the takeable tickets (native blocking) without opening the map.
- A session resolves one ticket, posts the answer, closes it, adds one line to Decisions so far, then stops.
- **Not yet specified** shrinks, and a graduated patch appears only as its ticket. An opening breadth-first grill that finds no fog stops and says the map is unnecessary.
- The session that finishes the map points to a spec, not a pull request.
