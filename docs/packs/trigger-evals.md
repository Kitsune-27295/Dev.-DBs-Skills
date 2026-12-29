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
