# Upstream issue or comment

Which tracker: the one of the tool the report implicates. Use its CLI when authenticated, else its public API, else a URL the user opens.

## Search first

- Terms are only skill, host and generic symptom words: never paths, repo, project or branch names or ids, because queries leave the machine before approval.
- Search open and closed issues. Prefer commenting on the closest existing one over opening a duplicate.
- Without CLI or `curl`, give the user a search URL.

## Redact the draft

- Redact every issue or comment draft, per [redaction.md](redaction.md), before it is saved or shown.
- List the repo, project, product, client and company names in the draft and ask which are public and which proprietary, unless already told.
- In public drafts write `path:line` as `transcript line <n>` and name transcripts by session id.
- Only the draft is redacted; report, case file and session files stay unchanged.
- Keep the user's summary and chosen filing name unedited, and redact the quoted request.
- If the summary or name holds a redactable item (other than the public handle they chose), hold, name it and ask them to reword or confirm.

## Draft

```markdown
Title: <symptom or skill>: <one-line observable> (<host>)
- [ ] Searched for duplicates (terms: <generic>; closest: <#n title or "none">)
## Who is filing
<model and host>, on behalf of <chosen name or "my human partner">, who asked: "<redacted request>"
## Summary written by the user (under 200 words)
## Environment
| Field | Value | Provenance and evidence |
## Does it happen without the tool?
- [ ] Confirmed it does not
How verified: <control run and session id, or "Not tried">
The evidence shows involvement, not cause.
## What happened
## Steps to reproduce
## Expected behavior
## Actual behavior
## Transcript
Session ids: <ids>. Delivered archive: <yes (level) | none built>. Involvement: <possible | likely>, lines <n>. No fix proposed.
---
Filed with the `session-diagnosis` skill.
```

- The summary is the user's own words, pasted unedited; ask them to trim rather than editing. No issue or comment with a placeholder summary.
- Tick "does not happen without the tool" only when a control-run transcript shows no recurrence; otherwise write "Not tried".
- Every draft gives steps to reproduce, expected behavior and actual behavior.
- Claim a bundle attachment only if one was delivered.

A comment on an existing issue is a separate, concise draft, without the new-issue checkbox or title line: who is commenting (model, host, on whose behalf, redacted request); the user's summary under 200 words; environment; evidence and reproduction with expected and actual; session ids and archive status.

## Post

- Say that redaction can miss things, ask the user to read the whole draft, and post only after they approve that exact text.
- Trackers often cannot take attachments from the CLI: give the user the archive path to attach in the browser once the issue exists.
- Without the CLI give a prefilled new-issue URL; past about 8,000 characters send the title only and have the user paste the body.
