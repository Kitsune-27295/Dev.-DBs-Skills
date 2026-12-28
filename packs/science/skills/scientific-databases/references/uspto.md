# USPTO records

Read before calling any USPTO or PatentsView service. State checked 2026-12-28; these services are mid-migration,
so check current docs. Data gathering only, not legal advice.

## Where things are

| Need | Service |
|---|---|
| Application data, status, file history | Open Data Portal (ODP, data.uspto.gov), Patent File Wrapper |
| Trial and Appeal Board proceedings | ODP |
| Trademark status and documents | TSDR API |
| Ownership transfers | Patent and trademark assignment search |
| Trend or portfolio analytics | PatentsView data, now on ODP |

- **PatentsView search and APIs paused on 2026-03-20** with the move to ODP; the notice gave no restart date and
  downloads are on ODP. Do not write code against `search.patentsview.org` without confirming it is back.
- ODP APIs need an API key, sent in the `x-api-key` header. Since 2026-06-18 the portal requires a USPTO.gov account
  with MFA, and the key requires ID.me identity verification: both are the user's acts. Keys of accounts with an
  incomplete profile were deactivated in October 2026. Confirm the base URL and limits in the ODP documentation.
- TSDR: key in the `USPTO-API-KEY` header. Published limits: 60 requests per minute per key, 4 per minute for PDF,
  ZIP and multi-case downloads; one USPTO guide also shows other figures, so read the current page.
- Use bulk data for large pulls, not page scraping.

## Method

1. Normalize the identifier and say which kind it is (application, publication, patent, registration, serial).
2. Say what the record is: pending application, pre-grant publication or granted patent.
3. Fetch status first; documents only if needed.
4. For ownership record conveyance text, execution date, recordation date and parties. A recorded assignment is not
   proof of current legal title; material ownership questions go to an attorney.
5. Log source, date searched, identifier or query, filters and count.

## Prior-art limits

- US applications are generally published 18 months after the earliest priority date (35 U.S.C. 122(b)), with
  exceptions; newer filings are invisible, and provisional applications are not published as such.
- Keyword search misses synonyms: add classification codes (CPC) and follow citations both ways.
- Prior art is worldwide and includes non-patent literature; a US-only patent search cannot establish novelty.
- Novelty, validity, infringement and freedom to operate are different legal questions: report records, not verdicts.
- Searching for an unfiled invention discloses it to the service: ask first.
