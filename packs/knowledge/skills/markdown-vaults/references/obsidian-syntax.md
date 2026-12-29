# Obsidian syntax traps

Standard Markdown is assumed. Version-specific behavior: check current docs.

## Links and embeds

```markdown
[[Note]]  [[Note|shown]]  [[Note#Heading]]  [[Note#^block-id]]  [[#Heading here]]
![[Note#Heading]]  ![[image.png|300]]  ![[doc.pdf#page=3]]  ![[View.base#Name]]
```

- A block id goes at the end of a paragraph; for a list or quote, on its own line after a blank line.
- For an external image the size goes after the alt text: `![alt|300](url)`.
- Avoid `# | ^ : [ ] %` in file names.

## Properties and tags

- Front matter is one `---` block at the very top. Use the plural keys `tags`, `aliases`, `cssclasses`.
- Quote values containing `: `, or starting with `#[{*&!|>%@`. Indent with spaces.
- Tags in front matter have no `#`. A tag needs a non-digit; letters, digits, `_ - /`.

## Callouts

`> [!type] Title`, `-` after the bracket folds, `+` opens; nest with `> >`. Common types: `note abstract info todo tip success question warning failure danger bug example quote`. Custom types come from a CSS snippet matching `.callout[data-callout="x"]`.

## Other

- `==highlight==`; inline math `$x$`, block math `$$` on own lines; footnotes `[^1]` or `^[inline]`.
- Diagrams: fenced `mermaid`; quote labels with spaces or parentheses, `A["Label (detail)"]`.
- A table needs a blank line before its header row.
- A colour emoji right after the opening marker colours a highlight: `==🔴text==` (red, orange, yellow, green, blue, purple). Older app versions may show the emoji (check current docs).
