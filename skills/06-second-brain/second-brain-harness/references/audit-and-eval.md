# Audit and eval

Read when `sb_audit` or `sb_eval` reports something, or before a backup.

## `sb_audit` fields

| Field | Meaning | Usual fix |
|---|---|---|
| `vault_map_present` | `vault.map.yaml` exists | Restore it; zone rules depend on it |
| `sealed_checked` | Number of files with a `sealed_sha256` that were compared | Informational |
| `sealed_mismatches` | Sealed files whose body no longer matches the seal | Do not edit the file. Tell the curator; restore from the original capture or version history |
| `orphans` | Compiled notes with no inbound link and no `standalone: true` | Link them from a related note, or mark `standalone: true` if intended |
| `broken_links` | Pairs of (note, unresolved target) | Fix the target name; an alias is not a name (`[[Note\|Alias]]`); create the note if it should exist |
| `stale` | Memory records older than the staleness window (90 days by default) | Ask whether to consolidate (`sb consolidate`) or keep |
| `invalid_frontmatter` | Files whose YAML frontmatter does not parse | Quote values with `:` or `#`, quote every wikilink, fix indentation; do not delete the file |
| `format_issues` | Problems in `.base` and `.canvas` files, each with a code and a location | Fix with `obsidian-bases` or `json-canvas`; their checkers use the same codes |

Folders or files listed under `ignore:` in `vault.map.yaml` are left out of the index, the audit and the link checks.

An empty list is a pass for that field, not proof the note is good. Report what is still open; never mark a finding fixed without running the audit again.

## Order of work after writing

1. `sb_index` (incremental). Use `rebuild` only after bulk changes or when search results look wrong.
2. `sb_audit`. Fix links and frontmatter first, orphans last (a fix of a broken link often resolves an orphan).
3. `sb_search` for a phrase from the new note, to confirm it is retrievable.
4. `sb_eval` when you changed notes that golden queries expect.

## `sb_eval`

`sb eval --k N` runs every query in `09_Eval/queries.yaml` through search and reports `cases_count`, `recall_at_k` and `mrr`. The file has this shape:

```yaml
queries:
  - id: q3-restore
    query: "restore sqlite integrity check"
    expect:
      - Restore a database backup
```

`expect` holds note names (file stems). Agents do not edit `09_Eval/`: propose new golden queries to the curator. A drop in `recall_at_k` after your change means a renamed or rewritten note stopped being found; restore the name or wording before adding anything else. With no queries file the report is empty.

## Backup

`sb backup <dest>.db` copies the derived `brain.db` online and verifies it. It is a backup of the index, not of the Markdown; the notes are the source of truth and live in the vault folder (use the curator's own version control or file backup for them). Run it before `sb index --rebuild` on a large vault if a rebuild would be slow to repeat.
