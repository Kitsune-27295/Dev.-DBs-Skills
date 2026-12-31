# Web and entity research

Read when one answer combines numbers, dates or records from several web pages, or when you enrich a list of entities in
bulk.

## Align numbers before comparing

- Put unit, scale (thousand, million), currency, period, population and denominator beside every number. A rate over a
  different denominator is a different fact.
- Separate `pp` (percentage points) from `%` (relative change): 10% to 12% is +2 pp and +20%. Never write "up 2%"
  without saying which.
- Recompute each total or ratio from its parts. When your figure differs from the source's, report both.

## Charts and images

When a claim rests on a chart or screenshot, look at the image itself, not only its caption or alt text. A caption
states what the author says the image shows; the pixels may differ. Label a value read off a chart as an estimate, and
prefer the underlying data table when the page offers one.

## Two clocks

A web capture or archive snapshot has a capture time; the thing it describes has an event time. Record both. A page
captured in 2024 about a 2019 event shows what the page said at capture, not what was true at the event or is true
now. Do not date an event from a capture. For `updated`, `published` and `merged` dates, see `poteto-mode`
(`references/outside-research.md`).

## Enriching a list in bulk

- One output row per input row, joined on a stable key, never on position. Check that the row counts match.
- A field you could not find stays null with a reason (`not_found`, `ambiguous`, `failed`). Do not drop the row, guess,
  or write zero or an empty string.
- An outer "success" can hide per-row errors: read the status of each row before using it.
- A name match alone is a candidate. Record the second attribute that confirmed it, or mark the row `ambiguous`.

## Coverage counts

Report four counts, never one "sources" number:

| Count | Meaning |
|---|---|
| returned | results the search gave back |
| read | pages opened and read, in full or in part (say which) |
| independent origins | distinct originators after collapsing syndicated, mirrored or reposted copies of one item |
| supporting | independent origins that back the claim |

Example: 40 returned, 12 read, 5 independent origins, 3 supporting. Five articles repeating one release are one
origin.
