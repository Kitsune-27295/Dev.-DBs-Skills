# Repository setup and surfaces

## Tracker, labels, domain docs

Record the choice in repository docs that skills can read: where tickets live (GitHub, GitLab, Markdown files, other), the label strings for needs-triage, needs-info, ready-for-agent, ready-for-human and wontfix (reuse existing labels), and where the glossary and decision records are.

Tracker facts that bite (verify with `--help`; `gh` flags seen on 2.108):

- `gh` 2.94+ has `gh issue create --parent N --blocked-by N,M` and `gh issue edit --add-sub-issue / --add-blocked-by`. The raw API wants the blocker's database id, not its number.
- `gh issue close --comment` on an already closed issue drops the comment and exits 0: comment first, then close.
- `glab issue close` takes no comment; post a note first. GitLab native blocking links need a paid tier.
- Issues and PRs share numbers on GitHub, not on GitLab.
- In a fork `gh` may target the parent: check `gh repo view --json nameWithOwner` before the first create.
- Markdown tracker: one file per ticket with `Status:` and `Blocked by:` lines; claim by writing status before working.

## Plan review canvas

A local page where the person annotates and approves beats chat when feedback is spatial. Requirements: bind loopback only; keep the agent listening (a background wait that returns the feedback) while the review is open, or messages vanish from the person's view; answer in the canvas; treat only an explicit approve as approval; stop when the person ends the session. Not for diffs or remote URLs.

## Opening a command in a terminal

Pass the executable and each argument as separate process entries with no shell string. Default to printing the plan; open a window only when asked. The child inherits the whole environment, secrets included.
