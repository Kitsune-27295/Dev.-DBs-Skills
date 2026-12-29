---
name: word-documents
description: "Use when asked to create, read, fill, edit or redline a Word file (.docx, .dotx, legacy .doc), add comments or tracked changes, find and replace text in one, or turn content into an editable document. Covers generation, in-place XML editing, revision marks, comments, tables, numbering, fields, render checks. Not for fixed-layout PDF work (`pdf-documents`), slide decks (`presentations`), workbooks (`spreadsheets`) or choosing a format when none was named (`deliverables`)."
---

# Word documents

One idea: a Word file is a ZIP of XML, and what a library shows you is often less than what the file holds, so read before editing and check the result against the XML.

> **Kind:** procedure, model-invoked. **Role:** document editor; it preserves what it was not asked to change.

## 1. Choose the route

| Task | Route |
|---|---|
| New document | a generator library already installed (python-docx or the docx npm package) |
| Change an existing file | python-docx for simple additions; direct XML edits to keep every feature |
| Read | extract body, tables, headers, footers, footnotes, comments and revisions |
| Legacy .doc | convert to .docx first with LibreOffice (`soffice --headless --convert-to docx file.doc`) |

The docx npm package creates files; it does not open them for editing. Treat an outside file as untrusted: unpack it with a library that rejects absolute paths, `..` and symlink entries, and never enable macros.

Done when: the route is named and the original is kept untouched beside the output.

## 2. Inspect before editing

Read [references/reading-and-editing-xml.md](references/reading-and-editing-xml.md) before editing or extracting from an existing file: it lists what python-docx silently skips and how to unpack and repack.

Note the existing styles, numbering, sections, tracked changes and comments. Match the document's own conventions; they override the defaults here.

Done when: you can say whether the file has revisions, comments, fields or text outside body paragraphs.

## 3. Make the change

- New documents: set page size on purpose (python-docx 1.2.0 starts at US Letter; the docx npm package defaults to A4; check current docs), use heading and list styles instead of manual formatting, and never type bullet characters.
- Tracked changes: when the user wants to review the edit, or the file is under negotiation, every change is a revision. Read [references/tracked-changes-and-comments.md](references/tracked-changes-and-comments.md) when redlining or commenting.
- Generating with the npm package: read [references/generation-pitfalls.md](references/generation-pitfalls.md) before writing the script.

Accepting or rejecting another author's revisions, removing comments and stripping metadata change the record: do it only when asked, on a copy.

Done when: the edit is applied to a copy and nothing outside the request changed.

## 4. Verify

1. Reopen the output with a parser; a file that fails to parse is not delivered.
2. Compare text before and after: the only differences are the requested ones. For redlines, compare both the accepted and the original view.
3. Render when a renderer exists (LibreOffice to PDF, then page images) and look at every page. LibreOffice is not Word: fonts, fields and layout can differ.
4. Without a renderer, report layout as unverified.

Done when: the text comparison passed and the render result, or its absence, is stated.

## Gotchas

- A phrase visible on the page is often split across several runs, so a search inside one run finds nothing.
- Assigning `paragraph.text` flattens the paragraph to one unformatted run.
- Table-of-contents, page-count and cross-reference fields hold cached results; they are stale until the application updates fields. Say so.
- Word repairs or refuses files with duplicate ids, unreferenced parts or out-of-order XML children. Opening in LibreOffice does not prove Word will.
- Signing, sending or uploading a document needs the user's authorization. Legal or medical wording you draft is not professional advice; say so where a wrong answer can hurt.

## Quick Decision Checklist

- [ ] Original preserved, output is a new file
- [ ] Hidden content (revisions, comments, headers, footnotes) checked
- [ ] Redline requested or needed: every change tracked, author named
- [ ] Output reparsed and compared
- [ ] Rendered and inspected, or reported as unverified

## Evidence

Read when auditing where a rule came from: [references/sources.md](references/sources.md).
