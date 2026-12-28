# Translation lifecycle for documentation

Use this when docs, a readme, a guide or UI help must exist in more than one language, or when a translated page must be kept current. It covers the work from the first glossary entry to the day the source changes again. Locale choice, URL layout and rollout are out of scope here.

## Contents
1. Lock the source
2. Glossary first
3. What must not change
4. Choose the treatment
5. Locale checks
6. Review pass
7. Consistency check across pages
8. Keep it current
9. Done when

## 1. Lock the source

Before the first word is translated, record the source version, who owns it, the target locale, the reader and the channel. If the source is unstable or contradicts itself, report that first. Many dependent translations built on a moving source are wasted.

## 2. Glossary first

Keep one glossary per project, in one place. Each entry holds:

- the source term and the approved target term;
- a one-line context, so the translator knows which sense is meant;
- forbidden translations and allowed variants;
- a "keep in source language" decision, with the reason;
- the locales it applies to, an owner and an approval state.

Separate these kinds of term, because they follow different rules: brand and product names, feature names, technical standards, UI labels, and plain words. A UI label may differ from the word readers type into a search box. Record both and say which role each plays.

Build or extend the glossary before drafting. When a new term appears mid-work, add it, then apply it to the pages already done.

## 3. What must not change

- Code, commands, flags, file names, identifiers, config keys and API field names. Comments inside code may be translated only if the project asks for it.
- URLs, anchors and link targets. If a translated heading changes an anchor, update every link that points to it.
- Numbers, versions, dates in a machine format, units and limits, until they are reformatted by a locale rule.
- Placeholders and variables such as `{name}` or `%s`, and markup around them.
- Claims, warnings and conditions. A translation must not soften, strengthen or drop one.

## 4. Choose the treatment

| Treatment | Use when | Main risk |
|---|---|---|
| Direct translation | reference, how-to, API text | literal but stiff phrasing |
| Localization | examples, formats or market facts differ | an adaptation nobody verified |
| Transcreation | slogans and persuasive copy | drifting from the real product promise |
| Machine draft plus review | high volume, low risk | fluent but wrong terms or facts |
| Specialist translation | legal, safety, regulated text | liability from a changed meaning |

A machine draft is a first pass, never a verdict. Fluent output can still carry a wrong number or a wrong term.

## 5. Locale checks

Check what the locale changes: date, time, number and currency formats, units, address and name order, plural rules, gendered forms, text direction, and sentence length that breaks a layout or a table. Examples that rely on a local custom, a holiday or a legal fact need a local equivalent or a note. Search for text left in the source language by accident, including image captions, alt text and table headers.

## 6. Review pass

Review in the rendered page, not only in a string file. A reviewer who knows the language checks, in this order:

1. nothing is missing and nothing was added;
2. glossary terms are used as approved;
3. facts, numbers, warnings and links match the source;
4. register and tone suit the reader;
5. markup, variables and code blocks are intact.

Match depth to risk. Legal, safety and billing text needs a specialist; a low-risk how-to may need a lighter pass. Record unresolved doubts for the owner instead of picking the convenient reading.

## 7. Consistency check across pages

After a batch, search the whole set, not each page alone:

- every glossary term shows one translation everywhere, or a documented exception;
- the same source sentence got the same target sentence in repeated blocks (warnings, prerequisites, notices);
- navigation labels, page titles and headings match the labels the pages use for each other;
- links between translated pages point to translated pages, not back to the source.

For a large set, test each template and each risk tier plus a sample. A small sample does not prove the rest.

## 8. Keep it current

Give each translated page a state: draft, in review, ready, outdated. Note the source version it was built from. When the source changes, mark the page outdated, work out which sentences moved, and translate only those after you understand why the meaning changed. Do not leave a page marked ready while its source has moved on.

## 9. Done when

- The glossary exists and the pages follow it.
- Code, identifiers, links and variables are unchanged and valid.
- A reviewer signed off at the level the risk needs.
- Each page records its source version and state.
