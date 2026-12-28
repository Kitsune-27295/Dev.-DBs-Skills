# Phase boundaries and re-explaining

Read when one phase of work ends and the context must be kept or dropped, or when the user says they did not follow your last message.

## At the end of a phase

Decide between phases, not inside one: compressing mid-phase loses the thread. Mid-phase, continue, or give a separable remainder to a subagent.

Take the first that fits:

1. **Continue** when the next phase needs this one as its primary source (design talk into planning, say) and there is room for it.
2. **Start empty** when nothing here matters to what comes next. The loss is one-way for the reasons behind a change: the diff does not hold them.
3. **Write a handoff note** ([handoff-note.md](handoff-note.md)) only when the work travels: another host, another directory or repository, another person, or a side task split off mid-phase.
4. **Delegate** when the task is bounded and needs no steering (`delegating-work`).
5. **Compress** otherwise, telling the host what the next phase needs to keep. A summary can flatten a decision, so it is the last choice, not the first.

Where the host's commands differ or are missing, use what it has and say so.

For work built from tickets or plan tasks, keep the design, the plan and the task split in one context, then let each task start fresh from its task and the design. A look back at how a session went happens in that session, or later from its log (`session-diagnosis`).

## When a side question needs running code

Note what the question is, answer it in a separate throwaway workspace, then bring back only the finding, referenced from the original thread (`designing-changes` owns prototypes).

## When the last message did not land

Do not repeat it louder or longer. Say it again with:

- the context the reader is missing: where the work is, and why this point came up;
- short plain sentences, one idea each;
- the project's own terms where it has a glossary (`GLOSSARY.md`, or the one `GLOSSARY-MAP.md` points to), and no label you made up during the work.

A repeated misunderstanding of one term means the term was never agreed: settle it (`engineering-principles` covers the glossary).
