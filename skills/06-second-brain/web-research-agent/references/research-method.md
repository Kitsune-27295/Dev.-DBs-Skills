# Research method: questions, queries, evidence and stops

Read before the first search of a multi-source task. The stop rules in `SKILL.md` section 5 are the short form; this file gives the detail.

## Contents
- 1. Classify the ask
- 2. Sub-questions and queries
- 3. Source tiers
- 4. Evidence types in the answer
- 5. Platform limits worth knowing
- 6. Stop table
- 7. Parallel collection

## 1. Classify the ask

Pick the lane before searching; each lane has a different stopping point.

| Lane | Looks like | Stop when |
|---|---|---|
| Lookup | one fact, one link | the fact is read from one primary source |
| Comparison or decision memo | "X vs Y", "which should we use" | each option has primary evidence on the criteria the user cares about |
| Landscape | "state of", "who is doing" | the sub-questions each have two or more independent sources, or a recorded gap |
| Literature review | papers, studies, "systematic" | follow `systematic-review-protocol.md` |
| Monitoring candidate | the same question asked repeatedly | answer once, then recommend a monitor or scheduled workflow |

## 2. Sub-questions and queries

- Split a broad topic into 3 to 5 sub-questions that together answer it. Write them down; they become the report's sections.
- For each sub-question write 2 to 4 queries that differ in wording, not only in order: a synonym, the primary-source term (the spec's or vendor's own name for it), the source's language, and one news or recency variant when freshness matters.
- The first round usually teaches the field's vocabulary. Rewrite the next queries with it instead of repeating the first ones.
- A query that returns only SEO pages is a signal to add a primary domain (`site:` the vendor, the standards body, the repository) rather than to read more of the same.

## 3. Source tiers

Prefer, in order: primary (official docs, specs, papers, first-party data, the repository itself) > reputable secondary (established press, recognized reviews) > community (forums, blogs, social posts) > aggregators and SEO pages. A claim held only by one community source is labelled single-source. However sure a page sounds, it is one voice: find a second, independent source before the claim enters the answer.

## 4. Evidence types in the answer

Keep four kinds apart, and say which is which for every important claim:

| Kind | Example wording |
|---|---|
| Sourced fact | "The 2.0 release notes list X ([release notes](https://example.org/releases/2.0))." |
| User-provided | "You said the current setup uses Y." |
| Inference | "Taken together, this suggests Z (inference)." |
| Recommendation | "Use A, because B." |

Freshness-sensitive claims carry the date the source states, or "date not stated". A quote or price surfaced by search can be old: print the date it carries, or write that its currency is unconfirmed.

## 5. Platform limits worth knowing

These are typical limits, not promises: sites change their pages and their blocking at any time.

- **Code hosts:** an issue or pull request page or API call returns a bounded number of comments; compare the returned count with the total. Inline review comments are separate from issue comments.
- **Video:** a page or metadata call gives title and description, not speech. A list of subtitle tracks is not a transcript. A missing track in the requested language does not mean the video has none. If no transcript can be read, ask the user to paste it.
- **Forums and social sites:** comment and reply trees are rarely complete; say "comments loaded", not "the comments".
- **Login-walled sites:** search excerpts are `snippet`, not the post. Offer, in order: the user pastes the text, a connector the user already has, or the user runs the research where they are logged in. Never take over a session.
- **Job and listing sites:** an obfuscated salary or price stays unknown; open the detail page instead of guessing.
- **Market quotes:** state the quote time and source; it is data, not advice.
- **JavaScript-only pages:** an empty shell from a fetch tool is "not retrieved", not content.

## 6. Stop table

| Condition | Action |
|---|---|
| Rate limit (`429`, quota message) | stop on that site; no other backend, account or mirror |
| Anti-bot or verification page | end the attempt there; no retries, no evasion |
| Login wall | deliver what was public; the user signs in on their own if they want the rest |
| A tool is missing | name it; install only after the user says yes |
| Host unreachable from this environment | fall back to the host's own search and fetch tools; no scanning of other addresses |
| Timeout, broken upstream | try one alternative route, then report |
| Not found, bad input | recheck the link, id or arguments |
| The search or fetch tool reports its own quota is spent | end collection and write up the sources already in hand |

## 7. Parallel collection

For a broad landscape, split the sub-questions across background subagents, each started in a fresh context window with the question, the queries and the stop table, and each returning a source list with `content_scope` labels and short summaries, not raw pages. The main thread merges the ledgers, deduplicates by URL and writes the synthesis. Keep each worker's source budget explicit so the total stays under `maxSources` unless the user raised it. Collect in capped waves: by default at most 3 workers per wave and 2 searches per sub-question per wave; start another wave only for a sub-question whose gap you can name, and record the angles that failed.
