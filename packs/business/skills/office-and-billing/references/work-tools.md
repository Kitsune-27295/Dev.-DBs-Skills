# Work tools

## Jira Cloud (check current docs)
- Search with `/rest/api/3/search/jql`; the old `/rest/api/3/search` was removed. It pages with `nextPageToken`, not `startAt`, and gives no total. Stop on a repeated token.
- v3 comment and description bodies are Atlassian Document Format: `{"version":1,"type":"doc","content":[{"type":"paragraph","content":[{"type":"text","text":"..."}]}]}`.
- Transition IDs differ per workflow: GET `/rest/api/3/issue/KEY/transitions` first.
- Keep the token off the command line:
  `printf 'user = "%s:%s"\n' "$JIRA_EMAIL" "$JIRA_API_TOKEN" | curl -sS -K - "$JIRA_URL/rest/api/3/issue/KEY"`
- From a ticket extract acceptance criteria, edge cases and dependencies; ask when criteria are vague.

## GitHub and a planning tool
GitHub holds public truth; Linear or similar holds scheduled internal work. Mirror only what is active, delegated, scheduled or cross-team. Triage each item as merge, rebuild, close or park, from the full diff and CI, never the title. When work ships or is rejected, update both sides.

## Drive, Docs, Sheets, Slides
- Find candidates, then pick by owner, folder and modified time; report duplicates, do not delete them.
- Inspect tabs, headings or slides before editing; use explicit tab and range.
- Sheets API: `valueInputOption=RAW` for untrusted text; `USER_ENTERED` evaluates a leading `=` as a formula.
- Docs API indexes shift with each insert or delete: apply edits from the end toward the start.
- Changing sharing or moving a shared file is an access change: ask.

## Knowledge capture
Search first and update the existing entry. One home per fact: live work state in the tracker, durable notes in the knowledge base, short recall notes in agent memory pointing there. Redact secrets before anything tracked by Git. Committing, pushing or exporting conversations elsewhere needs approval.
