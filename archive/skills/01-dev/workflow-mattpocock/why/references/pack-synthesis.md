# Pack synthesis for `why`

Pack additions on top of the pstack `why` foundation; `SKILL.md` keeps the core rule. Sources: `NOTICE.md`.

## Primary sources beyond the repo

When the record points outside the repo, read the primary source (official docs, specs, first-party APIs) and cite it like a commit.

## Regressions

Reproduce with a minimal script first, narrow the range with `git bisect`, and trace to the root cause before proposing a fix (`tdd`, `correct`). For the full loop, read [diagnosing-bugs.md](diagnosing-bugs.md).

## Background research

Run long research in a background subagent started with a fresh context window, and save cited findings to a Markdown note that follows the repo's conventions. Multi-source web research (sub-questions, capped waves, source ledger, stop rules) belongs to `web-research-agent`. For arc42 and OpenAPI contracts and Zabbix host triage, read [deep-web-research-and-arc42.md](deep-web-research-and-arc42.md).

## Additional Guides
- [`deep-web-research-and-arc42.md`](deep-web-research-and-arc42.md)
- [`diagnosing-bugs.md`](diagnosing-bugs.md)
