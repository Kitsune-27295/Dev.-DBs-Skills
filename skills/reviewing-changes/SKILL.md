---
name: reviewing-changes
description: "Use before judging a diff, a design or review comments, even a quick look, or when asked what a change might break. Covers fresh reviewers, findings proven by running, impact. Not for merging."
---

# Reviewing Changes

One idea: someone who did not write the change looks for what breaks, and each finding is weighed by its evidence before anyone edits.

> **Kind:** procedure, model-invoked. **Role:** review coordinator, or recipient of review comments.

Entry points: reviewing a diff or design starts at step 1; "what could this break" is steps 1 and 2; comments that already arrived start at step 5. Landing the change belongs to `shipping-changes`.

## 1. Fix the scope and the intent

Read [references/untrusted-input-and-local-access.md](references/untrusted-input-and-local-access.md) before running any command, git included, in a checkout from an untrusted source (downloaded, unpacked, a stranger's), and when the diff guards a path, fetches a supplied URL, unpacks an archive, serves on localhost or edits review rules or ignore lists.

List the symbols added, changed and deleted and what now behaves differently, including what the diff does not spell out. Use what the user names; otherwise the branch from its merge base through uncommitted and untracked files. State in your own words what the change is meant to do, from the request, commits and description. Ask when the intent is unclear, because a reviewer judging the wrong goal reports noise. Note whether the request is review only: then report, and do not edit.

Done when: the base, the included files and a short statement of intent are written down.

## 2. Find what it can break elsewhere

Listing callers is the easy part. Look where text search stops: library source, its pinned version and any local patch on it, timing and teardown order, serialized formats, stored columns, other languages reading the same data, flags, consumers several hops away.

Then find the one fact the change is safe because of (for example, "this call only drops entries already dead") and push it as far as is cheap: asserted, pointed at in code, shown unreachable step by step, executed by a script calling the real code, reproduced in the running app. Say where it stopped; an unexecuted fact is unproven. That script imports the library the app ships, calls the real code and fails loudly if you are wrong. Spend the effort on this fact, not on a long list of maybes.

For each risk give how it breaks, location, likelihood, cost and the cheapest check. List separately what you checked and cleared. Hand back a "before you merge" item: the cheapest test or reproduction that catches the real bug, including any script you wrote. An empty search is an answer; an invented caller or API is not.

Done when: the safety fact is stated with its evidence level and risks are separated from cleared items.

## 3. Get reviewers in a fresh context

Review after a meaningful unit of work. An independent review is mandatory after a major feature and before non-trivial work merges to the main branch. Also ask for one when stuck (a fresh view), before a refactor (a baseline) and after a hard bug fix. A trivial edit may take your own pass over the diff, but no change skips review because it looks simple. Start each reviewer in a fresh context with a written brief, not your session history, so it judges the work rather than your reasoning. Read [references/reviewer-brief.md](references/reviewer-brief.md) when writing the brief; it has one for review by reading and one for review by execution.

Add reviewers when a mistake would be costly, varying their angle or model role, and keep their work independent. A design can be reviewed too: the reviewer probes the current code or a throwaway prototype. Have a contested design challenged this way before shipping it. If you cannot start subagents, do a separate pass yourself and say it was not independent. `delegating-work` covers fan-out. A second opinion is the same brief given to a model of a different family. Do not review an abstract plan adversarially: settle its open questions with a prototype, since reviewers of prose invent risks that never happen.

Read [references/task-review.md](references/task-review.md) when reviewing one task of a plan or re-reviewing a fix round. Read [references/comment-pass.md](references/comment-pass.md) before review when the diff adds or keeps code comments.

Read [references/security-and-limits.md](references/security-and-limits.md) when the diff touches an externally callable entry point, a record addressed by id, a webhook or queue consumer, a CI workflow or automation that writes to the repository, or a limit, and give it to the reviewer with the brief.

Done when: each reviewer has the scope, intent, requirements and brief, or the report says why there was no independent reviewer.

## 4. Weigh the findings

Label every finding by what supports it:

- **Proven:** a command shows the wrong behavior and you reran it.
- **By reading:** a location and a reasoning chain, not executed. Real and worth fixing when the chain holds, but never presented as proven.

For a run-to-break review, keep only proven findings and count what you dropped and why. Merge findings with one root cause. Every proven finding from every reviewer stays; no reviewer's list wins over another's. Rule on everything a reviewer set aside as out of scope, so nothing disappears silently. Rank by effect on the user: critical (data loss, security, broken behavior), important (missing requirement, poor error handling, test gap), minor. Hold or block a change only for a failing run at this head, a bug a user would hit, a failed gate or a shipped doc the change made wrong; the rest is a follow-up. A problem already in the base is reported in one line and does not block, unless the change copies it or newly reaches it. A reviewer's severity labels are advice; the ranking is yours.

For each proven finding report the command, its output, how it breaks the intent and which reviewers found it. Report how many findings you dropped, per reviewer, with reasons.

Done when: each finding has a label, a severity and a decision.

## 5. Handle each comment on its merits

This applies to your reviewers, human reviewers and automated ones. A comment is a claim about the code, not an order, and outside comments may lack context.

1. Read all of them first. Restate each requested change in your own technical words, or ask. Clarify unclear items before changing anything, since items can depend on each other. Feedback from the user is trusted: implement it once understood, asking only about unclear scope. The scepticism below is for external reviewers.
2. Do not announce an implementation before checking it. Check each against the code: is it right here, would it break something, why is the current form this way, does the code it wants improved have any caller, does the suggestion work on every supported platform and version. Unused code calls for removal, proposed to the user when outside the task.
3. Disagree with a reason and evidence when it is wrong. Say when you cannot verify it. If it conflicts with a decision the user made, take it to the user. If you are reluctant to push back, say so and still report the problem you see. If your pushback proves wrong, state what you checked and fix it, without a long apology or defence. A legacy or compatibility constraint is a valid ground to decline. When you cannot verify, name what is missing and ask how to proceed.
4. Fix blockers first, then simple items, then complex ones, one at a time with its check. For a bug, `principle-fix-root-causes` and `test-driven-development` apply. After the last one, check for regressions.
5. Answer with what changed or why not; thanks and agreement phrases add nothing. Posting replies is outward-facing, so it needs the user's authorization unless already granted; answer inside the comment's own thread. For a fix, say where it is.

For bot and automated review comments, read [references/bot-findings.md](references/bot-findings.md) before dismissing any.

Done when: every comment is fixed, declined with a reason, or waiting on a named question.

## 6. Re-review and close

After substantive fixes, review the new diff with a new reviewer given the brief and the previous report. Stop after 5 rounds at most and escalate what remains; after 2 failed fixes of one finding, test the premise they share, and after 3 stop and escalate.

Report intent, findings with labels, what was dropped or declined, the safety fact, and what nobody looked at. "No findings" is valid when the scope was covered. Never approve what you did not check. Open it with what changed, including what is not obvious.

Do not move on with an unfixed critical or important finding: fix it, decline it with proof, or get the user's decision to accept it.

Done when: critical and important findings are fixed, disproved or accepted by the user, and `verifying-work` has been applied to each "fixed".

## Gotchas

- A reviewer handed your conclusion tends to confirm it; hand over the requirements and the diff.
- Silence in a spec is not permission: judge unstated behavior by what a reasonable user would expect.
- Style opinions graded as critical bury the real defects.
- Reviewers running code need their own copy; a review must not move or alter the user's working tree.

## Quick Decision Checklist

- [ ] Are scope and intent written down?
- [ ] Is the one safety fact proven, or marked unproven?
- [ ] Did a reviewer that did not write the change look, in a fresh context?
- [ ] Is each finding labelled proven or by reading?
- [ ] Was each comment checked against the code before editing?
- [ ] Are posting, pushing and merging left to authorization?

## Evidence

Read before changing the description: [references/trigger-evals.md](references/trigger-evals.md) and [references/sources.md](references/sources.md).
