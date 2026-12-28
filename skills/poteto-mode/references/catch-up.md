# Catching the user up

Read when the user asks what changed, to be caught up, or returns to a long run. For a video version, read [catch-up-video.md](catch-up-video.md).

## Gather

- Report what changed since the user's last own message, and help them understand each change, not only where it stands.
- Notifications and subagent results do not count as the user's messages.
- Assume the user remembers their last message and nothing after it.
- The turn is read-only: no code changes, no app or job starts, no posts.
- Gather your own work, subagent reports and other people's messages since then.
- Refresh the state of every pull request, CI run and agent the chat touched before reporting.
- Include calls still waiting from before the last message. Never invent a call to fill the reply.
- A step nobody asked for and the work does not need is not listed, unless it is irreversible and waiting on the user: then one line.
- Write "unknown" for a needed fact you lack; omit a link you do not have.

## Words

- Omit hashes, paths, commands, build numbers and test counts unless the user needs one to act.
- Name each pull request, branch or agent by a name the user knows, not a label you invented.
- Give the context a fact needs, or leave the fact out. Write lines as spoken sentences, not status labels.

## Order and size

- Open with one sentence naming what waits on the user, or that nothing does; if nothing happened and nothing waits, stop.
- Keep the story under 100 words and give each item about 30; the reply grows with the item count, and items are never cut to fit.
- Leave out work that changed nothing for the user.
- One bullet per thing the user asked for: what came of it, and whether it is done, running, failed or not checked.
- Name any bug found and fixed along the way.
- Never mark done something still waiting on the user, and do not repeat action items in the summary.
- Add at most three lines that change what the user knows or must do, then one line of remaining work you can do.

## The calls

- State your pick, including any step you would take first and any prerequisite.
- A call is only what the user alone can do (a product choice, an approval, an irreversible step, access you lack);
  work you can still do yourself is not one.
- Give the number or link of every pull request, issue or agent a call concerns.
- When items share a call, state it once, then one bullet per item, riskiest first, naming a per-item pick only where it differs.
- Say what waiting costs only when it is more than delay.
- For a choice between options, include the current state; with screenshots, put each option's gain and cost under its picture.

## Pictures

- Show what happened pictures first: screenshots and videos inline, then diagrams.
- A table is not a picture; do not count it as the visual.
- A diagram has at most six boxes of at most eight plain words each.
- Do not give a fact twice across text and pictures, except names, numbers and commands the reader needs, which stay in the prose.
- A visible change is shown inline; with no capture, say "no screenshot yet" and describe the screen change.
- Draw charts only from real data. Never invent a number or draw a screen you did not capture, and link only artifacts that exist.
