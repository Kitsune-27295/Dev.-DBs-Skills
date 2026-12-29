# Pack trigger evals

## 2026-12-28: first measurement, Claude Code, Sonnet

`node scripts/trigger_eval.mjs --pack <name>` over `evals/triggers-packs.tsv`: the core plus one pack installed, one
request per pack skill and six that need none, **1 run each**.

| Result | Value |
|---|---|
| Pack skill loaded when it should | 46 of 49 |
| A pack skill loaded when none should | 0 |

Misses: `spreadsheets` (building an Excel model), `capture-and-mapping` (a meeting transcript) and
`scientific-databases` (pulling PubMed records). Descriptions were not tuned on these prompts.

Not measured: whether a pack skill improves the result; several packs installed at once, where the listing may shrink
descriptions to names; a second run per prompt.

## 2026-12-29: several packs at once, 2 runs each

| Installed | Description characters | Should-load runs correct |
|---|---|---|
| Core + 2 packs (`web`, `backend`) | about 10,200 | 26 of 28 (93%) |
| Core + 4 packs (plus `languages`, `documents`) | about 15,400 | 49 of 56 (88%) |
| Core + all 13 packs | about 30,000 | 64 of 110 (58%) |

No run loaded a skill for a request that needs none. Install the packs you use: `install` warns past 15,000
characters. The MCP tools (`search_skills`, `get_skill`) do not depend on the host listing.

## 2026-12-29: four descriptions rewritten, measured on new prompts

Prompts p50 to p56, unseen when the old descriptions were written; old against new, 2 runs each, same day.

| Pack | Before | After |
|---|---|---|
| `documents` (`spreadsheets`, `deliverables`) | 13 of 18 | 16 of 18 |
| `knowledge` (`capture-and-mapping`) | 3 of 8 | 6 of 8 |
| `science` (`scientific-databases`) | 2 of 8 | 3 of 8 |

`scientific-databases` stays weak: a request without a concrete identifier is often answered without loading it. The
descriptions were not tuned a second time on these prompts.
