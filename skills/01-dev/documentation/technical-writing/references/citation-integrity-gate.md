# Citation integrity gate

Use this before a document that cites sources leaves your hands: a proposal, a research note, an RFC, an article, a docs page that quotes a standard. The gate stops invented, wrong or unreachable references. It checks that the sources exist and say what you claim. It does not judge whether the argument is good.

Provenance: these ideas are the pack's own; no upstream text was used (see `trigger-evals.md`).

## Contents
1. The rule
2. Build the claim table
3. Verify each source
4. Verdicts
5. Report format
6. Common failures
7. Done when

## 1. The rule

Every claim that rests on an outside source maps to one real source that you or the author opened. A reference you cannot open and read is unverified. An unverified reference is reported as such, repaired, or removed. It is never left in because it looks plausible.

Never create a reference from memory. If you remember "a 2019 study showed this", you do not have a citation; you have a lead to search for.

## 2. Build the claim table

List each cited claim in one row:

| Claim (short) | Where in the text | Cited source | Checked? |
|---|---|---|---|

A claim is any figure, date, quotation, named finding, standard requirement or "research shows" sentence. A general statement that needs no source is not a row.

## 3. Verify each source

For every row, in this order:

1. **Resolves:** the link opens, or the DOI, ISBN, RFC number or version tag leads to the named work. A link that redirects to a home page or a login wall counts as not resolved.
2. **Matches:** authors, title, venue or publisher, and year agree with how the text cites it. A real DOI that points to a different paper is a failure.
3. **Supports:** the passage you open says what the text says. Check the number, the scope and the conditions. A source that studied one group does not back a claim about all groups.
4. **Quotes exactly:** a quotation matches the source word for word, with the page or section named.
5. **Current:** a versioned document or fast-moving page is cited at the version the claim relies on. Note the date you read it.

Record what you actually opened. If a page was behind a paywall and you saw only an abstract, say so.

## 4. Verdicts

- **Verified:** resolves, matches, supports.
- **Weak:** real source, but it supports less than the text claims. Fix the claim or narrow it.
- **Wrong:** real source that says something else, or a mismatched identifier.
- **Unverifiable:** cannot be opened or found after a reasonable search. Report it and ask the author for the source.
- **Fabricated:** no such work exists after searching by title, authors and identifier. Remove it, and say which claim now has no support.

## 5. Report format

Give counts per verdict, then one line per problem entry:

```
Wrong | Section 3, "latency fell 40%" | cites doi:... | The DOI opens a different paper; the figure is not in the cited one.
Unverifiable | Section 1, "survey of 2,000 users" | cites a 2021 blog post | Link returns 404; no archived copy found.
```

Do not fix a broken reference by guessing a replacement. Offer a candidate only if you opened it and it supports the claim, and label it a candidate for the author to confirm.

## 6. Common failures

- A real author and a plausible title that together never existed.
- A correct reference attached to the wrong claim.
- A secondary page quoted as if it were the primary source.
- A figure copied without its unit, date or sample size.
- Links that worked at writing time and rot later; archive or pin a version for anything important.
- Several claims hidden behind one citation at the end of a paragraph.

## 7. Done when

- Every claim row has a verdict, and nothing is left unchecked without a stated reason.
- No fabricated or wrong entry remains in the text.
- Unverifiable entries are listed for the author, with what you tried.
- The report says which sources you opened and which you could not.
