# Strict frontmatter check: a skill that fails to parse is skipped silently

Read in step 6 (Validate), after any bulk edit of descriptions (an em-dash sweep, a character replace, a reformat), and before publishing a library to an installer. Sources and reading limits: `sources.md` (section "Wave 2: frontmatter, library upkeep, distribution, activation"). Wording is original.

## The rule

Every `SKILL.md` frontmatter block must parse as YAML under a **strict** parser with unique keys, and `name` and `description` must both be non-empty strings. A block that does not parse is not reported to the user: the installer skips the skill during discovery, so it cannot be listed or installed, while the file looks fine in the repo.

**Incident (mattpocock/skills #911, changelog 1.3.0).** An em-dash cleanup replaced ` — ` with `: ` inside unquoted `description` values. The colon-space turned each value into a nested mapping, invalid YAML, and six skills (`to-spec`, `code-review`, `setup-matt-pocock-skills`, `writing-fragments`, `writing-shape`, `wait-what`) were silently dropped from `skills.sh` discovery until the descriptions were quoted. The repo's own tests passed because they did not parse the YAML. The fix that stuck is a CI script that parses every `SKILL.md` frontmatter with the same parser the installer uses (strict mode, unique keys) and fails with "quote any value containing `: ` or starting with a YAML indicator character".

## YAML pitfalls in a plain (unquoted) value

| Pattern | What a strict parser does | Fix |
|---|---|---|
| `: ` anywhere in the value, or a trailing `:` | Reads a nested mapping; "mapping values are not allowed here" | Wrap the whole value in double quotes |
| Value starts with `[ ] { } , & * ! \| > % @` or a backtick | Reads a flow collection, anchor, tag, block header or reserved char | Quote the value |
| Value starts with `- `, `? ` or `: ` | Reads a list item or key marker | Quote the value |
| ` #` (space then hash) | Starts a comment; the rest of the description is dropped with no error | Quote the value |
| Inner `"` inside a double-quoted value | Ends the string early; text after it is an error | Escape it as `\"` (or use single quotes) |
| `\` followed by a character that is not a YAML escape (`\(`, `\U` in `C:\Users`) | "unknown escape" error in double quotes | Write `\\` for a literal backslash |
| Lone `'` inside a single-quoted value | Ends the string early | Double it: `''` |
| Duplicate top-level key | Strict parsers reject it (some lax parsers keep the last) | Remove one |
| Tab indentation | Error | Indent with spaces |
| BOM before the opening `---` | An anchored `^---` match fails: no frontmatter found | Save as UTF-8 without BOM |

**Pack habit that avoids all of the first four:** write `description` as one double-quoted line, escape inner `"` and `\`, and rerun the check after any search-and-replace that touches punctuation.

## The script

`<skill-dir>/scripts/check_frontmatter_strict.py` (**run**, standard library only, Python 3.9+). It re-implements the common cases above without a YAML library, so it works anywhere Python runs.

```bash
python <skill-dir>/scripts/check_frontmatter_strict.py <skills>           # walk a folder; fails if it holds no SKILL.md
python <skill-dir>/scripts/check_frontmatter_strict.py path/to/SKILL.md  # one file
python <skill-dir>/scripts/check_frontmatter_strict.py --selftest        # built-in good and bad samples
```

Output is `path:line: ERROR|WARN code message`, one summary line, exit 1 when any ERROR is found. Codes: E01 no or unclosed block (or BOM), E02 tab or control character, E03 duplicate key, E04 missing or empty `name` or `description`, E05 unquoted `: ` or trailing `:`, E06 plain value starts with an indicator, E07 bad double-quoted value, E08 bad single-quoted value, E09 `name` or `description` is a collection, E10 stray line that is not `key: value`; W01 ` #` silently cuts a plain value.

**Test report (2026-12-02).** `--selftest`: 7 good and 18 bad samples, 0 failures. The same samples run through PyYAML agreed on every case except duplicate keys (PyYAML keeps the last; the upstream parser, and this script, reject) and ` #` (a valid comment, hence only a warning here). Run over this library's 131 `SKILL.md` files it reported 5 real errors, all E05 and all confirmed by PyYAML ("mapping values are not allowed here"): `event-driven-architecture`, `architecture-decision-trees-tradeoffs`, `postgres-diagnostics`, technical-writing (twice). The line-by-line checker the library had then did not catch this, because it reads frontmatter line by line with a regex that tolerates `: `. Run over the upstream repo's 40 skills: 0 errors.

## Limits

- A pre-filter for the common failures, not a full YAML parser. When a result matters (a release, a disagreement), confirm with a real parser (`yaml` in Node, PyYAML) in strict mode.
- It checks parseability and the two required keys only. Length, naming, host-only keys and size remain with the repository checker and the spec reference.
- Runtime providers also stop loading a skill on invalid YAML (see `skill-runtime-providers-and-security.md`); the strict reading is the safe one for a skill meant to travel.
- In this repository `npm run check` parses the front matter with the MCP SDK's loader; CI runs this script too.
