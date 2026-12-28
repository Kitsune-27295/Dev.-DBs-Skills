# Translating official documents

## The certification gate

A machine or model translation is not a certified translation, and the file must not claim to be one. For US
immigration filings, 8 CFR 103.2(b)(3) requires a full English translation that the translator certifies as
complete and accurate, with the translator's certification of competence in both languages (read 2026-12-28;
check current law). Other countries and agencies differ, and some require a sworn or accredited translator:
have the user check the receiving authority's current rules.

So: deliver a draft marked "Draft translation, not certified". If the user's translator will certify it, leave the
statement, name, signature and date blank for that person. Never write a certification in anyone's name or
reproduce a seal, stamp or signature. This is not legal advice.

## Procedure

1. These files hold identity and financial data. Process locally; a cloud OCR or translation service needs the
   user's authorization.
2. Fix orientation (apply the image's EXIF orientation, for example `PIL.ImageOps.exif_transpose`), convert HEIC
   with a tool that is available, and keep the original.
3. OCR with what is installed, then compare the text with the image line by line. Unreadable items are marked
   "[illegible]", never guessed.
4. Translate everything, including headers, seals, stamps and handwriting, described in brackets (for example
   "[red round seal: ...]"). Keep the layout order.
5. Keep numbers, identifiers and amounts exactly; keep the original currency. Write dates unambiguously
   (for example 3 May 2026) and confirm day-month order from the source.
6. Romanise names to match the applicant's passport, not a fresh transliteration; ask if unknown.
7. Assemble the original image and the translation in one PDF, render it, and embed a font that has the source
   script's glyphs if any original text is kept.

Deliver with the list of illegible or uncertain items.
