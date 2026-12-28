# Caching expensive results and ranking pipelines

## Data cache (cache-aside)
- Key includes tenant and everything that changes the result. A key without tenant serves one customer's data to another.
- Give every entry a TTL; invalidate after the write commits.
- Protect hot misses against stampede (single flight or lock with expiry).

## Content-hash cache for file processing
Use when the same file bytes are processed repeatedly (parsing, OCR, extraction).

```python
import hashlib, json

def cache_key(path, processor_version, options):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    h.update(json.dumps([processor_version, options], sort_keys=True).encode())
    return h.hexdigest()
```

- Content alone is not enough: processor version and options belong in the key, or an upgrade keeps serving old output.
- Write to a temporary file in the same folder and `os.replace` it; a half-written entry reads as a miss.
- Unreadable or wrong-shape entry: miss and recompute, and log it.
- Keep the processing function pure; caching wraps it. Offer a switch to bypass.
- Entries hold document content: apply the source file's access and retention rules.

## Top-K pipelines
Stages in order, each a separate, testable unit:

1. **Source:** fetch candidates from each origin, in parallel, with a per-source timeout.
2. **Hydrate:** add only what filters and scorers need.
3. **Filter:** duplicates, self, age, blocked, already served, ineligible. Cheap before expensive; all before scoring.
4. **Score:** a chain (model, weighted combination, diversity, business rules).
5. **Select:** sort, deterministic tie-break, take K.
6. **Side effects:** served IDs, impressions, counters, off the response path.

Decide these out loud rather than by default:
- One relevance score (changing behavior means retraining) versus several predicted actions combined with serving-time weights, negative ones included.
- Each candidate scored alone (reproducible, cacheable; the default) versus jointly (result depends on the batch).
- On request, precomputed, or retrieval offline with online ranking.

Pitfalls: a failing source should degrade, not empty the page; un-awaited side effects can be dropped on serverless and reject unhandled, so queue the ones that must not be lost; do not quote speedups you did not measure.

Eligibility and price rules belong to the backend's filter stage, never the client.
