# Trigger Evals

> **Scored run, 2026-12-01 (3 runs, train/validation).** A haiku-class router saw only the 112 name+description lines and anonymized prompts (the 227 cases of the 15 merged skills, shuffled differently in each of 3 independent runs). A case passes at a trigger rate above 0.5 (should-trigger) or below 0.5 (should-not-trigger) over the 3 runs; split 60/40 stratified, fixed. This skill: should-trigger 8/8 (train 5/5, validation 3/3); should-not-trigger 3/4 (train 1/2, validation 2/2). Labels come from each case's `Expected` text; some misses are mislabeled near-misses or ties between two skills. No description was tuned against these cases.

Merged from two origins. Hand-written prompts, last verified 2026-11-27 (not run against a host).

## Should trigger `git-commits-and-prs`: commit mode (from git-atomic-commits)

1. "I changed the parser and also renamed a helper and fixed a typo. How do I commit this cleanly?"
2. "Word a commit message for this staged diff; the repo uses Conventional Commits."
3. "I pushed a branch with an API key in it. What do I do first, and may I rewrite history?"

## Should trigger `git-commits-and-prs`: PR mode (from pr-description)

1. "Write the PR body for this branch; it changes the export format and fixes the empty-list crash."
2. "Fill in our pull request template for these changes, with testing evidence."
3. "This PR is 1,400 lines and I cannot summarize it. How do I describe it, or should I split it?"

## Should trigger: between the two modes (new)

1. "Split this diff into commits, then give me the PR description that goes with them." (both blocks, commits first)
2. "We squash-merge: what should the PR title be so the commit subject is right?" (title is the commit subject; use the commit block)

## Should trigger: branching and integration (added 2026-12-01)

1. "We are four developers deploying several times a day. Which branching strategy fits?" (block 14 table)
2. "Should I merge or rebase my feature branch onto main? Two teammates already pulled it." (block 14, never rewrite published history)

## Near-misses (expected skill in brackets)

1. "Review my diff for bugs and standards." [`code-review`]
2. "The reviewer left six comments on my PR; help me answer them." [`receiving-code-review`]
3. "Add the standard Co-Authored-By line the harness requires and open the PR with gh." [follow the harness and the user's explicit request; this skill only drafts text]
4. "Is this CVE in my dependency reachable?" [`vulnerability-triage`]

## Added 2026-12-02 (folded `pr` skill; not run against a host)

Should trigger:
1. "Write a PR body for this branch with a diagram of the new call flow, before and after evidence, and a merge-danger note." (visual summary reference)

Near-miss:
1. "Review this PR for bugs before I merge it." [`code-review`]
