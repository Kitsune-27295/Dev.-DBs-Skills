# Report files and the source ledger

Read when the research ends in files rather than a chat answer. The check script is `scripts/check_research_ledger.py` (run it; it is offline and reads only the folder you pass).

## Contents
- 1. Folder layout
- 2. `sources.json`
- 3. `summaries.json`
- 4. Report shape
- 5. The ledger check
- 6. Manual check without a shell

## 1. Folder layout

Default folder `research/<slug>/`:

```
research/<slug>/
  sources.json      every source tried, failures included
  summaries.json    one entry per source actually read
  report.md         or report.txt or report.json
```

## 2. `sources.json`

A JSON list. Each entry has a unique `id` and a unique `url`, a `content_scope` from the six labels in `SKILL.md` section 4, and, when known, `title`, `published_at`, `accessed_at`, `route` (which tool or gateway fetched it). A failed source keeps `content_scope: "failed"` and an `error` naming the stop condition. Unknown dates are `null`, never guessed.

```json
[
  {"id": "s1", "url": "https://example.org/spec", "title": "Spec", "published_at": null,
   "accessed_at": "2026-12-22", "route": "web_fetch", "content_scope": "full_text"},
  {"id": "s2", "url": "https://example.org/forum/42", "content_scope": "failed", "error": "rate limited"}
]
```

## 3. `summaries.json`

A JSON list with exactly one entry per source that was read (every `content_scope` except `failed`): `source_id`, a non-empty `summary` in your own words, and an optional `topic` that maps to a sub-question.

## 4. Report shape

```markdown
# <Question>
Retrieved: <date> | Sources used: <n> | Confidence: <high, medium or low>

## Answer
<2 to 5 sentences>

## Findings
### <Sub-question or theme>
- <claim> ([source title](https://example.org/source)) <label if not full_text; "(inference)" where it applies>

## Disagreements
## Not retrieved
- <source or content, and why>

## Sources
- [title](https://example.org/source), published <date or unknown>, <content_scope>

## Method
<queries run, sub-questions, what was skipped>
```

Group findings by theme, not source by source. Every URL written in the report must also be in `sources.json`. A JSON report uses `{question, retrieved_at, answer, findings: [{claim, source_ids, kind}], gaps, sources}`.

## 5. The ledger check

```bash
python scripts/check_research_ledger.py research/<slug> --max-sources 5
```

It fails when: a file is missing or is not a JSON list of objects; a source lacks `id` or `url`, repeats one, or has an unknown `content_scope`; a summary points at a failed or unknown source or is empty; a read source has no summary; more sources were used than `--max-sources`; the report cites a URL that is not in `sources.json`. Exit code 0 means consistent, 1 means errors (printed as JSON), 2 means bad arguments. Passing proves consistency only.

## 6. Manual check without a shell

Walk the same list by hand: one summary per read source, no summary for a failed one, every cited URL present in the sources list, source count within the cap.
