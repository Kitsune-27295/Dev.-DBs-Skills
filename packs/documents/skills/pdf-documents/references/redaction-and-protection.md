# Redaction and protection

## Redaction

Tested with pypdf 6.16.2: after merging a black rectangle over a string, extraction still returned it; after
shrinking the crop box it also returned it. Neither removes content.

Real redaction deletes the content. Two ways:

1. A redaction engine that removes text and image data under the area (check its licence before using it).
2. Rasterise the page, paint the boxes on the image and build a new PDF from the images. Rasterising removed
   the text layer in the same test; the cost is size and accessibility (run OCR afterwards only if the result is
   checked again).

Then check the rest of the file, because text also lives in metadata, XMP, annotations, form fields,
attachments, bookmarks, hidden layers and earlier incremental revisions. Write a new file rather than appending,
and search its extracted text, metadata and raw bytes for each removed string. Names split by line breaks or in
images will not match a pattern: look at every page.

Automated patterns (emails, card or identity numbers) miss cases. Tell the user what was searched and that a
person must review before release.

## Encryption

```python
writer.encrypt(user_password, owner_password, algorithm="AES-256")
```

- The default is RC4; choose AES-256 (needs `cryptography` or `pycryptodome`; check current docs).
- Permission flags (print, copy) are honoured by cooperating viewers only; they are not access control.
- Do not put passwords on a command line that is logged, or send them with the file.

## Untrusted files

A PDF can carry scripts, attachments and external links. Do not run or open embedded content; render in a tool
that does not execute it.
