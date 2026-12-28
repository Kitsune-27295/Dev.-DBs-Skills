# Search technicals

Search rules change often; dates below are when checked (2026-12-28). Check current Google Search Central. Never promise rankings.

## Order of work

Can it be crawled, can it be indexed, is the right URL canonical, then content and markup.

- `robots.txt` controls crawling, not indexing. To remove a page, allow crawling and serve `noindex` (meta or `X-Robots-Tag`), or require authentication. `noindex` inside `robots.txt` is unsupported by Google.
- Do not block CSS or JavaScript needed to render.
- Check status codes: missing pages return 404 or 410, not 200; moves use permanent redirects without chains.
- One canonical per page, absolute, consistent with sitemap and internal links. Do not canonicalise page 2 and later of a list to page 1.
- Google indexes the mobile version: content and markup must be there, and links must be real `a href`.

## Sitemap

Canonical, indexable URLs only; at most 50,000 URLs or 50MB uncompressed per file. Google ignores `priority` and `changefreq`, and uses `lastmod` only when consistently accurate.

## hreflang

Each version lists itself and all others, with absolute URLs and return links, or the tags are ignored. Codes are ISO 639-1 language, optionally ISO 3166-1 alpha-2 region (`es-419` is unsupported); `x-default` for the fallback.

## Titles and headings

Unique, accurate title and description per page, main topic early. Character counts are only a lint hint: truncation depends on width and Google may write its own. One clear main heading and honest hierarchy. Descriptive link text. One main intent per URL; merge near-duplicates.

## Structured data

JSON-LD that matches visible content; validate the rendered page with the Rich Results Test and Schema.org validator. Valid markup does not guarantee a rich result.

- FAQ rich results stopped appearing on 2026-05-07; do not add `FAQPage` to win one. HowTo rich results are also retired.
- Never invent ratings or reviews.
- Check the current gallery for required properties before adding a type.

## AI crawlers

Treat each user agent by its documented purpose: search, user-requested fetch and training are separate controls, and blocking one does not block the others. Google-Extended does not affect Google Search. `llms.txt` is an optional proposal with no proven ranking or citation effect. Blocking or allowing crawlers is the owner's business decision.

## Report

Per finding: severity, URL and source file, evidence, fix, how to verify. Indexing changes are confirmed later in Search Console.
