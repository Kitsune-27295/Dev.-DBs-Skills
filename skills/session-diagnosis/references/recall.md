# Recall earlier work

Rebuild the recent working context and hand back where things stand and what to do next. Read only what the threads in scope need. Two records: the chat history (what was done and decided) and the shared record on the same code (user reports, shipped and reverted fixes, live errors) in source control, tracker, chat, docs and error tracking.

## Scope

- A full state capsule from the user (paths, branch, change): use it and skip history mining.
- Lock and state the scope first: time window (default the last 7 days), topic, workspace (default the current one; never another project's transcripts unasked). Never silently narrow "all" to recent.

## Mine the history

- Fan out to cheap parallel subagents, one slice each, ordered by real modification time, never by file name; grep the topic first and skip the current chat and subagent, eval and test chats. One or two chats: search directly.
- Each worker returns one block per chat (topic, goal, decisions, open threads, corrections, artifacts) citing the chat id; raw transcripts stay in the workers.
- Measure files before reading: [session-discovery.md](session-discovery.md), context safety.

## Sweep the shared record

- Do it by default whenever a feature, file or bug is named, one investigator per source in parallel, asking for current state, failed attempts and ongoing reports.
- Null results are findings; name and skip any unavailable source.
- Skip it only for pure activity recall with no named target ("what did I do this week").

## Verify

- Check the pull requests, branches and tickets found against live state.
- When the answer depends on what an agent actually did, read the full transcript (in bounded slices), not a trimmed copy.

## The brief

In this order: capsule (at most 5 bullets), threads, problems (at most 5 recurring ones, with reverted fixes), one concrete next move. Deeper detail goes below or is cut.

- Every thread line starts with one status tag: `[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]` or `[planned, not started]`.
- Leave adjacent work out unless it blocks this one; when too long, cut detail before threads.
- Cite chat findings by chat id and shared findings by PR, ticket, permalink or issue.
- Remove private context before anything goes to a public place.
