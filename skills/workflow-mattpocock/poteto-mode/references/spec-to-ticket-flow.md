# Spec-to-ticket flow

Ideas from `mattpocock/skills` (MIT License, Copyright (c) 2026 Matt Pocock): `to-spec`, `to-tickets`, `triage`, `wayfinder`, `implement`, `implement-spec`, `setup-matt-pocock-skills`, `prototype`, `handoff`, `claude-handoff`, `git-guardrails-claude-code`, `setup-pre-commit`, restated in this pack's own words. Read it when a task goes from a conversation to a spec, tickets, triage or a multi-session plan.

## Contents
- Setup (tracker, labels, domain docs)
- Spec
- Tickets
- Triage
- Wayfinder
- Implement one ticket or a whole spec
- Prototype
- Handoff
- Guardrails and pre-commit

Neighbours, named and not re-explained: `sharpen` (interview), `principle-model-the-domain` (glossary, ADRs), `tdd`, `reflect`, `interrogate` (review), `correct` (lints, hooks, git guardrails), `setup-pstack` (bootstrap).

## Setup (tracker, labels, domain docs)

Run once per repo, before any section below, as part of `setup-pstack`. Every section assumes three facts: where tickets live, which label strings map to the triage roles, and where the glossary and ADRs live. If one is unknown, stop and run setup instead of guessing.

- Explore first, then ask one section at a time, recommended answer first; skip what exploration settled. Draft, let the user edit, then write.
- Tracker choices:
  - GitHub (`gh`) when the remote is on GitHub. Check the target repo before the first `gh issue create`: in a fork `gh` may default to upstream.
  - GitLab (`glab`) when the remote is GitLab. Notes are comments and MRs are PRs; `glab issue close` takes no comment, so comment first, then close. Native blocking links need a paid tier; otherwise use a `Blocked by:` line.
  - Local folder (no remote, solo work): `.scratch/<feature-slug>/` with `spec.md` and one file per ticket at `issues/<NN>-<slug>.md`, numbered from 01, never one combined file. State is a `Status:` line near the top; comments append under `## Comments`.
  - Anything else (Jira, Linear): get a one-paragraph description of the workflow from the user and record it as prose.
  - GitHub or GitLab chosen with no matching remote: wire the remote first. Done when `gh repo view` or `glab repo view` prints the project.
- Record the choice in `docs/agents/issue-tracker.md`. Whether external PRs are a request surface defaults to off.
- Blocking: on GitHub `gh issue edit <child> --add-blocked-by <blocker>`; unblocked means zero open blockers. Without native support, a `Blocked by: #n` line at the top of the body.
- Labels: five state roles (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`) and two categories (`bug`, `enhancement`). Keep these strings unless the tracker already uses others; then map them, so no duplicates appear. Create missing labels; record the mapping in `docs/agents/triage-labels.md`. Ask only if triage is in use.
- Domain docs (content owned by `principle-model-the-domain`): one context by default, root `GLOSSARY.md` plus `docs/adr/`; several bounded contexts, a root `GLOSSARY-MAP.md` and one glossary and ADR folder per context. Readers load them before exploring, proceed silently if absent, use glossary terms, and surface any ADR conflict instead of overriding it.
- Agent file: add or update in place an `## Agent skills` block in the existing `CLAUDE.md` or `AGENTS.md` (tracker, labels, domain docs, one line each plus a pointer to its `docs/agents/*.md`). Never create the second file; if neither exists, ask.

## Spec

- Source: the current conversation plus the code. Do not interview here; missing material goes to `sharpen`.
- Explore the repo, use glossary vocabulary, respect ADRs.
- Testing seams first: sketch where the feature will be tested. Prefer existing seams and the highest one possible; fewer is better, one is ideal. Confirm the seams with the user (the one required check).
- Sections in order: problem (user's view); solution (user's view); user stories, a long numbered list in the form "As an <actor>, I want <feature>, so that <benefit>"; implementation decisions (modules, interfaces, schema, API contracts, architectural calls; no file paths or code, which rot, except a trimmed prototype snippet that pins a decision better than prose, labelled as such); testing decisions (external behavior only, which modules, prior art); out of scope; further notes.
- Publish to the tracker with `ready-for-agent`.

## Tickets

- Input: a spec, plan, issue (body and comments) or the conversation. Look for a prefactor first: make the change easy, then make the easy change.
- Each ticket is a vertical tracer-bullet slice: a narrow but complete path through every layer (schema, API, UI, tests), demoable or verifiable alone, sized for one fresh context window. Never a horizontal layer.
- Each ticket declares its blockers. No blockers means it can start now; the frontier is every ticket whose blockers are done.
- Wide-refactor exception (one mechanical change such as a rename that breaks many call sites): expand (add the new form beside the old), migrate in batches sized by blast radius (one ticket per batch, each blocked by the expand ticket), contract (delete the old form, blocked by every batch). If batches cannot stay green alone, run them on a shared integration branch with a final integrate-and-verify ticket.
- Before publishing, show a numbered list (title, blocked by, what it delivers) and ask whether the granularity and each edge are right; iterate until approved.
- Publish blockers first so edges use real ids. A ticket says what to build as end-user behavior, its acceptance criteria and its blockers (or "None, can start immediately"), with `ready-for-agent`. If the source was an issue, make tickets its sub-issues; never close or edit the parent.

## Triage

- Covers issues and, if configured, external PRs. Every posted comment starts with a line saying it was written by an AI agent.
- Each item carries exactly one category and one state. Unlabeled goes to `needs-triage`; from there to `needs-info`, `ready-for-agent`, `ready-for-human` or `wontfix`; `needs-info` returns to `needs-triage` when the reporter replies. The maintainer can override at any time; flag odd transitions and ask.
- Attention view, oldest first with counts: unlabeled, then `needs-triage`, then `needs-info` items with reporter activity since the last note.
- One item: gather body, comments, labels, dates, prior notes and the diff for a PR; check duplicates by domain concept and earlier rejections in `.out-of-scope/`; recommend category and state with reasons and wait; verify the claim (reproduce the bug, or run the PR's tests) and report confirmed, failed or insufficient detail; shape with `sharpen` if needed; apply the outcome. If the maintainer names a state, confirm the planned actions and apply it.
- Agent-ready brief (the contract; the thread is context): category, one-line summary, current behavior, desired behavior with edge and error cases, key interfaces (types, signatures, config shapes), independently testable acceptance criteria, out of scope. Describe behavior and interfaces, never file paths or line numbers. `ready-for-human` uses the same shape plus why it cannot be delegated.
- `needs-info`: post what is established so far plus specific questions; never "please provide more info".
- `wontfix`: already implemented, point to where it lives; rejected bug, explain and close; rejected enhancement, write `.out-of-scope/<concept>.md` (one file per concept: the decision, a durable reason, a list of prior requests), link it and close. At triage, match by concept similarity and ask the maintainer to confirm, reconsider or distinguish.

## Wayfinder

- For work too big for one session with a foggy route. It plans and produces decisions, not deliverables. The urge to just build means you reached the edge of the map: hand off.
- The map is one tracker issue labelled `wayfinder:map`, an index only: destination, notes (standing preferences, skills to consult), decisions so far (one line plus link per closed ticket), not yet specified (fog), out of scope.
- Child tickets are questions sized for one session, labelled by type only: `research` (unattended subagent, a fact outside the repo), `prototype` (human in the loop, look or behavior), `grilling` (default, a `sharpen` conversation; the agent never answers its own questions), `task` (manual work that unblocks a decision).
- Ticket a question you can state precisely now, even if blocked; otherwise leave it in the fog, coarse. Claim by assigning before any work. Refer to items by title, never bare ids.
- Chart mode: name the destination, question breadth-first, create the map and the tickets you can specify, wire edges in a second pass with real ids, start research subagents on a throwaway branch, then stop.
- Work mode: load the map, take the named or first frontier ticket, claim it, resolve it by type, post the resolution, close, add a line to decisions so far, graduate fog into tickets. At most one ticket per session (research excepted); expect concurrent sessions.

## Implement one ticket or a whole spec

- One ticket: fetch it and its spec, state the title, ask if ambiguous; build with `tdd` at the agreed seams; run the typecheck and single test files often and the full suite once at the end; commit, then run `interrogate` and commit fixes on top.
- Whole spec: the tickets form a task graph. Create an integration branch; start one implementer subagent per frontier ticket, each with a fresh context, in its own worktree based on the integration branch, building with `tdd` and merging the integration tip before reporting; a merger merges finished tickets; start new implementers as the frontier moves; at the end run `interrogate` on the integration branch and give every finding to one fresh implementer. Pass context pointers (spec, tickets, notes, commits), never copies. Open a draft PR after the first merge if PRs close work; remove the worktrees at the end.

## Prototype

- For a design question that needs a thrown-away answer: logic and state model, or look and feel. If unclear and the user is away, choose by the surrounding code and state the assumption.
- Throwaway and named as such, one command to run, in-memory state (a scratch store named "PROTOTYPE, wipe me" if persistence is the question), no tests or polish, full state shown after every action. When done, fold the validated decision into real code, keep the prototype on a throwaway branch, and record the verdict on the issue.
- Logic: a pure, portable module (reducer, state machine, pure functions) behind one self-contained HTML shell with a state panel, action buttons and scenario tabs (happy path, tricky edge, illegal attempt). Never ship the shell.
- UI: three to five structurally different variants (layout, hierarchy, main action), ideally on an existing page behind a `?variant=` switch that is hidden in production builds.

## Handoff

Write the note to the OS temp folder, not the workspace: when it was written and a warning that every claim may be stale; current state and next steps; suggested skills; references by path or URL (specs, plans, ADRs, issues, commits), never copies; no keys, passwords or personal data.

## Guardrails and pre-commit

Before agents work tickets unattended, install the git guardrails hook and a pre-commit check; both are owned by `correct` (its `pack-synthesis.md`, level 2).
