# Trigger Evals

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

## Near-misses (expected skill in brackets)

1. "Review my diff for bugs and standards." [`code-review`]
2. "The reviewer left six comments on my PR; help me answer them." [`receiving-code-review`]
3. "Add the standard Co-Authored-By line the harness requires and open the PR with gh." [follow the harness and the user's explicit request; this skill only drafts text]
4. "Is this CVE in my dependency reachable?" [`vulnerability-triage`]
