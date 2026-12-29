# PubMed and E-utilities

Read before writing a PubMed query or script. Behaviour below was run against the live service on 2026-12-28; check
current documentation (NCBI Bookshelf NBK25499 and PubMed Help).

## Query

Split the question into concepts; OR the synonyms inside a concept, AND the concepts.

| Tag | Field |
|---|---|
| `[ti]` `[tiab]` | title; title or abstract |
| `[au]` `[ta]` | author; journal abbreviation |
| `[mh]` `[majr]` | MeSH heading (narrower terms included); major topic |
| `[mh:noexp]` | the heading without narrower terms |
| `[nm]` | supplementary concept (substance names) |
| `[pt]` `[dp]` `[la]` | publication type; date (`2024:2026[dp]`); language |

- Subheading goes before the tag: `diabetes mellitus, type 2/drug therapy[mh]`.
- Proximity: `"liver transplant"[tiab:~2]`.
- Filters: `hasabstract`, `free full text[sb]`, `retracted publication[pt]`.
- Automatic term mapping: `heart attack` expands to the MeSH heading and more (hundreds of thousands of hits);
  `"heart attack"` searches the words only (a few thousand).
- Pair MeSH with `[tiab]` synonyms: new records and new topics may lack MeSH terms.
- `[majr]` raises precision and loses relevant papers; not for systematic searches.

## E-utilities

`esearch` (IDs), `esummary` (metadata), `efetch` (records), `elink` (related). Base:
`https://eutils.ncbi.nlm.nih.gov/entrez/eutils`.

- Rate: 3 requests per second without a key; an API key raises it. Send `tool` (and `email` when the user agrees to
  share one). Put a key in `api_key` from the environment.
- **PubMed `esearch` returns only the first 9,999 records** of a query (`retstart` above 9998 is an error). Split by
  date ranges or use EDirect.
- `efetch` for PubMed gives XML or text, not JSON (`retmode=json` returns just the ID).
- For long ID lists use POST, or `usehistory=y` with `WebEnv` and `query_key`.
- Errors can arrive inside the JSON (`esearchresult.ERROR`), so check for it after the status.

```python
import json, time, urllib.parse, urllib.request

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"


def esearch(query: str, retmax: int = 100) -> tuple[int, str, list[str]]:
    params = {"db": "pubmed", "term": query, "retmode": "json", "retmax": retmax, "tool": "literature-lookup"}
    data = urllib.parse.urlencode(params).encode()  # POST: long queries do not break the URL
    with urllib.request.urlopen(f"{BASE}/esearch.fcgi", data, timeout=30) as response:
        result = json.load(response)["esearchresult"]
    if "ERROR" in result:
        raise RuntimeError(result["ERROR"])
    time.sleep(0.4)
    return int(result["count"]), result["querytranslation"], result["idlist"]


count, understood, ids = esearch("hypertension[mh] AND randomized controlled trial[pt] AND 2024:2026[dp]", 5)
print(count, understood, ids)
```

## Log

Database, date, verbatim query, `querytranslation`, filters, count, export format, manual exclusions. Counts change
as records are added, so the date belongs to the number.
